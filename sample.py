"""Optional floating-point experiment for Section 7, using midpoint quadrature.

This only tests the sign and scale of the small-t expansion. Use check.py for
the rational calculation. The univalence proof is analytic.
"""

import numpy as np


def expansion(t, count):
    theta = 2 * np.pi * (np.arange(count) + 0.5) / count
    z = np.exp(1j * theta)
    u = np.cos(theta)
    w = np.array([u, 2 * u**2 - 1, 0.5 / np.cos(theta / 2) ** 2])

    def displacement(r):
        x = (
            -0.25 / np.sin(theta / 2) ** 2
            + ((r * z**2 + 1j * t * z**3) * (1 + z) ** 2).real
        )
        # Evaluate 1+v without cancellation near theta=pi.
        extra = ((r * z**2 + 1j * t * z**3) * (1 + z) ** 2).real
        p = (-0.5 * (np.cos(theta / 2) / np.sin(theta / 2)) ** 2 + 2 * extra) / x
        v = p - 1
        seed = -2 * p * (8 * v**4 - 8 * v**2 + 1)
        columns = np.array([p**2 * v, p**2 * (2 * v**2 - 1), p])
        correction = np.linalg.solve(w @ columns.T, -w @ seed)
        trace = seed + correction @ columns
        d1 = 2 * np.mean(trace * np.sin(theta))
        d2 = 2 * np.mean(trace * np.sin(2 * theta))
        return t * (d2 - 2 * d1) / (1 + t * d1)

    r = 0.0
    for _ in range(10):
        r = displacement(r)
    assert abs(displacement(r) - r) < 1.0e-14
    return r / t**2


if __name__ == "__main__":
    for t in (1e-3, 3e-4, 1e-4, 3e-5, 1e-5):
        print(f"{t:.1e}", *(f"{expansion(t, n):.9f}" for n in (512, 1024, 2048)))
