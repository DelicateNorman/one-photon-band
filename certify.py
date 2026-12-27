"""Exact rational upper bound on worst photon-count failure for a step pulse."""

from fractions import Fraction as F
from math import factorial
import json
import sys


def action(x, v, w, rate, delta):
    out = []
    for j in (0, 4):
        a, b, p, q = x[j : j + 4]
        flux = 2 * (v * p + w * q)
        out.extend(
            [
                -flux + (rate * x[1] if j else 0),
                flux - rate * b,
                v * (a - b) + delta * q - rate * p / 2,
                w * (a - b) - delta * p - rate * q / 2,
            ]
        )
    return out


def norm_bound(x):
    return sum(abs(a) * (2 if j % 4 >= 2 else 1) for j, a in enumerate(x))


def point(rate, delta, steps, N):
    y = [F(1)] + [F(0)] * 7
    rem = F(0)
    for t, v, w in steps:
        # Semigroup contraction bounds the propagated old errors.
        B = 2 + 2 * rate
        rem += norm_bound(y) * (t * B) ** (N + 1) / factorial(N + 1)
        term = y
        for j in range(1, N + 1):
            term = [t * s / j for s in action(term, v, w, rate, delta)]
            y = [a + b for a, b in zip(y, term)]
    return 1 - y[1] - y[4], rem


def band(rate, steps, M, N):
    if not (0 < rate < 1 and type(M) is int and M >= 1 and type(N) is int and N >= 1):
        raise ValueError("bad settings")
    if not steps or any(t <= 0 or 4 * (v * v + w * w) > 1 for t, v, w in steps):
        raise ValueError("bad drive")
    T = sum(t for t, _, _ in steps)
    vals = [point(rate, F(2 * j - M, M), steps, N) for j in range(M + 1)]
    pad = T * T / (2 * M * M)
    return (
        max(v - r for v, r in vals),
        max(v + r for v, r in vals) + pad,
        max(r for _, r in vals),
    )


def num(x):
    if type(x) not in (str, int):
        raise ValueError("use strings or integers")
    return F(x)


def check(row):
    rate = num(row["gamma"])
    steps = [tuple(map(num, step)) for step in row["steps"]]
    lo, hi, rem = band(rate, steps, row["intervals"], row["degree"])
    scale = 10**10
    print(
        "outward lower, upper in 1e-10 units",
        int(lo * scale // 1),
        int(-(-hi * scale // 1)),
    )
    print("largest Taylor remainder, approximate", float(rem))
    if hi > num(row["claim"]):
        raise ValueError("unproved upper bound")
    print("certified at gamma", rate, "failure at most", row["claim"])


if __name__ == "__main__":
    with open(sys.argv[1]) as f:
        check(json.load(f))
