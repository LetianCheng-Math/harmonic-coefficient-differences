"""Exact Laurent-polynomial checks for Section 7. Run with Python 3.10+."""

from fractions import Fraction as F
from itertools import permutations


class L(dict):
    """Finite Laurent series with rational coefficients."""

    def __add__(self, other):
        if not isinstance(other, L):
            other = L({0: other})
        return L(
            {j: self.get(j, 0) + other.get(j, 0) for j in self.keys() | other.keys()}
        )

    __radd__ = __add__

    def __mul__(self, other):
        if not isinstance(other, L):
            other = L({0: other})
        ret = L()
        for j, a in self.items():
            for k, b in other.items():
                ret[j + k] = ret.get(j + k, 0) + a * b
        return ret

    __rmul__ = __mul__

    def __pow__(self, n):
        ret = L({0: 1})
        for _ in range(n):
            ret *= self
        return ret

    def avg(self):
        return self.get(0, 0)


def check():
    z = L({1: 1})
    w = L({-1: 1})
    u = F(1, 2) * (z + w)
    C = z**3 * (1 + z) ** 2
    mirror = w**3 * (1 + w) ** 2
    real = F(1, 2) * (C + mirror)
    i_imag = F(1, 2) * (C + (-1) * mirror)
    dr_over_i = L({j: j * v for j, v in real.items()})
    # The seed -Re C has zero moments against cos(theta), cos(2theta)
    # and 1/(1+cos(theta)). Cancel the denominator for the last.
    T4 = 8 * u**4 + (-8) * u**2 + 1
    assert not any((real + (-2) * (1 + u) * T4).values())
    assert (real * u).avg() == (real * (2 * u**2 + (-1))).avg() == T4.avg() == 0
    v = [(1 + u) * u, (1 + u) * (2 * u**2 + (-1)), L({0: 1})]
    gram = [[(x * y).avg() for x in v] for y in v]
    det = 0
    for a, b, c in permutations(range(3)):
        sign = (-1) ** ((a > b) + (a > c) + (b > c))
        det += sign * gram[0][a] * gram[1][b] * gram[2][c]
    assert det > 0
    gain = (-4) * ((1 + (-1) * u) ** 3 * i_imag * dr_over_i).avg()
    assert gain == 12
    assert ((1 + (-1) * u) ** 3 * (1 + u) ** 2).avg() == F(3, 8)
    print("Moment matrix determinant", det)
    print("Derivative of D_2/2 - D_1", gain)
    print("Quadratic term in a_2 - 2", 2 * gain)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check()
