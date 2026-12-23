from fractions import Fraction as F
from itertools import product

# Exact normalized physical margins (positive-margin BN, not the BK balance).
b = F(1, 48000)
delta = b
epsilon = delta / 1000
mu = F(9, 10**13) / 256000 * (b / 500)**2
s = mu / 100
tau_lo, tau_hi = 3*s/4, 5*s/4
assert 0 < tau_lo < tau_hi < 2*s < 12*delta/25
assert F(16, 5)*s == F(16, 500)*mu < mu/2
assert F(7, 10) - F(95, 100) + b/50 < tau_lo
assert F(95, 100) - b/2 - (F(44, 100) + epsilon) > tau_hi
for n in (20, 21, 100, 1000):
    c = 1-F(1, n)
    g_lo, g_hi = F(1, 2)-2*b, F(1, 2)+2*b
    assert g_hi/3-c < -F(3, 5)
    assert (epsilon+delta/2)/3 < b/5
    assert F(1, 8) < (F(1, 3)-2*b)/(3*c-g_lo)
    assert (F(1, 3)+2*b)/(3*c-g_hi) < F(1, 6)
    assert F(1, 4) < (F(2, 3)-2*b)/(3*c-g_lo)
    assert (F(2, 3)+2*b)/(3*c-g_hi) < F(1, 3)

# The literal active marked columns; finite linear-algebra fixture only.
cols = ((1, 2, 0), (1, 0, 0), (1, 1, 1),
        (0, 1, 0), (1, 0, 3), (0, 0, 1))
assert tuple(c[1] for c in cols) == (2, 0, 1, 1, 0, 0)
assert tuple(cols[i][2] for i in range(6)) == (0, 0, 1, 0, 3, 1)
def synth(src):
    return tuple(sum(c[j]*x for c, x in zip(cols, src)) for j in range(3))

def earlier(d):
    return (-3*d, -d, 6*d, 0, -2*d, 0)

def bottom(z, p):
    return (-3*p, z-p, 6*p, 0, -2*p, 3*z)

def top(z):
    return (0, 0, 0, 0, z, 0)

def hybrid(z, p, d, retain_terminal=False):
    return (-3*p, z-p-d, 6*p, 0, -2*p+d, 3*z if retain_terminal else 0)

def sub(x, y):
    return tuple(a-b for a, b in zip(x, y))

checks = 0
for z, p, d in product(range(-6, 7), repeat=3):
    assert synth(bottom(z, p)) == synth(top(z)) == (z, 0, 3*z)
    assert sub(bottom(z, p+d), bottom(z, p)) == earlier(d)
    assert synth(hybrid(z, p, d)) == (z, 0, 3*d)
    assert synth(hybrid(z, p, d, True)) == (z, 0, 3*z+3*d)
    checks += 1

# Free 3-coordinate graph fixture, not a purported Gaussian carrier:
# first coordinate is earlier old P, second is E, third is the coefficient
# of the terminal graph vector (m,k,1) modulo the earlier first two axes.
vectors = 0
for m, k, zeta, w in product(range(-3, 4), repeat=4):
    rows = (m*zeta, k*zeta, zeta)
    p0 = (m*zeta, 0, 0)
    ksrc = [sub(bottom(z, p), top(z)) for z, p in zip(rows, p0)]
    hsrc = [earlier(u) for u in (0, w, 0)]
    total = [tuple(x+y for x, y in zip(lo, hi)) for lo, hi in zip(ksrc, hsrc)]
    assert all(synth(x) == (0, 0, 0) for x in total)
    a_e = total[1][1]
    a_t = total[2][4]
    assert (a_e, a_t) == (k*zeta-w, -zeta)
    assert (-a_t, -a_e-k*a_t) == (zeta, w)
    vectors += 1

depths = residues = 0
for p, max_h in ((2, 6), (3, 5), (5, 3), (7, 3), (11, 2)):
    for h in range(1, max_h+1):
        m = p**h
        fresh_t = set()
        for zeta in range(m):
            for k in range(-3, 4):
                z, e, zz = 2*zeta, k*zeta, zeta
                axes = ((z, z, 0), (e, 0, e), (zz, 0, 0))
                # All four: on that target the actual common tuple corrects
                # by 3(d-z), with terminal component d_3=0.
                out = tuple(synth(hybrid(a, b_, d))[2] % m for a,b_,d in axes)
                dst = tuple(3*a % m for a,_,_ in axes)
                simultaneous = 3*zeta % m == 0
                assert (out == dst) == simultaneous
                if simultaneous:
                    fresh_t.add(zeta)
                # Lower row: the same tuple with the true 3- term added
                # differs by 3d and realizes exactly the earlier condition.
                out_lo = tuple(synth(hybrid(a,b_,d,True))[2] % m for a,b_,d in axes)
                assert (out_lo == dst) == (3*k*zeta % m == 0)
                residues += 1
        assert len(fresh_t) == (3 if p == 3 else 1)
        depths += 1

print("exact positive original balance/collar/separation margins passed")
print(f"{checks} literal hybrid identities and {vectors} two-channel reader checks")
print(f"{depths} prime-depth profiles and {residues} ordinary/fresh scalar residue checks passed")
