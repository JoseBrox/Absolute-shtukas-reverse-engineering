"""Exact controls for AP27ER companion, not a measured native Gram."""
from fractions import Fraction as Q
from itertools import product

# Unit sigma. Original inverse normal derivative exceeds 2 on [2/3,5/6].
Delta = Q(1, 48000)
r = Delta / 4000
theta_bound = r / 16384
gap_lb = (Q(5, 6) - Q(2, 3)) * 2 - Delta / 2
assert r - theta_bound > 0
assert gap_lb - Q(5, 2) * r - theta_bound > Q(33, 100)

# Genuine physical involution, not a statement about counting on the letters.
for x, y in product(range(2), repeat=2):
    X, Y = x, x ^ y
    assert (X, X ^ Y) == (x, y)
    assert (X, Y, X ^ Y) == (x, x ^ y, y)

# Algebra controls for the graph identity only; these slopes are formal
# specializations, not fitted physical cuts or examples of a native form.
graphs = 0
for u, v, a, c, w in product((-1, 1), (-1, 1), range(-2, 3),
                             range(-2, 3), range(-2, 3)):
    if (u + v) * c:
        continue
    recoded_r = (u * a * w + c * w, v * w)
    p, q = recoded_r
    aq = (u * a + c) * v
    assert p == aq * q
    assert p - a * q == (aq - a) * q
    assert u * p + c * q == a * w and v * q == w
    # U^* C is the cross block of g^*g-I, verified here directly.
    columns = ((u, 0), (c, v))
    gstar_g_cross = sum(x*y for x, y in zip(*columns))
    assert gstar_g_cross == u * c
    graphs += 1
assert graphs == 300

# Exact diagonal controls for the trace bound on squared shape values.
# General proof uses a positive trace, not simultaneous diagonalization.
shapes = 0
for s2, t2 in product((Q(1, 16), Q(1, 4), Q(3, 4), Q(1)), repeat=2):
    for f2, h2 in product((Q(1, 9), Q(1), Q(4)), repeat=2):
        total = f2 + h2
        retained = s2 * f2 + t2 * h2
        gamma2 = s2 * t2
        residual = 2 - s2 - t2
        assert retained >= gamma2 * total
        assert 0 <= total - retained <= max(f2, h2) * residual
        shapes += 1
assert shapes == 144
print("ER companion: exact whole-EM cut guards and four physical letters")
print("300 exact graph checks; 144 exact shape-trace controls")
print("Actual recoding and neutral marks unchanged; no native metric measured")
