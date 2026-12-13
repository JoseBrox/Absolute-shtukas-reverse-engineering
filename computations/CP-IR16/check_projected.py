"""IR16. Marked Steinberg phase, all five defects and their lower projections."""
from pathlib import Path
import sys

BASE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(BASE / 'CP-IR02'), str(BASE / 'CP-IR01')]
import check_quadratic as e
import check_a45 as a45


def w_value(first, second, zeta):
    first8 = e.doubled(first)
    second8 = e.doubled(second)
    x = e.f0(first8)
    y = e.f1(second8)
    i = zeta**2
    h = i*e.f1(first8)
    hp = y*y/h
    xi = e.lambda_inverse_root(first, zeta)**-1
    assert x == xi*xi
    f = ((first[0]-e.LAMBDA)**2-e.LAMBDA*(e.LAMBDA-1))/(2*first[1])
    assert f*f == first8[0]-e.LAMBDA == x*(1-h)*(-x-i)*h
    w = y*zeta*(1+x-h)*(1+i*x)*f/((zeta+zeta**-1)*xi*(1-h)*h*hp)
    assert w*w == hp*(1+x)*(1+i*x)
    return w, x, y


def marked_steinberg(phases):
    points = e.point_basis()
    w, x, y = w_value(e.A16, e.B16, e.ZETA)
    logs = {e.IOTA**k: k for k in range(4)}
    table = {}
    for g, (ell, m, j) in phases.items():
        a, b, c, d = g
        chi = e.determinant(g) % 8
        u = -ell % 4
        gw, _, _ = w_value(points[a, c], points[b, d], e.ZETA**chi)
        product = w**chi*y**(-chi*u)
        for k in range(4):
            n = chi*(k-u)
            product *= (1-e.IOTA**k*x)**(-(n//4))
        s = (chi*logs[gw/product] + u*m) % 4
        assert s % 2 == (j + b//2) % 2
        table[g] = s
    return table


def parameters(g, phases):
    a, b, c, d = g
    chi = e.determinant(g)
    ell, m, j = phases[g]
    A, B, C = c//2 % 2, b//2 % 2, (chi-1)//2 % 2
    a0 = (a*a-1)//8 % 2
    L = ((d-b)*(a-c)**3-1)//2 % 8
    T = (C+A+B) % 2
    assert j == ((d-1)//4 + e.chi_two(g)) % 2
    assert a0 == (j+A*B) % 2
    assert (a*b//2-chi*m-4*a0) % 8 == 0
    assert L == (chi*(-3*((chi-1)//2)-ell-m)+4*(a0+(ell-A)//2+C)) % 8
    return chi, A, B, C, a0, L, T


def check_defects(g, phases):
    chi, A, B, C, a0, L, T = parameters(g, phases)
    action = a45.dual(g, 64)
    rows = a45.matmul(a45.PROJECTIONS, action, 64)
    defect = [[(x-y) % 64 for x, y in zip(r, p)] for r, p in zip(rows, a45.PROJECTIONS)]
    assert all(x % 8 == 0 for r in defect for x in r)
    # The defect on y8 is linear in j_h, t_h and m_h, with B_h = m_h mod 2.
    for jh, th, mh in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
        bh = mh % 2
        y8 = (0, 4*jh, 4*jh, mh+4*th, 4*bh)
        expected = (
            32*A*bh,
            -4*g[1]*g[0]**3*(mh+4*th)+32*B*jh,
            8*L*mh+32*T*(jh+th),
            4*(4*(chi-1)*jh+8*A*jh-4*chi*A*mh),
            4*((chi-1)*(mh+4*th)+8*(a0*bh+B*jh+A*bh)),
        )
        assert all((e.dot(r, y8)-x) % 64 == 0 for r, x in zip(defect, expected))


def check_edges(phases, table):
    generators = [tuple(x % 16 for x in g) for g in e.GENERATORS]
    assert tuple(table[g] for g in generators) == (0, 0, 1, 0, 3)
    print("S mod four on generators:", tuple(table[g] for g in generators))
    for g, (ell, _, j) in phases.items():
        check_defects(g, phases)
        for h in generators:
            gh = e.matrix_product(g, h, 16)
            assert (table[gh]-table[g]-table[h]+e.determinant(g)*ell*phases[h][1]) % 4 == 0
            assert (phases[gh][2]-j-phases[h][2]-(g[2]//2)*(h[1]//2)) % 2 == 0
    print(f"Checked {len(phases)} defect matrices and {len(phases)*len(generators)} generator edges")


def check_lower(phases, table):
    reference = a45.reference_cochains()
    for g, p in reference.items():
        h = tuple(x % 16 for x in g)
        _, m, j = phases[h]
        B = m % 2
        F = (3*m*m-m)//2
        total = 8*(F+3*table[h]+2*j-2*B)
        two = a45.chi_two(g)
        # chi_15 = chi_30 + chi_2. Test both independent formal chi_30 values.
        for t in (0, 1):
            values = (0, -4*m*m, total, -16*j, 4*m+16*t)
            classes = (0, B, two, two, t ^ two)
            assert all((x-y-16*z) % 32 == 0 for x, y, z in zip(values, p, classes))
            middle = (total-values[0]-values[1]-values[3]-values[4]) % 32
            assert middle % 2 == 0 and 11*(middle//2) % 8 == 4*j
    print(f"All five prescribed lower rows agree on {len(reference)} matrices and both chi_30 values")


if __name__ == '__main__':
    phases = e.quadratic_phases()
    table = marked_steinberg(phases)
    check_edges(phases, table)
    check_lower(phases, table)
