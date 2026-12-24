"""Reproduce the numbers and figures of the two coupled-learner manuscripts.

    python reproduce.py            check every reported number (about a minute)
    python reproduce.py --figures  also redraw the figures into ../figures

Needs numpy, a C compiler (gcc or cc) and, for the figures, matplotlib.
All parameter values are illustrative. Nothing here is fitted to data.

Model, for person i with partner j:
    X_i  = P_i + b + k V_i                                  (slip, plus an act the account licenses)
    P_i' = (1 - alpha_i) X_i                                (alpha: acknowledgement)
    V_i' = (1 - rho_i) [u V_i + (1 + q) X_i + h k V_j]      (rho: revision)
Burden is P + V. The pair breaks when either burden exceeds K.
"""
import ctypes
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
FIGURES = HERE.parent / "figures"
U, Q, H, B, K = .5, .2, .3, .05, 20.
M = 1 + Q
failed = []


def check(name, got, want, tol=0.):
    ok = bool(np.all(np.abs(np.asarray(got, float) - np.asarray(want, float)) <= tol + 1e-12))
    print(("ok    " if ok else "WRONG ") + name + ": " + str(np.round(np.asarray(got, float), 4).tolist()))
    if not ok:
        failed.append(name)


# ---------------------------------------------------------------- the pair

def matrix(a, r, k=.3, u=U, q=Q, h=H):
    A = np.zeros((4, 4))                       # order: P1, V1, P2, V2
    for i in (0, 1):
        p, v, w = 2 * i, 2 * i + 1, 2 * (1 - i) + 1
        A[p, p], A[p, v] = 1 - a[i], (1 - a[i]) * k
        A[v, p] = (1 - r[i]) * (1 + q)
        A[v, v] = (1 - r[i]) * (u + (1 + q) * k)
        A[v, w] = (1 - r[i]) * h * k
    return A


def growth(A):
    return max(abs(np.linalg.eigvals(A)))


def margin(a, r, k, u=U, q=Q):
    return a - (1 - r) * ((1 + q) * k + a * u)


FEEDS = {"whole act": lambda a: 1 + Q, "unrepaired only": lambda a: (1 + Q) * (1 - a),
         "unrepaired plus expected anger": lambda a: 1 - a + Q}


def matrix_fed(a, r, k, feed):
    """As matrix(), with one unit of harm feeding the account by feed(alpha)."""
    A = matrix(a, r, k)
    for i in (0, 1):
        A[2 * i + 1, 2 * i] = (1 - r[i]) * feed(a[i])
        A[2 * i + 1, 2 * i + 1] = (1 - r[i]) * (U + feed(a[i]) * k)
    return A


def stable(a, r, k, u=U, q=Q, h=H):
    d1, d2 = margin(a[0], r[0], k, u, q), margin(a[1], r[1], k, u, q)
    return d1 > 0 and d2 > 0 and d1 * d2 > a[0] * a[1] * (1 - r[0]) * (1 - r[1]) * (h * k) ** 2


def step(P, V, a, r, k=.3, s=None):
    """One step; s limits the licensed act to k V / (1 + V / s)."""
    act = k * (V if s is None else V / (1 + V / s))
    X = P + B + act
    return (1 - a) * X, (1 - r) * (U * V + M * X + H * act[::-1])


def path(a, r, T, k=.3, start=None, s=None, switch=None):
    P, V = (np.zeros(2), np.zeros(2)) if start is None else (start[0].copy(), start[1].copy())
    a, r = np.array(a, float), np.array(r, float)
    burden, states = [(P + V).max()], [(P, V)]
    for t in range(T):
        if switch and t == switch[0]:
            a = r = np.full(2, switch[1], float)
        P, V = step(P, V, a, r, k, s)
        burden.append((P + V).max())
        states.append((P, V))
    return np.array(burden), states


def break_step(burden):
    over = np.where(burden > K)[0]
    return int(over[0]) if len(over) else None


# ---------------------------------------------------------------- paper 1

def paper_one():
    print("\nWhat is missing when two learners fail")
    rng = np.random.default_rng(20261224)
    wrong = 0
    for _ in range(100_000):
        k, u, q, h = rng.uniform(.01, 2), rng.uniform(0, 1), rng.uniform(0, 2), rng.uniform(0, 2)
        a, r = rng.uniform(0, 1, 2), rng.uniform(0, 1, 2)
        g = growth(matrix(a, r, k, u, q, h))
        if abs(g - 1) >= 1e-7:
            wrong += (g < 1) != stable(a, r, k, u, q, h)
    check("boundary disagrees with the eigenvalue, of 100,000", wrong, 0)

    l0 = growth(matrix((0, 0), (0, 0)))
    check("growth factor, critical common level", [l0, 1 - 1 / l0], [1.576, .365], 5e-4)
    check("growth factor if only person 2 contributes, fully", growth(matrix((0, 1), (0, 1))), 1.534, 5e-4)
    grid = np.arange(0, 1, .0001)
    check("personal floor at k = 0.3, 0.1", [min(e for e in grid if margin(e, e, k) > 0) for k in (.3, .1)],
          [.348, .170], 6e-4)
    check("account budget g at k = 0.3, 0.5", [U + M * k + H * k for k in (.3, .5)], [.95, 1.25], 1e-9)
    check("minimum revision at k = 0.3", [max(0, 1 - a / (M * .3 + a * (U + H * .3))) for a in (.05, .1, .2, .5, .8)],
          [.87, .76, .58, .24, .04], 6e-3)

    for name, lv, g, br in (("neither", (0, 0), 1.576, 11), ("person 2 only", (0, 1), 1.534, 11),
                            ("both 0.3", (.3, .3), 1.103, 34), ("0.3 and 0.5", (.3, .5), 1.076, 40),
                            ("0.35 and 0.6", (.35, .6), .999, 297)):
        burden, _ = path(lv, lv, 3000 if g < 1.05 else 60)
        check(f"{name}: growth, break step", [growth(matrix(lv, lv)), break_step(burden)], [g, br], 6e-4)
        if br == 297:                              # solved, because 3,000 steps are not enough to reach it
            c = np.array([1 - lv[0], (1 - lv[0]) * M, 1 - lv[1], (1 - lv[1]) * M]) * B
            x = np.linalg.solve(np.eye(4) - matrix(lv, lv), c)
            check("  its equilibrium burden", max(x[0] + x[1], x[2] + x[3]), 67.6, .06)
    burden, _ = path((.5, .5), (.5, .5), 3000)
    check("both 0.5: burden at rest", burden[-1], .28, 5e-3)
    check("  the same after switching at step 8", path((0, 0), (0, 0), 200, switch=(8, .5))[0][-1], .28, 5e-3)

    burden, states = path((0, 0), (0, 0), 11)
    check("burden at steps 3, 5, 6, 8, 11", burden[[3, 5, 6, 8, 11]], [.6, 1.8, 3.0, 7.7, 30.7], .06)
    for k, g, dbl, crit in ((.3, 1.576, 1.5, .37), (.1, 1.213, 3.6, .18), (.03, 1.069, 10.4, .06), (.01, 1.024, 29.7, .02)):
        l = growth(matrix((0, 0), (0, 0), k))
        check(f"after the break, k = {k}: growth, doubling time, critical level", [l, np.log(2) / np.log(l), 1 - 1 / l],
              [g, dbl, crit], .06 if k < .02 else .05)
    check("burden 40 steps after the break, k = 0.03, level 0.1 and 0",
          [path((e, e), (e, e), 40, .03, states[-1])[0][-1] for e in (.1, 0)], [10.0, 515], .5)

    for name, a, r, want in (("nothing absent", (.7, .7), (.7, .7), (.03, .05)),
                             ("acknowledgement absent", (0, .7), (.9, .7), (1.90, .24)),
                             ("revision absent", (.9, .7), (0, .7), (.38, 8.09)),
                             ("both absent", (0, .7), (0, .7), (9131, 15133))):
        P, V = path(a, r, 20, .5)[1][-1]
        check(f"diagnosis, {name}: backlog, account", [P[0], V[0]], want, 6e-3 if want[0] < 100 else .6)
    check("limited acts, s = 5, level 0.2: burden at rest", path((.2, .2), (.2, .2), 4000, s=5)[0][-1], 12.2, .06)
    check("one-sided change: growth at 0.36 and 0.36, 0.36 and 0.50",
          [growth(matrix((.36, e), (.36, e))) for e in (.36, .5)], [1.008, .985], 6e-4)
    check("same means, growth: both 0.51, and 0.20 with 0.82 (revision 0.29)",
          [growth(matrix(a, (.29, .29))) for a in ((.51, .51), (.2, .82))], [.948, 1.170], 6e-4)
    check("q cannot be identified: largest difference between two transition matrices",
          np.abs(matrix((.5, .5), (.5, .5)) - matrix((.5, .5), (.4, .4), u=5 / 12, q=0, h=.25)).max(), 0, 1e-12)
    for (name, feed), want in zip(FEEDS.items(), ((.36, .33, .365), (0, 1.67, .300), (.06, 1.00, .310))):
        own = np.random.default_rng(7)
        wrong = 0
        for _ in range(20_000):
            k, a, r = own.uniform(.01, 2), own.uniform(0, 1, 2), own.uniform(0, 1, 2)
            g = growth(matrix_fed(a, r, k, feed))
            d = [a[i] - (1 - r[i]) * (k * feed(a[i]) + a[i] * U) for i in (0, 1)]
            ok = min(d) > 0 and d[0] * d[1] > a.prod() * (1 - r).prod() * (H * k) ** 2
            wrong += abs(g - 1) >= 1e-7 and (g < 1) != ok
        ks = next(k for k in np.arange(.001, 3, .001) if growth(matrix_fed((1, 1), (0, 0), k, feed)) >= 1)
        es = next(e for e in np.arange(.25, .5, .0002) if growth(matrix_fed((e, e), (e, e), .3, feed)) < 1)
        check(f"account fed by {name}: next act after full repair, k where repair alone fails, common level",
              [.3 * feed(1.), ks, es], want, 6e-3)
        check("  boundary disagrees with the eigenvalue, of 20,000", wrong, 0)
    # Random licensing gain: continues the random stream used above, as in the original run.
    share = []
    for e in (.2, .3, .365, .4, .5):
        n = 0
        for _ in range(400):
            P, V = np.zeros(2), np.zeros(2)
            for _ in range(500):
                kk = .3 * np.exp(rng.normal(-.125, .5, 2))
                P, V = step(P, V, e, e, kk)
                if (P + V).max() > K:
                    n += 1
                    break
        share.append(n / 400)
    check("random gain: share broken at 0.3, 0.365, 0.4", share[1:4], [1, .97, 0], .006)

    runs = {}
    for mode, a, r, st in (("intact", .51, .29, .40), ("anyone", .53, .27, .37), ("no exit", 0, 0, 0), ("observe", 0, 0, 0)):
        z = [population(mode, seed) for seed in range(10)]
        runs[mode] = np.array([x[0] for x in z])
        late = runs[mode][:, -1000:].mean((0, 1))
        check(f"selection, {mode}: alpha, rho, share stable", [*late, np.mean([x[1] for x in z])], [a, r, st], 6e-3)
        if mode == "anyone":
            schedule = [x[2] for x in z]
    z = [population("random", 100 + s, schedule=schedule[s]) for s in range(10)]
    late = np.array([x[0] for x in z])[:, -1000:].mean((0, 1))
    check("selection, random pairs replaced at the same rate: alpha, rho, share stable",
          [*late, np.mean([x[1] for x in z])], [.02, .02, 0], 6e-3)
    return runs


def population(mode, seed, cost=.0005, N=500, T=6000, mut=.05, cap=50., schedule=None):
    g = np.random.default_rng(seed)
    E = np.clip(g.normal(.05, .03, (2, N, 2)), 0, 1)          # E[0] alpha, E[1] rho
    P = np.zeros((N, 2)); V = P.copy(); out = []; replaced = []
    for t in range(T):
        E = np.clip(E - cost, 0, 1)
        X = P + g.exponential(B, P.shape) + .3 * V
        Vn = (1 - E[1]) * (U * V + M * X + H * .3 * V[:, ::-1])
        P = np.minimum((1 - E[0]) * X, cap); V = np.minimum(Vn, cap)
        S = P + V; n = 0
        if mode in ("intact", "anyone", "random"):
            bad = (S > K).any(1)
            if mode == "random":              # as many pairs, but not the failing ones
                bad = np.zeros(N, bool); bad[g.choice(N, schedule[t], replace=False)] = True
            n = int(bad.sum())
            if n:
                source = np.where(~bad)[0] if mode == "intact" and (~bad).any() else np.arange(N)
                i, j = g.choice(source, (n, 2)), g.integers(0, 2, (n, 2))
                E[:, bad] = np.clip(E[:, i, j] + g.normal(0, mut, (2, n, 2)), 0, 1)
                P[bad] = 0; V[bad] = 0
        elif mode == "observe":
            i, s = np.where(g.random((N, 2)) < .01)
            if len(i):
                o, j = g.integers(0, N, len(i)), g.integers(0, 2, len(i))
                ok = S[o].max(1) < S[i].max(1)
                E[:, i[ok], s[ok]] = np.clip(E[:, o[ok], j[ok]] + g.normal(0, mut, (2, ok.sum())), 0, 1)
        out.append(E.mean((1, 2))); replaced.append(n)
    a, r = E
    d = margin(a, r, .3)
    st = (d > 0).all(1) & (d.prod(1) > a.prod(1) * (1 - r).prod(1) * (H * .3) ** 2)
    return np.array(out), st.mean(), replaced


# ---------------------------------------------------------------- paper 2

def talk(start, discounted, who=(1, 1), rate=.2, w=1., T=400):
    """Both levels start at 0 and rise when the person's own stock has grown."""
    P, V, a, r = (np.zeros(2) for _ in range(4))
    who = np.array(who, float); burden = []
    for t in range(1, T + 1):
        P2, V2 = step(P, V, a, r)
        if t >= start:
            s = 1 / (1 + V2 / w) if discounted else np.ones(2)
            a = a + who * rate * s * (1 - a) * (P2 > P + 1e-9)
            r = r + who * rate * s * (1 - r) * (V2 > V + 1e-9)
        P, V = P2, V2
        burden.append((P + V).max())
        if burden[-1] > K:
            return t, np.array(burden)
    return None, np.array(burden)


def latest(discounted, **kw):
    return max([s for s in range(1, 12) if talk(s, discounted, **kw)[0] is None], default=0)


def room(e):
    """Largest incident that can recur at every step at common level e and k = 0.3; None if unstable."""
    A = matrix((e, e), (e, e))
    if growth(A) >= 1:
        return None
    x = np.linalg.solve(np.eye(4) - A, (1 - e) * np.array([1, M, 1, M]))
    return K / (x[0] + x[1])


def world(rng, e, bmax, n=2000, T=500):
    P = np.zeros((n, 2)); V = P.copy(); top = np.zeros(n)
    k, b = rng.uniform(0, .3, (n, 2)), rng.uniform(0, bmax, (n, 2))
    for _ in range(T):
        new = rng.random((n, 2)) < .1
        k = np.where(new, rng.uniform(0, .3, (n, 2)), k)
        b = np.where(new, rng.uniform(0, bmax, (n, 2)), b)
        X = P + b + k * V
        P, V = (1 - e) * X, (1 - e) * (U * V + M * X + H * k[:, ::-1] * V[:, ::-1])
        top = np.maximum(top, (P + V).max(1))
    return int((top > K).sum())


RULES = {  # limit, reaction, review, inherit
    "fixed, fitted": (5., .2, 0, 0), "fixed, strict": (.5, .1, 0, 0), "random": (5., .2, 3, 0),
    "only 2 revises": (5., .2, 2, 0), "both revise": (5., .2, 1, 0), "revise and pass on": (5., .2, 1, 1)}
WORLDS = {"harder": (.3, .9), "much harder": (.3, 2.), "calm then harder": (-.1, .9)}


def second_order():
    with tempfile.TemporaryDirectory() as d:
        lib = Path(d) / "second_order.so"
        subprocess.run(["cc", "-O2", "-shared", "-fPIC", "-o", str(lib), str(HERE / "second_order.c"), "-lm"], check=True)
        sim = ctypes.CDLL(str(lib)).sim
        i, f = ctypes.c_int, ctypes.c_double
        sim.argtypes = [ctypes.c_uint64, i, f, f, f, f, i, i, i, ctypes.c_void_p]
        res = {}
        for w, (k0, k1) in WORLDS.items():
            for rule, (th, et, review, inherit) in RULES.items():
                runs = []
                for s in range(5):
                    o = np.zeros((24, 7))
                    sim(300 + s, 6000, k0, k1, th, et, review, inherit, 24, o.ctypes.data)
                    runs.append(o / (1000 * 6000 / 24))
                res[w, rule] = np.array(runs)     # per pair per step
    return res


def paper_two():
    print("\nAlignment lies in the bounds")
    check("latest start, discounted message, rate 0.1, 0.2, 0.4", [latest(True, rate=e) for e in (.1, .2, .4)], [3, 5, 7])
    check("latest start, agreed signal", [latest(False, rate=e) for e in (.1, .2, .4)], [8, 9, 10])
    check("break step if only person 2 responds, from step 1", talk(1, False, (0, 1))[0], 11)
    windows = [latest(True, rate=e, w=w) for e in (.1, .2, .4) for w in (.5, 1, 3)]
    check("discounted windows for w = 0.5 to 3: lowest, highest", [min(windows), max(windows)], [2, 8])

    check("no room at level 0.30", room(.30) is None, True)
    check("largest sustainable incident at 0.37, 0.40, 0.50, 0.60, 0.70", [room(e) for e in (.37, .4, .5, .6, .7)],
          [.10, .77, 3.62, 8.00, 15.43], 6e-3)
    rng = np.random.default_rng(5)
    broken = {e: world(rng, e, room(e)) for e in (.4, .5, .6)}
    check("changing worlds broken at level 0.5, of 2,000", broken[.5], 0)
    check("changing worlds broken at level 0.3, of 2,000", world(rng, .3, .05), 555)

    res = second_order()
    want = {"fixed, fitted": (26.3, 113.3, 46.5, .35), "fixed, strict": (0, 11.7, 0, .50), "random": (17.3, 64.4, 20.9, .45),
            "only 2 revises": (16.3, 99.8, 35.1, .61), "both revise": (2.4, 44.7, 15.0, .40),
            "revise and pass on": (.3, 1.9, 1.4, .41)}
    for rule, w in want.items():
        late = [1000 * res[x, rule][:, -6 if x != "calm then harder" else 16:, 0].mean() for x in WORLDS]
        # Rounding differs between compilers and processors, and this simulation amplifies it.
        check(f"{rule}: breaks in three worlds", late, w[:3], np.maximum(.06, .05 * np.array(w[:3])))
        check(f"{rule}: effort in the harder world", res["harder", rule][:, :, 1].mean(), w[3], .01)
    late = res["harder", "only 2 revises"][:, -6:]
    two = late[:, :, 6].mean()
    check("only 2 revises: late effort of person 2, person 1", [two, 2 * late[:, :, 1].mean() - two], [.82, .37], .011)
    return res


# ---------------------------------------------------------------- figures

def figures(runs, res):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Arial", "Liberation Sans", "DejaVu Sans"],
                         "font.size": 9, "axes.labelsize": 9, "axes.titlesize": 9, "axes.titlelocation": "left",
                         "legend.fontsize": 8, "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.frameon": False,
                         "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": .8,
                         "savefig.dpi": 300, "savefig.bbox": "tight"})
    BLUE, ORANGE, GREY, RED = "#1B4F8A", "#C4661F", "#5B5B5B", "#B23A2E"
    COL, STY = {.3: BLUE, .1: ORANGE, .03: GREY}, {.3: "-", .1: "--", .03: ":"}
    al = np.linspace(.001, 1, 2000)
    need = lambda k: np.clip(1 - al / (M * k + al * (U + H * k)), 0, 1)

    def panels(height=3.2, **kw):
        fig, axs = plt.subplots(1, 2, figsize=(6.9, height), layout="constrained", **kw)
        for ax, letter in zip(axs, "ab"):
            ax.text(-.18, 1.02, letter, transform=ax.transAxes, fontsize=10, fontweight="bold", va="bottom")
        return fig, *axs

    def log(ax, ticks, labels, **kw):
        ax.set(yscale="log", **kw); ax.set_yticks(ticks, labels); ax.minorticks_off()

    def save(fig, name):
        fig.savefig(FIGURES / name); plt.close(fig); print("drew", name)

    below = dict(loc="upper center", bbox_to_anchor=(.5, -.2))

    fig, a1, a2 = panels()
    for name, a, r, c, ls in (("nothing absent", (.7, .7), (.7, .7), BLUE, "-"),
                              ("acknowledgement absent", (0, .7), (.9, .7), ORANGE, "--"),
                              ("revision absent", (.9, .7), (0, .7), GREY, "-."), ("both absent", (0, .7), (0, .7), RED, ":")):
        st = path(a, r, 60, .5)[1][1:]
        for ax, j in ((a1, 0), (a2, 1)):
            y = np.array([s[j][0] for s in st]); n = np.where(y > 300)[0]; n = n[0] + 1 if len(n) else 60
            ax.plot(range(1, n + 1), y[:n], color=c, ls=ls, lw=1.8, label=name)
    for ax, t in ((a1, "Person 1's backlog P"), (a2, "Person 1's account V")):
        log(ax, [.01, .1, 1, 10, 100], ["0.01", "0.1", "1", "10", "100"], xlabel="Step", ylabel=t, ylim=(.003, 400), xlim=(0, 61))
    fig.legend(*a1.get_legend_handles_labels(), loc="outside lower center", ncols=4)
    save(fig, "missing-1-diagnosis.png")

    fig, a1, a2 = panels()
    a1.fill_between(al, need(.3), 1, color=BLUE, alpha=.12, lw=0)
    for k in (.3, .1, .03):
        a1.plot(al, need(k), color=COL[k], ls=STY[k], lw=1.8, label=f"k = {k}")
    a1.text(.62, .76, "stable at k = 0.3", color=BLUE, fontsize=8)
    a1.set(xlabel="Acknowledgement α (both people)", ylabel="Revision ρ (both people)", xlim=(-.02, 1.02), ylim=(-.03, 1.03))
    a1.legend(loc="upper right", bbox_to_anchor=(1, .66), title="Licensing gain", title_fontsize=8)
    X, Y = np.meshgrid(*[np.linspace(0, 1, 801)] * 2)
    for k in (.3, .1):
        d1, d2 = margin(X, X, k), margin(Y, Y, k)
        ok = ((d1 > 0) & (d2 > 0) & (d1 * d2 > X * Y * (1 - X) * (1 - Y) * (H * k) ** 2)).astype(float)
        if k == .3:
            a2.contourf(X, Y, ok, levels=[.5, 1.5], colors=[BLUE], alpha=.12)
        a2.contour(X, Y, ok, levels=[.5], colors=[COL[k]], linestyles=[STY[k]], linewidths=1.8)
    a2.plot([.3], [1], "o", color="k", ms=5, clip_on=False)
    a2.annotate("levels 0.3 and 1:\nunstable at k = 0.3", (.3, 1), (.47, .93), fontsize=8, va="top",
                arrowprops=dict(arrowstyle="-", lw=.7, shrinkB=3))
    a2.text(.55, .55, "stable at k = 0.3", color=BLUE, fontsize=8)
    a2.text(.6, .07, "boundary at k = 0.1", color="#A8530F", fontsize=8)
    a2.set(xlabel="Person 1 level (α = ρ)", ylabel="Person 2 level (α = ρ)", xlim=(-.02, 1.02), ylim=(-.03, 1.05))
    save(fig, "missing-2-boundary.png")

    fig, a1, a2 = panels()
    for name, lv, sw, c, ls in (("neither", (0, 0), None, RED, "-"), ("person 2 only", (0, 1), None, RED, "--"),
                                ("both 0.3", (.3, .3), None, ORANGE, "-."), ("both 0.5", (.5, .5), None, BLUE, "-"),
                                ("switch to 0.5 at step 8", (0, 0), (8, .5), BLUE, ":")):
        y = path(lv, lv, 45, switch=sw)[0]; n = break_step(y); n = n + 1 if n else 46
        a1.plot(range(1, n), y[1:n], color=c, ls=ls, lw=1.8, label=name)
    a1.axhline(K, color="#6B6B6B", lw=.8)
    a1.text(45, 22, "relationship breaks (K = 20)", ha="right", va="bottom", fontsize=8, color="#4A4A4A")
    log(a1, [.1, 1, 10], ["0.1", "1", "10"], xlabel="Step", ylabel="Larger personal burden (P + V)", ylim=(.05, 60))
    start = path((0, 0), (0, 0), 11)[1][-1]
    for k, c in ((.3, BLUE), (.03, ORANGE)):
        for e, ls in ((0, "-"), (.1, "--")):
            y = path((e, e), (e, e), 40, k, start)[0]; n = np.where(y > 3000)[0]; n = n[0] + 1 if len(n) else 41
            a2.plot(range(n), y[:n], color=c, ls=ls, lw=1.8, label=f"k = {k}, level {e}")
    log(a2, [10, 100, 1000], ["10", "100", "1k"], xlabel="Steps after the break", ylabel="Larger personal burden (P + V)", ylim=(5, 4000))
    a1.legend(ncols=2, **below); a2.legend(ncols=2, **below)
    save(fig, "missing-3-trajectories.png")

    fig, a1, a2 = panels()
    t = np.arange(6000)
    for mode, ls, name in (("intact", "-", "exit possible"), ("no exit", "--", "exit impossible")):
        for j, c, s in ((0, BLUE, "α"), (1, ORANGE, "ρ")):
            z = runs[mode][:, :, j]
            a1.plot(t, z.mean(0), color=c, ls=ls, lw=1.8, label=f"{s}, {name}")
            if mode == "intact":
                a1.fill_between(t, z.min(0), z.max(0), color=c, alpha=.12, lw=0)
    a1.set(xlabel="Step", ylabel="Population mean level", ylim=(-.03, 1))
    a1.set_xticks([0, 2000, 4000, 6000], ["0", "2k", "4k", "6k"]); a1.legend(loc="upper left", ncols=2)
    a2.plot(al, need(.3), color=BLUE, lw=1.8, label="boundary for equal levels")
    for mode, mk, c, fill, name in (("intact", "o", ORANGE, ORANGE, "copy from an intact pair"), ("anyone", "^", "#3A3A3A", "none", "copy from anyone")):
        z = runs[mode][:, -1000:].mean(1)
        a2.plot(z[:, 0], z[:, 1], mk, ms=5, color=c, mfc=fill, ls="", label=name)
    a2.set(xlabel="Final mean acknowledgement α", ylabel="Final mean revision ρ", xlim=(-.02, 1.02), ylim=(-.03, 1.03))
    a2.legend(loc="upper right")
    save(fig, "missing-4-selection.png")

    fig, a1, a2 = panels(3.3)
    for name, disc, s, who, c, ls in (("no conversation", False, 999, (1, 1), RED, "-"),
                                      ("only person 2 responds", False, 1, (0, 1), RED, "--"),
                                      ("discounted message, from step 5", True, 5, (1, 1), ORANGE, "-."),
                                      ("agreed signal, from step 5", False, 5, (1, 1), BLUE, "-")):
        y = talk(s, disc, who, T=60)[1]
        a1.plot(range(1, len(y) + 1), y, color=c, ls=ls, lw=1.8, label=name)
    a1.axhline(K, color="#6B6B6B", lw=.8); a1.text(60, 23, "relationship breaks", ha="right", fontsize=8, color="#4A4A4A")
    log(a1, [.1, 1, 10], ["0.1", "1", "10"], xlabel="Step", ylabel="Larger burden (P + V)", ylim=(.08, 60))
    rates = np.arange(.05, .62, .05)
    for disc, name, c, mk in ((True, "discounted message", ORANGE, "o-."), (False, "agreed signal", BLUE, "s-")):
        a2.plot(rates, [latest(disc, rate=e) for e in rates], mk, color=c, ms=4, lw=1.5, label=name)
    a2.axhline(11, color="#6B6B6B", lw=.8); a2.text(.05, 11.2, "break without conversation", fontsize=8, color="#4A4A4A", va="bottom")
    a2.set(xlabel="Learning rate per step", ylabel="Latest effective start (step)", ylim=(-.5, 12.5))
    a1.legend(**below); a2.legend(**below)
    save(fig, "bounds-1-conversation.png")

    fig, a1, a2 = panels(3.5, sharey=True)
    x = (np.arange(24) + .5) * 250
    for ax, w, title in ((a1, "much harder", "World becomes steadily harder"), (a2, "calm then harder", "Long calm, then a harder world")):
        for rule, name, c, ls in (("fixed, fitted", "fixed, fitted to the first world", RED, "-"), ("only 2 revises", "only person 2 revises", RED, "--"),
                                  ("both revise", "both revise", ORANGE, "-."), ("fixed, strict", "fixed, strict", GREY, ":"),
                                  ("revise and pass on", "both revise and pass on", BLUE, "-")):
            z = 1000 * res[w, rule][:, :, 0]
            ax.plot(x, z.mean(0), color=c, ls=ls, lw=1.8, label=name); ax.fill_between(x, z.min(0), z.max(0), color=c, alpha=.12, lw=0)
        ax.set_yscale("symlog", linthresh=.1, linscale=.4)
        ax.set(xlabel="Step", title=title, ylim=(-.02, 250), xlim=(-100, 6100))
        ax.set_xticks([0, 2000, 4000, 6000], ["0", "2k", "4k", "6k"])
    a1.set_yticks([0, .1, 1, 10, 100], ["0", "0.1", "1", "10", "100"]); a1.set_ylabel("Breaks per 1,000 pairs per step")
    fig.legend(*a1.get_legend_handles_labels(), loc="outside lower center", ncols=3)
    save(fig, "bounds-2-second-order.png")


if __name__ == "__main__":
    runs, res = paper_one(), paper_two()
    if "--figures" in sys.argv:
        figures(runs, res)
    if failed:
        sys.exit(f"{len(failed)} reported number(s) not reproduced: " + "; ".join(failed))
    print("\nEvery number checked here agrees with the manuscripts.")
