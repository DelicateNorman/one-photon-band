"""Independent matrix exponential comparison and rejection checks."""

from fractions import Fraction as F
from pathlib import Path
import json
from runpy import run_path

import numpy as np
from scipy.linalg import expm


def overflow(delta, steps, rate):
    # Column-major vectorization; include an absorbing count >= 2.
    E = np.diag([0, 1])
    J = np.array([[0, 1], [0, 0]])
    gain = rate * np.kron(J, J)
    transfer = np.array([[0, 0, 0], [1, 0, 0], [0, 1, 1]])
    y = np.eye(12)[:, 0]
    for t, v, w in steps:
        u = complex(v, w)
        H = np.array([[0, -1j * u.conjugate()], [1j * u, delta]])
        K = -1j * H - rate * E / 2
        D = np.kron(np.eye(2), K) + np.kron(K.conj(), np.eye(2))
        A = np.kron(np.eye(3), D) + np.kron(transfer, gain)
        y = expm(float(t) * A) @ y
    assert abs(sum(y[[0, 3, 4, 7, 8, 11]]) - 1) < 3e-13
    return sum(y[[0, 7, 8, 11]]).real


def audit():
    src = Path(__file__).resolve().parent
    check = run_path(str(src / "certify.py"))
    example = json.loads((src / "case.json").read_text())
    steps = [tuple(map(F, v)) for v in example["steps"]]
    rate = F(example["gamma"])
    values = [overflow(d, steps, float(rate)) for d in np.linspace(-1, 1, 721)]
    print("721 detunings, three count blocks; maximum", max(values))
    assert 0.0450062210 <= max(values) <= 0.0528187211
    for i in [0, 127, 360, 557, 720]:
        delta = F(i - 360, 360)
        y, rad = check["point"](rate, delta, steps, 26)
        assert abs(values[i] - float(y)) < 3e-13 and rad < F(1, 10**16)
        # A dark wait following the drive cannot change the final count law.
        assert (
            abs(overflow(float(delta), steps + [(50, 0, 0)], float(rate)) - values[i])
            < 3e-13
        )
    assert overflow(1, [(50, 0, 0)], float(rate)) == 1
    print("five detunings matched, final waits and zero-drive limit checked")
    for patch, reason in [
        ({"steps": [[1, "51/100", 0]]}, "bad drive"),
        ({"gamma": 0}, "bad settings"),
        (
            {"steps": [[1, 0, 0]], "degree": 15, "intervals": 6, "claim": "9/10"},
            "unproved upper bound",
        ),
        ({"degree": 5, "claim": "1/100", "intervals": 4}, "unproved upper bound"),
    ]:
        try:
            check["check"](example | patch)
        except ValueError as failure:
            assert str(failure) == reason
            print("rejected", patch, reason)
        else:
            raise AssertionError("bad certificate passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    audit()
