#!/usr/bin/env python3
"""AP27DQ exact center/area/density controls; not a computation of W ranks."""
from fractions import Fraction as F
from itertools import product


def band(c, w):
    return c-w/2, c+w/2


def inside(A, B):
    return B[0] < A[0] <= A[1] < B[1]


def width(A):
    return A[1]-A[0]


r = F(1, 10**6)          # Rational geometric fixture in standardized units.
a0, t0 = F(43, 100), F(97, 100)
s = r/64
horn_width = r/8
J0, I0, D0 = F(-1), F(5), F(7, 5)
old_cell_width = r/256
total_area = 0
center_cases = 0
for side, phase, dj, du, xpow, ypow in product(
        (-1, 1), (-s/8, F(0), s/8),
        (-r/8, F(0), r/8), (F(-2), F(0), F(2)),
        range(4, 8), range(2, 6)):
    i = t0 + side*11*r/16
    j, d0 = a0+dj, du
    x, y = horn_width/(2**xpow), F(1, 2**ypow)
    theta, eta = x/4, y/4
    lam = (i-j)/(I0-J0)
    mu_sq = 1-lam*lam
    assert 0 < lam < 1 and mu_sq > 0
    assert x <= horn_width/8
    chosen = band(i, horn_width)
    true = ((t0-7*r/8+phase, t0-r/2-phase) if side < 0
            else (t0+r/2+phase, t0+7*r/8-phase))
    assert inside(chosen, true)

    # Work in rescaled spectator variables mu*s and mu*d: the
    # actual two-dimensional Jacobian is then lam^2/mu^2.
    shift_boxes = []
    for ii, jj in product(range(-2, 3), repeat=2):
        vc, zc = J0 + jj*theta, D0 + ii*eta
        old_j, old_d = band(vc, theta), band(zc, eta)
        vbox, zbox = band(vc, theta/2), band(zc, eta/2)
        assert width(vbox)*width(zbox) == x*y/64
        shift = ((d0-lam*zbox[1], d0-lam*zbox[0]),
                 (j-lam*vbox[1], j-lam*vbox[0]))
        assert width(shift[0])*width(shift[1])/mu_sq == lam*lam*x*y/(64*mu_sq)
        shift_boxes.append(shift)
        for v, z in product(vbox, zbox):
            mu_s, mu_d = j-lam*v, d0-lam*z
            old_source_actual = ((chosen[0]-mu_s)/lam, (chosen[1]-mu_s)/lam)
            old_rec_actual = ((j-x/2-mu_s)/lam, (j+x/2-mu_s)/lam)
            old_tot_actual = ((d0-y/2-mu_d)/lam, (d0+y/2-mu_d)/lam)
            assert inside(band(I0, old_cell_width), old_source_actual)
            assert inside(old_j, old_rec_actual)
            assert inside(old_d, old_tot_actual)
            total_area += 1
    for m, A in enumerate(shift_boxes):
        for B in shift_boxes[:m]:
            assert any(a[1] < b[0] or b[1] < a[0] for a, b in zip(A, B))
    center_cases += 1
print(f"physical four-selector and exact two-dimensional center controls: {center_cases}")
print(f"same-source, same-total, and receiver containment corner tests: {total_area}")

# In each exact weighted fixture a dense cell loses only actual
# complement mass. These are arithmetic checks of the local theorem,
# not assertions about receiver images for any control matrix.
density_cases = 0
for size, frac, paid_spectator in product(
        (F(1, 16), F(1, 48), F(2, 719)),
        (F(1, 9), F(1, 97), F(1, 10001)), (F(1), F(3, 5), F(17, 211))):
    mass = size*paid_spectator
    old_lower = frac*mass
    for k in range(7):
        lost = F(k, 16)*old_lower
        assert lost < frac*mass/2
        assert old_lower-lost > frac*mass/2
        density_cases += 1
print(f"exact same-frame complement/density-loss controls: {density_cases}")
print("No W common-image computation or arbitrary separator claim.")
