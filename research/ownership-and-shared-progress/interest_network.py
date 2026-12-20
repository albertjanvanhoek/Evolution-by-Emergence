"""Interest, payment incidence and the distribution of claims.

Run with Python 3.10+ and NumPy / SciPy (pip install numpy scipy).
    python interest_network.py
    python interest_network.py --csv paths.csv
    python interest_network.py --tax 0.35 --global-share 0.2 --years 600
No data files or network access required. All rates are annual in continuous time.
Balances are in units of initial mean claims. The population has 100 members.
"""
from __future__ import annotations
import argparse
import csv
from dataclasses import dataclass, replace
from math import log
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp


@dataclass(frozen=True)
class Economy:
    rate: float = 0.05          # r, gross interest rate on every claim
    shared: float = 0.60       # b, fraction of costs shared subject to a cap
    tax: float = 0.20          # theta, tax on gross receipts, rebated per capita
    cap: float = 2.0           # kappa, payment ceiling in units of b*r*x
    global_share: float = 1.0  # rho, remainder invested in a local pool
    groups: int = 5

    def __post_init__(self):
        if not (0 <= self.shared <= 1 and 0 <= self.tax <= 1
                and 0 <= self.global_share <= 1 and self.rate > 0
                and self.cap > 1 and self.groups > 0):
            raise ValueError("Check rates, shares, group count and cap > 1")

    def low(self):
        """Long-run balance of a constrained member, when tax < shared."""
        if self.tax >= self.shared:
            raise ValueError("The concentrated branch requires tax < shared")
        return self.tax / (self.shared * (self.cap - 1) + self.tax)


def initial(n=100):
    """Fixed permutation of equally spaced endowments, mean one."""
    if n < 2 or np.gcd(37, n) != 1:
        raise ValueError("Use n >= 2 coprime to 37 for this permutation")
    return 0.9 + 0.2 * ((37 * np.arange(n) + 17) % n) / (n - 1)


def dues(x, kappa):
    """Per row, compute p_i=min(kappa*x_i,q) with sum(p)=sum(x).

    Sorted caps permit an exact finite calculation of the common bill q.
    For each possible count j of constrained members, subtract those
    j caps from the budget and divide by the number remaining. The maximum
    candidate is the solution, since replacing min by either argument
    can only raise a putative total at the true q.
    """
    cap = kappa * np.asarray(x, dtype=float)
    n = cap.shape[-1]
    total = np.sum(x, axis=-1, keepdims=True)
    if np.all(cap >= total / n):
        return np.broadcast_to(total / n, cap.shape)
    prefix = np.zeros_like(cap)
    prefix[..., 1:] = np.cumsum(np.sort(cap, axis=-1)[..., :-1], axis=-1)
    q = np.max((total - prefix) / np.arange(n, 0, -1), axis=-1, keepdims=True)
    return np.minimum(cap, q)


def payments(x, e):
    """Normalized shared payment base, combining global and local pools."""
    rho = e.global_share
    if rho == 1:
        return dues(x, e.cap)
    local = dues(x.reshape(e.groups, -1), e.cap).ravel()
    if rho == 0:
        return local
    return rho * dues(x, e.cap) + (1 - rho) * local


def rhs(x, e):
    """Net annual flow, pooled interest less bill and tax plus dividend."""
    return e.rate * (e.shared * (x - payments(x, e)) + e.tax * (x.mean() - x))


def power_rhs(x, e, gamma=0.5):
    """Alternative common-pool rule used in the sensitivity analysis.

    The shared bill is proportional to x**gamma instead of equal with a cap.
    The local eigenvalue is r * (b * (1 - gamma) - theta).
    """
    if e.global_share != 1 or not 0 < gamma < 1:
        raise ValueError("This sensitivity check uses a common pool, 0 < gamma < 1")
    weights = x**gamma
    p = weights * (x.sum() / weights.sum())
    return e.rate * (e.shared * (x - p) + e.tax * (x.mean() - x))


def ledger(x, e):
    """Construct F_ij, i pays j, before tax. Diagonals net out within i.

    The ledger is independent of rhs except for the underlying dues rule.
    Each pool pays its owners pro rata. Return the interest matrix, gross
    taxes paid and equal transfers received, all per unit time.
    """
    n = len(x)
    F = np.zeros((n, n))
    def add(idx, weight):
        pool = x[idx]
        if weight == 0 or pool.sum() == 0:
            return
        billed = e.rate * weight * ((1 - e.shared) * pool + e.shared * dues(pool, e.cap))
        F[np.ix_(idx, idx)] += np.outer(billed, pool / pool.sum())
    add(np.arange(n), e.global_share)
    if e.global_share < 1:
        for idx in np.arange(n).reshape(e.groups, -1):
            add(idx, 1 - e.global_share)
    tax = e.tax * F.sum(axis=0)
    return F, tax, np.full(n, tax.mean())


def simulate(e, years=600, x0=None, *, tol=2e-10):
    """Return one row of balances per whole year, including year zero."""
    x0 = initial() if x0 is None else np.array(x0, dtype=float)
    if (years < 1 or x0.ndim != 1 or np.any(x0 < 0) or x0.sum() <= 0
        or (e.global_share < 1 and len(x0) % e.groups)):
        raise ValueError("Check horizon, initial wealth and equal group sizes")
    out = solve_ivp(lambda t, x: rhs(x, e), (0, years), x0, method="DOP853",
                    rtol=tol, atol=tol / 50, max_step=4, t_eval=np.arange(years + 1))
    if not out.success:
        raise RuntimeError(out.message)
    path = out.y.T
    if path.min() < -1e-8 or not np.allclose(path.sum(axis=1), x0.sum(), atol=1e-8, rtol=1e-10):
        raise ArithmeticError("Conservation or positivity check failed")
    return path


def stats(path):
    order = np.sort(path, axis=1)
    total = path.sum(axis=1)
    return np.column_stack((order[:, -1] / total, order[:, -5:].sum(axis=1) / total,
                            order[:, :len(order[0]) // 2].sum(axis=1) / total))


def examples():
    base = Economy()
    return {"one_pool": base, "connected_groups": replace(base, global_share=0.2),
            "threshold": replace(base, tax=0.6), "higher_tax": replace(base, tax=0.8),
            "proportional_no_tax": replace(base, shared=0, tax=0),
            "shared_no_tax": replace(base, tax=0)}


def verify():
    e = Economy()
    rng = np.random.default_rng(20261220)
    # Check separate payment, receipt and tax balances on heterogeneous states.
    for _ in range(120):
        x = rng.lognormal(0, 2, 100)
        x[rng.random(100) < 0.15] = 0
        x /= x.mean()
        trial = replace(e, tax=rng.random(), shared=rng.random(),
                        cap=1.01 + 5 * rng.random(), global_share=rng.random())
        F, tax, dividend = ledger(x, trial)
        assert np.min(F) >= 0 and abs(tax.sum() - dividend.sum()) < 2e-12
        np.testing.assert_allclose(F.sum(axis=0), trial.rate * x, atol=2e-12, rtol=1e-12)
        net = F.sum(axis=0) - F.sum(axis=1) - tax + dividend
        np.testing.assert_allclose(net, rhs(x, trial), atol=2e-12, rtol=1e-12)
        assert np.all(net[x == 0] >= -2e-12)
    z = initial() - 1
    for model in examples().values():
        np.testing.assert_allclose(rhs(np.ones(100), model), 0, atol=1e-13)
    np.testing.assert_allclose(rhs(initial(), e), 0.02 * z, atol=1e-13)
    np.testing.assert_allclose(rhs(initial(), replace(e, tax=0, shared=0)), 0, atol=1e-13)
    # Confirm the derivative for a smooth alternative payment rule.
    for theta in (0.2, 0.3, 0.4):
        alt = replace(e, tax=theta)
        eps = 1e-4
        derivative = (power_rhs(1 + eps*z, alt) - power_rhs(1 - eps*z, alt)) / (2*eps)
        np.testing.assert_allclose(derivative, e.rate*(0.5*e.shared-theta)*z, atol=1e-11, rtol=0)
    # The first household reaches the cap at log(5)/0.02, just after year 80.
    assert 80 < log(5) / 0.02 < 81
    np.testing.assert_allclose(simulate(e, 80)[-1], 1 + np.exp(1.6) * z, atol=1e-9)
    # One-pool theorem and a stable five-leader equilibrium.
    for count, rho in [(1, 1.0), (5, 0.2)]:
        model = replace(e, global_share=rho)
        target = np.full(100, model.low())
        target[::100 // count] += (1 - model.low()) * 100 / count
        np.testing.assert_allclose(rhs(target, model), 0, atol=1e-13)
        path = simulate(model, 5000)
        np.testing.assert_allclose(np.sort(path[-1]), np.sort(target), atol=3e-6, rtol=0)
        # Compare temporal results with a second run using a tighter tolerance.
        tight = simulate(model, 600, tol=2e-12)
        np.testing.assert_allclose(stats(path[:601]), stats(tight), atol=2e-6, rtol=0)
    # Stopping the shared assessment at 1.1 times own holdings changes the limit.
    capped = replace(e, cap=1.1)
    np.testing.assert_allclose(1 - 0.99*capped.low(), 0.2384615384615385, atol=1e-12)
    # A perfectly tied initial highest pair remains tied in the common pool.
    tied = np.r_[1.1, 1.1, np.full(98, 1 - 0.2 / 98)]
    assert abs(simulate(e, 1000, tied)[-1, :2].sum() / 100 - 0.755) < 1e-8
    # Above threshold, even heavily concentrated initial holdings contract.
    stress = np.r_[90, np.full(99, 10 / 99)]
    assert np.max(np.abs(simulate(replace(e, tax=0.8), 2500, stress)[-1] - 1)) < 1e-6
    print("Checks passed: accounting, positivity, early growth, limits, ties and precision.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, help="write yearly shares and 100 balances")
    parser.add_argument("--years", type=int, default=600)
    parser.add_argument("--tax", type=float)
    parser.add_argument("--shared", type=float)
    parser.add_argument("--cap", type=float)
    parser.add_argument("--rate", type=float)
    parser.add_argument("--global-share", type=float)
    args = parser.parse_args()
    verify()
    settings = {k: v for k, v in vars(args).items() if k not in ("csv", "years") and v is not None}
    scenarios = {"custom": Economy(**settings)} if settings else examples()
    data = {}
    for key, model in scenarios.items():
        path = simulate(model, args.years)
        shares = stats(path)
        data[key] = (path, shares)
        print(f"\n{key}    {model}")
        print("  year   richest    top five   bottom half")
        for year in sorted(set([0, 50, 100, 200, 300, 400, 500, 600, args.years])):
            if year <= args.years:
                print(f"{year:6}  {shares[year,0]:8.3%}  {shares[year,1]:9.3%}  {shares[year,2]:11.3%}")
    if args.csv:
        with args.csv.open("w", newline="", encoding="utf-8") as file:
            output = csv.writer(file)
            output.writerow(["scenario", "year", "richest_share", "top5_share", "bottom50_share"]
                            + [f"x{i+1}" for i in range(100)])
            for key, (path, shares) in data.items():
                for year, (balances, metrics) in enumerate(zip(path, shares)):
                    output.writerow([key, year, *metrics, *balances])


if __name__ == "__main__":
    main()
