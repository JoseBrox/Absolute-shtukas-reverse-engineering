"""Exact controls for the valuation-derived opposite triadic Beal rows.

This checks Smith arithmetic in finite mixed-characteristic quotient models,
not the leading-valuation proof in A_inf.
"""
from math import gcd, inf
from fractions import Fraction as Q
A, B, C = 271**3, -9 * 438**3, 919**3
assert (A, B, C) == (19902511, -756249048, 776151559)
assert A == B + C and gcd(A, C) == 1 and B % 3**5 == 0 and B % 3**6 != 0
assert [2 * int(1 <= z < 4) for z in (1, 3, 9)] == [2, 2, 0]
def mul9(x, y):
    return ((x[0]*y[0]-x[1]*y[1]) % 3, (x[0]*y[1]+x[1]*y[0]) % 3)
i, u = (0, 1), (0, 2)
assert mul9(i, i) == (2, 0) and mul9(mul9(u, u), u) == i
tv, x, diff, ds = Q(5, 4), Q(2, 9), Q(1, 4), Q(-1, 2)
assert tv/3 + Q(1, 2) == Q(11, 12) and x+Q(1, 2)+diff == Q(35, 36)
assert -diff-x == Q(-17, 36) and -ds+x/2 == Q(11, 18)
assert Q(11, 12)-x == Q(25, 36)
def vp(a):
    if not a:
        return inf
    n = 0
    while a % 3 == 0:
        a //= 3
        n += 1
    return n
def control(e, h):
    k, N = e//36, 3**h
    def mon(j, c=1):
        a = [0]*e
        a[j % e] = (c * 3**(j//e)) % N
        return a
    def add(a, b):
        return [(x+y) % N for x, y in zip(a, b)]
    def sub(a, b):
        return [(x-y) % N for x, y in zip(a, b)]
    def mul(a, b):
        c = [0]*e
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    if y:
                        c[(i+j) % e] = (c[(i+j) % e]+x*y*(3 if i+j >= e else 1)) % N
        return c
    def v(a):
        return min(i+e*vp(x) for i, x in enumerate(a))
    one, ar = mon(0), mon(26*k)
    c = add(add(one, mon(1)), mon(11*k, 2))
    cp = add(c, mon(9*k))
    inv = term = one
    z = sub(one,c)
    for _ in range(e*h):
        term = mul(term,z)
        inv = add(inv,term)
        if v(term) == inf:
            break
    assert mul(inv,c) == one and v(c) == v(cp) == 0 and v(sub(cp,c)) == 9*k
    det = sub(mul(ar,cp),mul(c,ar))
    other = sub(ar,mul(mul(inv,ar),cp))
    assert v(det) == v(other) == 35*k
    assert v(sub(mul(ar,c),mul(c,ar))) == inf  # false same-row model
    r,s = mon(8*k),mon(18*k)
    sp = add(s,mon(33*k))
    assert s == mul(r,mon(10*k)) and (v(r),v(sub(sp,s))) == (8*k,33*k)
for e in (36,72):
    for h in range(1,6):
        control(e,h)
print("Checked 10 finite mixed-characteristic Smith controls, primitive triple, slots and F9 residue.")
