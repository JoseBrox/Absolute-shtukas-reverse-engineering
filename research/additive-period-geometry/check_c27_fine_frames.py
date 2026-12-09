"""Reproduce the global E[16] matrices and two dihedral cochains at the odd places."""
from concurrent.futures import ProcessPoolExecutor
from check_c26_fine_four import ODD, TABLE
from c26_tame_field import Field
from check_c26_middle import add, equal, point_half, make_mult, actpt, sign

from check_c27_fine_eight import ELLIPTIC, POSITIVE, NEGATIVE


def multiples(P4, P2, lam):
    P8 = point_half(P4,lam)
    P16 = point_half(P8,lam)
    result = []
    for even in make_mult(P8,P4,P2,lam):
        result.extend((even,add(even,P16,lam)))
    return P16, result


def dihedral(t, z, value, norm_root):
    root = value.sqrt()
    evaluations = []
    for g in ('T','F'):
        matches = [j for j in range(8) if t.act(g).eq(z**j*t)]
        assert len(matches) == 1
        k = matches[0]
        evaluations.append((k,sign(root.act(g), norm_root/root if k%2 else root)))
    return tuple(evaluations)


def verify(p):
    field = Field(p,5)
    lam = field.integer(96)/215
    r, s = lam.sqrt(), (1-lam).sqrt()
    z = field.ball(field.i8)
    A, aa = multiples((r,z**2*r*(r-1)),(field.integer(0),field.integer(0)),lam)
    B, bb = multiples((s+1,s*(s+1)),(field.integer(1),field.integer(0)),lam)
    matrices = []
    for g, mod8 in zip(('T','F'),TABLE[p][:2]):
        cols = []
        for j,P in enumerate((A,B)):
            x, y = mod8[j], mod8[j+2]
            target = actpt(P,g)
            matches = [(a,b) for a in (x,x+8) for b in (y,y+8)
                       if equal(add(aa[a],bb[b],lam),target)]
            assert len(matches)==1
            cols.append(matches[0])
        matrices.append(tuple(v for row in zip(*cols) for v in row))
    assert tuple(matrices)==ELLIPTIC[p]
    t = field.integer(25585).sqrt().sqrt().sqrt()
    if sign(t**4,215*s):
        t = z*t
    assert (t**4).eq(215*s)
    plus = dihedral(t,z,(215+t**4)/4,24/r)
    t = field.integer(-15351).sqrt().sqrt().sqrt()
    minus = dihedral(t,z,5117+t**4,32*215*s)
    assert plus==POSITIVE[p] and minus==NEGATIVE[p]
    return p


if __name__=='__main__':
    with ProcessPoolExecutor(5) as pool:
        print('Verified actual E[16] matrices and both pairs of cochains at',*pool.map(verify,ODD))
