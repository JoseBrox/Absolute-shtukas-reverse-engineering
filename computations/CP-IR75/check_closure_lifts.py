"""Exact identities for the twelve dyadic cubic lifts. No external packages."""
from math import comb

# A term (c,i,a,b) represents c V^(j-i) (q-1)^b tau_i(pi^a).
LIFTS = {
    1: [[(1,1,0,1)], [(1,1,1,0)], [(1,1,2,0)]],
    2: [[(1,2,0,2)], [(1,2,1,1)], [(1,2,2,0)]],
    3: [[(1,3,0,3)], [(1,3,1,2)], [(1,3,2,0),(1,2,0,1)]],
    4: [[(1,4,0,6),(2,3,0,1)],
        [(1,4,1,3),(1,3,1,1)],
        [(1,4,2,0),(1,2,1,0),(1,3,0,2),(1,3,1,1)]],
}


def deg(i):
    return 1 if i == 0 else 2**(i-1)


def add_monomial(z, i, a, b, j, c, scalar):
    """Add c*pi^scalar V^(j-i) q^b tau_i(pi^a) in all ghost rings."""
    for s in range(i+1):
        pow2, pi = divmod(a*2**(i-s)+scalar, 3)
        sign, q = divmod(b, deg(s))
        coeff = (-1)**sign if s else 1
        z[s][pi][q] += coeff*c*2**(j-i+pow2)


def coordinates(j, lift, scalar):
    z = [[[0]*deg(i) for _ in range(3)] for i in range(j+1)]
    for c, i, a, b in lift:
        for t in range(b+1):
            add_monomial(z,i,a,t,j,c*comb(b,t)*(-1)**(b-t),scalar)
    coeffs = []
    for i in range(j,-1,-1):
        for a in range(3):
            for b in range(deg(i)):
                v, rem = divmod(z[i][a][b], 2**(j-i))
                assert rem == 0
                if v:
                    coeffs.append((v,i,a,b))
                    add_monomial(z,i,a,b,j,-v,0)
    assert all(c == 0 for layer in z for a in layer for c in a)
    return coeffs


def main():
    count = 0
    x = 0
    for j in sorted(LIFTS):
        for a, lift in enumerate(LIFTS[j]):
            c,i,t,b = lift[0]
            assert (c,i,t) == (1,j,a)
            assert all(i < j for _,i,_,_ in lift[1:])
            x += b
            for scalar in (1,2):
                coordinates(j,lift,scalar)
                count += 1
        assert x == (1,4,9,18)[j-1]
    print("Cubic ghost identities", count, "bound at depth four", x)


if __name__ == "__main__":
    main()
