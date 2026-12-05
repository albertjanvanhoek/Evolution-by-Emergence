"""Grokking modular addition at prime and composite moduli (D60).

A two-layer MLP learns (a + b) mod n from 30% of all pairs. Numpy only.
See PLAN.md for the pre-registered design.

Usage:
    python grokking.py --moduli 96 97 --seeds 0 1 --out tuning.jsonl
    python grokking.py --moduli 107 108 ... 116 --seeds 0 1 2 3 4 --out runs.jsonl
"""

import argparse
import json
import math
import time

import numpy as np


def fourier_power(W, n):
    """Power of the rows of W (n x H) at frequencies 1 .. n//2, summed over columns."""
    F = np.fft.rfft(W.astype(np.float64), axis=0)  # frequencies 0 .. n//2
    return (np.abs(F) ** 2).sum(axis=1)[1 : n // 2 + 1]


def divisor_share(Ws, n):
    P = sum(fourier_power(W, n) for W in Ws)
    f = np.arange(1, n // 2 + 1)
    shares = np.array([math.gcd(int(k), n) > 1 for k in f])
    D = float(P[shares].sum() / P.sum())
    B = float(shares.mean())
    return D, B


def train(n, seed, H=256, frac=0.3, lr=1e-3, wd=1.0, betas=(0.9, 0.98),
          T=20000, every=25, eps=1e-8):
    rng = np.random.default_rng(seed)
    a, b = np.meshgrid(np.arange(n), np.arange(n), indexing="ij")
    a, b = a.ravel(), b.ravel()
    y = (a + b) % n
    perm = rng.permutation(n * n)
    k = int(round(frac * n * n))
    tr, te = perm[:k], perm[k:]

    # one-hot matrices for the training set (used for the backward pass)
    Atr = np.zeros((k, n), np.float32); Atr[np.arange(k), a[tr]] = 1
    Btr = np.zeros((k, n), np.float32); Btr[np.arange(k), b[tr]] = 1
    ytr = y[tr]

    params = {
        "Wa": rng.normal(0, 1, (n, H)).astype(np.float32) / math.sqrt(2),
        "Wb": rng.normal(0, 1, (n, H)).astype(np.float32) / math.sqrt(2),
        "Wo": rng.normal(0, 1, (H, n)).astype(np.float32) / math.sqrt(H),
    }
    m = {key: np.zeros_like(v) for key, v in params.items()}
    v2 = {key: np.zeros_like(v) for key, v in params.items()}

    def acc(idx):
        z = params["Wa"][a[idx]] + params["Wb"][b[idx]]
        logits = np.maximum(z, 0) @ params["Wo"]
        return float((logits.argmax(1) == y[idx]).mean())

    M = G = None
    t0 = time.time()
    for step in range(1, T + 1):
        z = params["Wa"][a[tr]] + params["Wb"][b[tr]]
        h = np.maximum(z, 0)
        logits = h @ params["Wo"]
        logits -= logits.max(1, keepdims=True)
        p = np.exp(logits); p /= p.sum(1, keepdims=True)
        p[np.arange(k), ytr] -= 1
        dlog = p / k
        grads = {"Wo": h.T @ dlog}
        dz = (dlog @ params["Wo"].T) * (z > 0)
        grads["Wa"] = Atr.T @ dz
        grads["Wb"] = Btr.T @ dz
        for key in params:
            m[key] = betas[0] * m[key] + (1 - betas[0]) * grads[key]
            v2[key] = betas[1] * v2[key] + (1 - betas[1]) * grads[key] ** 2
            mh = m[key] / (1 - betas[0] ** step)
            vh = v2[key] / (1 - betas[1] ** step)
            params[key] *= (1 - lr * wd)
            params[key] -= lr * mh / (np.sqrt(vh) + eps)
        if step % every == 0:
            if M is None and acc(tr) >= 0.99:
                M = step
            if M is not None and G is None and acc(te) >= 0.99:
                G = step
                break
    D, B = divisor_share([params["Wa"], params["Wb"]], n)
    return {
        "n": n, "seed": seed, "H": H, "lr": lr, "wd": wd, "T": T,
        "M": M, "G": G, "grokked": G is not None,
        "train_acc": acc(tr), "test_acc": acc(te),
        "D": D, "B": B, "steps_run": step, "seconds": round(time.time() - t0, 1),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--moduli", type=int, nargs="+", required=True)
    ap.add_argument("--seeds", type=int, nargs="+", required=True)
    ap.add_argument("--H", type=int, default=256)
    ap.add_argument("--lr", type=float, default=1e-3)
    ap.add_argument("--wd", type=float, default=1.0)
    ap.add_argument("--T", type=int, default=20000)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    for n in args.moduli:
        for s in args.seeds:
            r = train(n, s, H=args.H, lr=args.lr, wd=args.wd, T=args.T)
            print(json.dumps(r), flush=True)
            with open(args.out, "a") as f:
                f.write(json.dumps(r) + "\n")


if __name__ == "__main__":
    main()
