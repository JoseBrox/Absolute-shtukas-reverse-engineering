"""Arithmetic checks for the probability-of-the-span estimate, Python 3.10+.

No score projection is simulated. Fractions check the placement and heat
identities on a range of rational data and the numerical margins in the proof.
"""
import json
from fractions import Fraction as F
from itertools import product
from math import ceil, floor

if not __debug__:
    raise SystemExit("Run with assertions enabled")


def margins():
    # e < 3, phi(0) > 1/3, e^2 > 6, sqrt(e) < 2
    assert F(1, 2)*(1-2*F(1, 6)) == F(1, 3)
    seed = F(9, 16)/(10*3*9)
    assert seed > F(1, 500)
    assert F(2, 16) <= F(1, 8) and F(10, 80) <= F(1, 8)
    assert 3**2 < 16 and 3 < 80
    final = F(11, 16)/(500*16*80)
    assert final > F(1, 10**6)
    assert F(64, 7)+F(1, 4) < 10
    box = F(11, 8000)*F(31, 96)*F(64, 9)*F(4, 25)
    assert box > F(1, 2000)
    return {"symmetric_above": str(seed), "probability_at_least": str(final),
            "AP27AV_box_above": str(box)}


def grid(lo, hi, width, phase):
    # Keep the full translated cells that meet the given closed interval.
    left = ceil(lo/width-phase-F(1, 2))
    right = floor(hi/width-phase+F(1, 2))
    a, b = (left+phase)*width, (right+phase)*width
    assert lo-width/2 <= a <= lo+width/2
    assert hi-width/2 <= b <= hi+width/2
    assert a <= b
    return a, (floor((left+right)/2)+phase)*width, b


def placement(v, d, widths, phases):
    low, high = v-1/(4*v), v+9/(4*v)
    assert low >= 3*v/4 and low**2-d**2 > F(1, 2)
    assert 2*(high-low)*(1+F(1, 2)*(-F(1, 4)+F(9, 4))) == 10/v
    s, x = [d/(v*v*k) for k in widths]
    ds, dx = [3*v*a/(4*d) for a in (s, x)]
    count = 0
    for r, w in product(grid(-v-2/v, -v, ds, phases[0]),
                        grid(v, v+2/v, dx, phases[1])):
        assert -high <= r <= -low and low <= w <= high
        y, gap = (r+w)/2, (w-r)/2
        split, shift = d/gap, -d*y/gap
        assert 0 < split < 1
        assert split*r+shift == -d and split*w+shift == d
        assert split*ds <= s and split*dx <= x
        z = v*(gap-v)
        assert shift**2 <= 1-split**2
        assert (d*y)**2 <= 1+2*z <= gap**2-d**2 <= (1+z)**2
        count += 1
    return count


def heat(d, y, t):
    m = d+y
    sigma = 1/(1/d+m)

    def relative(offset, time):
        # Divide K, K_d, K_dd by K.
        first = -(d+offset)/time
        second = first**2-F(1)/time
        return 1/d-first-sigma/4*(1/d**2-3*first/d+second)

    l = 1/d+d/t
    assert relative(0, t) == l*(1-sigma*l/4)
    if relative(0, t) > 0:
        assert sigma/8 <= 1/(2*l) == d*t/(2*(d*d+t))
    assert relative(y, F(1)) == 1/sigma-sigma/4*(1/sigma**2+m/d-1)
    assert relative(y, F(1))*sigma >= F(11, 16)
    if m*d >= F(1, 4):
        assert 2/m <= 10*sigma
    else:
        assert 4*d*2 <= 10*sigma


if __name__ == "__main__":
    pairs = tests = 0
    for u in (F(1001, 1000), F(5, 4), F(2), F(3), F(5), F(101), F(10001)):
        v, d = (u+1/u)/2, (u-1/u)/2
        assert v*v == 1+d*d
        for widths, a, b in product(((2, 2), (2, 4096), (991, 3), (17, 5)),
                                    (F(0), F(1, 3), F(7, 8)),
                                    (F(0), F(1, 2), F(9, 11))):
            pairs += placement(v, d, widths, (a, b))
        for offset, t in product((F(0), d, 1/d, F(1, 100), F(10**5)),
                                 (F(1), F(9, 10), F(1, 5), F(1, 10**7))):
            heat(d, offset, t)
            tests += 1
    print(json.dumps({"margins": margins(), "grid_pairs": pairs,
                      "heat_parameters": tests}, indent=2, sort_keys=True))
