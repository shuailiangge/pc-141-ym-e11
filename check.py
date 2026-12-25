"""Exact checks of the binary example in Sections 2, 3 and 5. Python 3.10+."""
from itertools import product, combinations
from fractions import Fraction

planes = tuple(combinations(range(4), 2))
fluxes = list(product(range(2), repeat=6))
zero = fluxes[0]


def sign(b):
    return (-1)**((b[0]*b[5] - b[1]*b[4] + b[2]*b[3]) % 2)


def project(b, i, electric):
    return tuple(x if ((i in h) == electric) else 0 for h, x in zip(planes, b))


def add(a, b):
    return tuple(x ^ y for x, y in zip(a, b))


def verify():
    assert len(fluxes) == 64
    assert sum(sign(b) > 0 for b in fluxes) == 36
    assert sum(map(sign, fluxes)) == 8
    print("Unsigned terms 64, positive signed terms 36, signed mass at equal weights 8")
    for i in range(4):
        rows = {project(b, i, False) for b in fluxes}
        el = {project(b, i, True) for b in fluxes}
        for m in rows:
            for x, y in product(el, repeat=2):
                assert sign(add(m, add(x, y))) == sign(add(m, x))*sign(add(m, y))
        assert all(sign(x) == 1 for x in el)
    a, b = fluxes[1], fluxes[32]
    assert sign(add(a, b)) != sign(a)*sign(b)
    print("All four slicings have character rows. The global sign is not a character.")
    packets = [[b for b in fluxes if b != zero and b.index(1) == j] for j in range(6)]
    assert set().union(*map(set, packets)) == set(fluxes) - {zero}
    assert sum(map(len, packets)) == 63
    for plane, packet in zip(planes, packets):
        for i in set(range(4)) - set(plane):
            for m in {project(b, i, False) for b in packet}:
                group = {project(b, i, True) for b in packet if project(b, i, False) == m}
                assert zero in group
                assert all(add(x, y) in group for x, y in product(group, repeat=2))
    print("First-nonzero packet sizes", list(map(len, packets)))
    print("Every surviving row is an electric subgroup on both complementary axes.")
    for volume in (4**4, 6**4):
        weight = Fraction(8**volume * 2**(volume-1+4), 2**(4*volume))
        assert weight == 8
        probabilities = [Fraction(n, n + weight) for n in (1, len(fluxes), sum(map(sign, fluxes)))]
        assert probabilities == [Fraction(1,9), Fraction(8,9), Fraction(1,2)]
    print("Free-label probabilities", *(str(x) for x in probabilities))
    print("These finite checks do not certify the limiting measures or OS spectra.")


if __name__ == "__main__":
    verify()
