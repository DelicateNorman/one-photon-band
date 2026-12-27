"""Numerical stress test of the cut and filter bounds with long waits."""

import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad
from scipy.optimize import brentq

g = np.array([1, 0], complex)
c = np.sqrt(2) - 1
r0 = 2 - np.sqrt(3)


def mat(v, rate):
    return np.array([[0, -np.conj(v)], [v, -rate / 2]], complex)


def mass(x):
    return np.vdot(x, x).real


def test(rate, pause):
    # Same resonant pulse with a dark wait before a small second pulse.
    steps = [(np.pi, 0.5), (pause, 0.0), (0.12, 0.31 - 0.32j)]
    T = sum(t for t, v in steps)

    def advance(pair, y, lam=rate):
        t, v = pair
        return expm(t * mat(v, lam)) @ y

    def column(left, right):
        y = g
        clock = 0
        for t, v in steps:
            span = max(0, min(clock + t, right) - max(clock, left))
            if span > 0:
                y = advance((span, v), y)
            clock += t
        return y

    def split(f, lo, hi):
        stops = np.cumsum([0] + [t for t, v in steps])
        return sum(
            quad(f, max(lo, a), min(hi, b), epsabs=1e-12)[0]
            for a, b in zip(stops, stops[1:])
            if max(lo, a) < min(hi, b)
        )

    def more(t):
        return 1 - abs(column(t, T)[0]) ** 2

    fail = abs(column(0, T)[0]) ** 2 + rate * split(
        lambda t: abs(column(0, t)[1]) ** 2 * more(t), 0, T
    )
    s = T
    if mass(column(0, T)) < 1 - c:
        s = brentq(lambda t: mass(column(0, t)) - 1 + c, 0, T)
        assert more(s) <= fail / c
    assert 0 < fail < c

    def cost(a, b):
        def coherence(t):
            z = column(a, t)
            return abs(z[0] * z[1]) ** 2 / mass(z) ** 2

        return split(coherence, a, b)

    W2 = cost(0, s) + cost(s, T)
    assert rate * W2 <= fail * ((1 + c) / (1 - c) + 1 / (c - fail))
    z = g
    filtered = 0j
    energy = 0
    for t, v in steps:
        z = advance((t, v), z, 4)
        base = v / 2
        trans = filtered - base
        energy += t * abs(base) ** 2 + abs(trans) ** 2 * (-np.expm1(-4 * t)) / 4
        energy += (np.conj(base) * trans).real * (-np.expm1(-2 * t))
        filtered = base + trans * np.exp(-2 * t)
    assert np.sqrt(energy) <= (1 + rate / 4) * np.sqrt(W2) + 0.25
    loss = -np.log(abs(z[0]) ** 2)
    assert loss <= 4 * energy / (1 - r0 / 4) ** 2 + np.log1p(r0**2)
    print(
        "gamma*T, cut, resonance failure, gamma*W^2, filter energy",
        *(round(x, 8) for x in [rate * T, s, fail, rate * W2, energy]),
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    for rate in (0.01, 0.001):
        for scale in (0.05, 0.58, 5, 80):
            test(rate, scale / rate)
