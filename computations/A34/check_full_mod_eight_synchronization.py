"""Synchronize complete mod-eight classes at five and seventeen using four global corrections."""
from fractions import Fraction
from itertools import product

from check_integral_tame_characters import (
    PLACES, b_inverse, integral_relation, local_char, punit, sym4,
)

TRIPLES = [(1, 86, 1290), (1, 119, 1290), (2, 2, 30), (34, 1, 25585)]
RAMIFIED = (2, 3, 5, 7, 17, 43)


def hilbert(a, b, p):
    if p == 'real':
        return int(a < 0 and b < 0)
    def split(n):
        exponent = 0
        while n % p == 0:
            exponent += 1
            n //= p
        return exponent, n
    s, u = split(a)
    t, v = split(b)
    if p == 2:
        return (((u-1)//2)*((v-1)//2) + s*((v*v-1)//8) + t*((u*u-1)//8)) % 2
    return (s*t*((p-1)//2) + s*int(pow(v % p,(p-1)//2,p) != 1)
            + t*int(pow(u % p,(p-1)//2,p) != 1)) % 2


def check_global(a, b, w):
    # CB73 second Bockstein of e1*k4(a)+e3*k4(b), plus first Bockstein of e2*w.
    for p in (*RAMIFIED, 'real'):
        x, y = hilbert(25585, a, p), hilbert(1290, b, p)
        assert not (y ^ hilbert(1290, w, p))
        assert not (x ^ y ^ hilbert(-1, w, p))
        assert not (x ^ hilbert(25585, w, p))


def quotient(p):
    # Exact Smith diagonal over Z_(2), carrying along only the left coordinate change.
    n = 5
    R = [[Fraction(x) for x in row] for row in integral_relation(p)]
    U = [[Fraction(i == j) for j in range(n)] for i in range(n)]
    def val(x):
        return ((x.numerator & -x.numerator).bit_length()
                - (x.denominator & -x.denominator).bit_length())
    orders = []
    for i in range(n):
        e, r, c = min((val(R[r][c]), r, c) for r in range(i,n)
                      for c in range(i,10) if R[r][c])
        R[i], R[r] = R[r], R[i]
        U[i], U[r] = U[r], U[i]
        for row in R:
            row[i], row[c] = row[c], row[i]
        scale = (2**e) / R[i][i]
        R[i] = [x*scale for x in R[i]]
        U[i] = [x*scale for x in U[i]]
        for k in range(i+1, n):
            f = R[k][i] / R[i][i]
            R[k] = [x-f*y for x,y in zip(R[k],R[i])]
            U[k] = [x-f*y for x,y in zip(U[k],U[i])]
        for j in range(i+1,10):
            f = R[i][j] / R[i][i]
            for row in R:
                row[j] -= f*row[i]
        orders.append(2**e)
    assert all(R[i][j] == (orders[i] if i == j else 0) for i in range(n) for j in range(10))
    assert all(x.denominator % 2 for row in U for x in row)
    return orders, U


def signature(p, values, reduction):
    w = [sum(a*b for a,b in zip(row,values)) for row in integral_relation(p)]
    assert all(x % 16 == 0 for x in w)
    orders, U = reduction
    answer = []
    for d, row in zip(orders,U):
        x = sum(a*(v//8) for a,v in zip(row,w))
        answer.append((x.numerator * pow(x.denominator,-1,d)) % d)
    return tuple(answer)


def possible(p, reduction):
    R = integral_relation(p)
    vectors = [(0,a,m,b,0) for a,m,b in product(range(0,8,2),(0,4),range(0,8,2))]
    result = set()
    for f, t in product(vectors,repeat=2):
        v = f+t
        if all(sum(a*b for a,b in zip(row,v)) % 16 == 0 for row in R):
            result.add(signature(p, v, reduction))
    return result


def fourth_kummer(d,p,t):
    v, u = punit(d,p)
    vt, ut = punit(t,p)
    assert vt == 1
    generator = next(g for g in range(2,p) if len({pow(g,k,p) for k in range(p-1)}) == p-1)
    ell = next(k for k in range(p-1) if pow(generator,k,p) == u*pow(ut,-v,p)%p)
    return ell % 4, v % 4


def check_at(p, reduction):
    cusp, B = PLACES[p]
    change = sym4(b_inverse(B),4)
    results = []
    for s,fu,iu in product((1,-1),repeat=3):
        t = s*cusp/16
        columns = []
        for a,b,w in TRIPLES:
            ka, kb, kw = fourth_kummer(a,p,t), fourth_kummer(b,p,t), local_char(w,p,t)
            vec = []
            for j,u in enumerate((fu,iu)):
                vec.extend((2*u*(ka[j]*change[1][k]+kb[j]*change[3][k])
                            +4*kw[j]*change[2][k]) % 8 for k in range(5))
            columns.append(signature(p,vec,reduction))
        results.append(columns)
    return results


def span(columns, orders):
    result = {tuple(0 for _ in orders)}
    for col in columns:
        bigger = result.copy()
        for v in result:
            w = v
            while True:
                w = tuple((a+b)%d for a,b,d in zip(w,col,orders))
                if w in bigger:
                    break
                bigger.add(w)
        result = bigger
    return result


def main():
    for t in TRIPLES:
        check_global(*t)
    reductions = {p:quotient(p) for p in (3,5,7,17,43)}
    assert all(reductions[p][0] == [2]*5 for p in (3,7,43))
    assert reductions[5][0] == [2,2,4,4,4]
    assert reductions[17][0] == [2,2,4,8,16]
    five, seventeen = [possible(p,reductions[p]) for p in (5,17)]
    assert (len(five),len(seventeen)) == (4,8)
    both = {a+b for a in five for b in seventeen}
    orders = reductions[5][0] + reductions[17][0]
    for g,h in product(check_at(5,reductions[5]),check_at(17,reductions[17])):
        assert span([x+y for x,y in zip(g,h)], orders) == both
    print('Four global correction classes checked at all seven places.')
    print('All 32 simultaneous tame defects removed in each of 64 parameter and Kummer frames.')


if __name__ == '__main__':
    main()
