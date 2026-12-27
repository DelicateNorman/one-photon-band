"""Two independent representations of the exactly-one-photon failure probability."""

from math import pi, sqrt, cosh, tanh, atan, atanh
import numpy as np
from scipy.integrate import solve_ivp, quad
from numpy.polynomial.legendre import leggauss


def risk(beta, delta):
    d = beta**2 - 1 - delta**2
    if abs(d) < 1.0e-12:
        return 0.5
    return (atan(sqrt(d)) / sqrt(d) if d > 0 else atanh(sqrt(-d)) / sqrt(-d)) / 2


def chirp(L, beta, delta):
    gamma = np.exp(-L)
    tau = L / (pi * (beta - max(1, sqrt(beta * beta - 1))))

    def no(s, g):
        v = 0.5 / cosh(s)
        return tau * np.array([[0, -v], [v, -g / 2 - 1j * (delta + beta * tanh(s))]])

    def solve(fun, a, b, y):
        z = solve_ivp(
            fun,
            (a, b),
            np.array(y, dtype=complex),
            rtol=2.0e-12,
            atol=2.0e-14,
            method="DOP853",
            dense_output=True,
        )
        assert z.success
        return z.sol

    f = solve(lambda s, y: no(s, gamma) @ y, -L, L, [1, 0])
    back = solve(lambda s, y: -y @ no(s, gamma), L, -L, [1, 0])
    # Integrate the conditional probability of at least one more jump.
    x, w = leggauss(480)
    miss = abs(f(L)[0]) ** 2
    multi = (
        gamma
        * tau
        * L
        * np.dot(w, abs(f(L * x)[1]) ** 2 * (1 - abs(back(L * x)[0]) ** 2))
    )

    # Solve the forward counting master equation (including overflow).
    def master(s, y):
        A = no(s, gamma)
        Y = y.reshape(3, 2, 2)
        d = A @ Y + Y @ A.conj().T
        d[1, 0, 0] += gamma * tau * Y[0, 1, 1]
        d[2, 0, 0] += gamma * tau * (Y[1, 1, 1] + Y[2, 1, 1])
        return d.flatten()

    R = solve(master, -L, L, [1] + [0] * 11)(L).real.reshape(3, 2, 2)
    assert abs(sum(np.trace(q) for q in R) - 1) < 1e-10
    fail = R[0, 0, 0] + R[1, 1, 1] + np.trace(R[2])
    err = abs(fail - miss - multi)
    assert err < 2e-6 * L * gamma
    v = solve(lambda s, y: no(s, 0) @ y, -L, L, [1, 0])
    exact = (cosh(pi * tau * delta) + cosh(pi * tau * sqrt(beta**2 - 1))) / (
        cosh(pi * tau * delta) + cosh(pi * tau * beta)
    )
    assert abs(abs(v(L)[0]) - sqrt(exact)) <= 2 * tau * gamma + 2e-10
    print(
        "L beta delta",
        L,
        round(beta, 4),
        delta,
        "count ratio",
        round(fail / (gamma * L), 7),
        "multi ratio",
        round(multi / (gamma * L), 7),
        "two-method discrepancy",
        f"{err:.2g}",
    )


def analytic():
    worst = 0
    for beta in [1.05, 1.2, sqrt(2), 1.5, 2.0, 5.0]:
        for delta in np.linspace(-1, 1, 33):

            def D(z):
                return 1 - z * z + (delta + beta * z) ** 2

            value = quad(lambda y: 0.25 / D(y), -1, 1, epsabs=1e-13, epsrel=1e-13)[0]
            worst = max(worst, abs(value - risk(beta, delta)))
    print("198 risk quadratures", worst)
    assert worst < 1.0e-11


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    analytic()
    for L in [6, 10, 14, 18]:
        for d in [0, 0.6, 1]:
            chirp(L, sqrt(2), d)
    chirp(10, 1.2, 0.7)
    chirp(10, 1.9, -1)
