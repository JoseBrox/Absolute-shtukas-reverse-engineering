from fractions import Fraction as F
from itertools import product

# Exact normalized BK margins at every original reading, not Gaussian evaluation.
eps = F(1, 1000)
relay = F(1, 100)
terminal_radius = F(1, 50)
tau_upper = -F(9, 200)
tau_lower = -F(11, 200) - F(1, 3) - F(1, 3000)
assert -F(389, 1000) < tau_lower < tau_upper == -F(45, 1000)
assert -2 * eps > tau_upper
assert -(relay + terminal_radius) > tau_upper
assert -F(1, 2) + terminal_radius < tau_lower
assert F(70, 100) - F(95, 100) + terminal_radius / 48000 < tau_lower / 48000

# The literal active marked columns; finite free-coordinate algebra only.
b1, e1, b2, e2, b3, e3 = cols = (
    (1, 2, 0), (1, 0, 0), (1, 1, 1),
    (0, 1, 0), (1, 0, 3), (0, 0, 1),
)
def synth(src):
    return tuple(sum(c[j] * x for c, x in zip(cols, src)) for j in range(3))

def earlier(w):
    return (-3*w, -w, 6*w, 0, -2*w, 0)

def anchored(z, p):
    return (-3*p, z-p, 6*p, 0, -2*p, 3*z)

def direct(z):
    return (0, 0, 0, 0, z, 0)

def sub(x, y):
    return tuple(a-b for a, b in zip(x, y))

checks = 0
for z, p, q in product(range(-4, 5), repeat=3):
    assert synth(earlier(p)) == (0, 0, 0)
    assert synth(anchored(z, p)) == synth(direct(z)) == (z, 0, 3*z)
    assert sub(anchored(z, q), anchored(z, p)) == earlier(q-p)
    assert synth(anchored(z, p)[:-1] + (0,)) == (z, 0, 0)
    checks += 1

# Test the fixed primitive terminal coefficient reader in a two-axis fixture.
# Coordinate 1 here stands only for an earlier grade killed by the reader.
fixture = 0
for x, y, w in product(range(-5, 6), repeat=3):
    correction = sub(anchored(x, x), direct(x))
    terminal = sub(anchored(y, 0), direct(y))
    assert synth(correction) == synth(terminal) == (0, 0, 0)
    assert (terminal[1], terminal[4], terminal[5]) == (y, -y, 3*y)
    assert sum(c*c for c in correction) + sum(c*c for c in terminal) == 63*x*x + 11*y*y
    mixed = earlier(w)
    assert synth(mixed) == (0, 0, 0)
    assert sum(c*c for c in mixed) == 50*w*w
    fixture += 1

# Enumerate the finite projected fiber relation. These are formal counts on
# the indicated scalar reader, not fresh solutions of a whole ambient source.
depths = residues = 0
for p, max_h in ((2, 7), (3, 5), (5, 4), (7, 3), (11, 2)):
    for h in range(1, max_h + 1):
        m = p**h
        terminal_paid = set()
        projected_common = {(x, 0, 0) for x in range(m)}
        for z in range(m):
            low = (z, 0, 3*z % m)
            high = (0, z, 0)
            for first, plus, minus in (low, high):
                assert (first + plus - z) % m == 0
                assert (3*plus + minus - 3*z) % m == 0
            d = tuple((v-u) % m for u, v in zip(low, high))
            assert d == ((-z) % m, z, (-3*z) % m)
            terminal_paid.add(d[2])
            fresh = ((3*z) % m == 0)
            target_mod = (z, 0, 3*z % m)
            deleted_literal = tuple(x % m for x in synth(anchored(z, 0)[:-1] + (0,)))
            assert fresh == (target_mod in projected_common)
            assert fresh == (deleted_literal == target_mod)
            if fresh:
                assert z == 0 or p == 3
            residues += 1
        assert len(terminal_paid) == p**(h-(p == 3))
        depths += 1
print("exact BK terminal-only score margins passed")
print(f"{checks} literal integer lift/kernel identities; {fixture} fixed reader and metric checks")
print(f"{depths} prime-depth profiles and {residues} ordinary/fresh scalar residues passed")
