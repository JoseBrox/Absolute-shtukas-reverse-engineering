#!/usr/bin/env python3
"""Exact higher-orbit norm, cross-deck, and marked descent controls."""

from math import gcd

from check_physical_sign_swap_and_coefficient_norm import Chart, physical_checks

K_ORDER = 4**9 - 1
LABEL_EXP = K_ORDER // 27
CUBIC_NORM_EXP = K_ORDER // 63


class Higher(Chart):
    """The actual CP364 coefficient orbit xi^9=zeta^a over the CP368 monic sign."""

    def __init__(self, m, sign, a):
        super().__init__(m, sign)
        self.a = a
        self.exponents = self.exponents[:5] + (9,) + self.exponents[6:]
        self.rules = self.rules[:5] + (self.power(self.zeta, a),) + self.rules[6:]


def sub(r, x, y):
    return r.add(x, r.scale(-1, y))


def prod(r, xs):
    y = r.one
    for x in xs:
        y = r.mul(y, x)
    return y


def tau(r, x, n=1):
    return r.evaluate(x, r.changes(xi=r.power(r.xi, pow(4, n, 27))))


def norm(r, x, degree, step):
    return prod(r, (tau(r, x, step*i) for i in range(degree)))


def inv(r, u):
    exponent = K_ORDER
    for _ in range(12):
        if r.power(u, exponent) == r.one:
            return r.power(u, exponent-1)
        exponent *= 2
    raise AssertionError("not a unit")


def div(r, a, b):
    return r.mul(a, inv(r, b))


def closed(r0, u):
    return r0.evaluate(u, r0.changes(i=r0.one, t=r0.one, Y={}, Z={}, N={}))


def label(r0, u):
    return r0.power(closed(r0, u), LABEL_EXP)


def cross(r, v):
    return v[1], v[2], tau(r, v[0], 3)


def cycle_cocycle(r, v):
    return tuple(div(r, w, u) for w, u in zip(cross(r, v), v))


def total_norm(r, v):
    return prod(r, (norm(r, x, 3, 3) for x in v))


def descended(r, u):
    return tuple(tau(r, u, i) for i in range(3))


def descent_test(r, r0, v):
    n = total_norm(r, v)
    c = cycle_cocycle(r, v)
    ell = label(r0, v[0])
    guards = (tau(r, n) == n,
              cross(r, c) == tuple(tau(r, x) for x in c),
              label(r0, c[0]) == r0.power(ell, 3))
    assert all(guards) == (cross(r, v) == tuple(tau(r, x) for x in v))
    return guards


def check_exponents(r):
    # Every root has order 27, whose fourth-power orbit has length 9:
    # this proves the degree-nine residue polynomial irreducible.
    assert K_ORDER == 27 * 7 * 19 * 73
    assert LABEL_EXP == 9709 and CUBIC_NORM_EXP == 4161
    assert CUBIC_NORM_EXP - 66 * 63 == 3 and CUBIC_NORM_EXP == 3 * 1387
    assert len({pow(4,i,27) for i in range(9)}) == 9
    assert pow(4,9,27) == 1
    assert r.power(r.xi,27) == r.one and r.power(r.xi,9) != r.one
    # Certify a primitive field element (testing four prime divisors suffices).
    cand = [r.add(r.one,r.power(r.xi,j)) for j in range(1,9)]
    cand += [r.add(r.zeta,r.power(r.xi,j)) for j in range(1,9)]
    cand += [r.add(r.one,r.add(r.power(r.xi,j),r.power(r.xi,k)))
             for j in range(1,9) for k in range(j+1,9)]
    cand += [r.add(r.zeta,r.add(r.power(r.xi,j),r.power(r.xi,k)))
             for j in range(1,9) for k in range(j+1,9)]
    g = next(x for x in cand if r.power(x,K_ORDER)==r.one
             and all(r.power(x,K_ORDER//p)!=r.one for p in (3,7,19,73)))
    l = label(r,g)
    assert r.power(l,27) == r.one and r.power(l,9) != r.one
    assert all((K_ORDER//gcd(K_ORDER,j)) % 27 == 0
               for j in range(LABEL_EXP) if j % 3)
    return g


def check_base_switch(r, r0, u):
    # CRT over the named O6 coefficients: matching root for each distinct lambda_i.
    mu = r.power(r.xi,3)
    lambdas = [tau(r,mu,i) for i in range(3)]
    for i,lam in enumerate(lambdas):
        root = tau(r,r.xi,i)
        assert r.power(root,3) == lam
        assert r.power(lam,3) == r.power(r.zeta,r.a)
        for j,c in enumerate(lambdas):
            if i != j:
                d = sub(r,lam,c)
                assert closed(r0,d) and r.mul(d,inv(r,d)) == r.one
    v = descended(r,u)
    assert cross(r,v) == descended(r,tau(r,u))
    n = total_norm(r,v)
    assert n == norm(r,u,9,1)
    c = cycle_cocycle(r,v)
    assert c == descended(r,div(r,tau(r,u),u))
    assert tuple(label(r0,x) for x in v) == tuple(
        r0.power(label(r0,u),4**i) for i in range(3)
    )
    assert descent_test(r,r0,v) == (True,True,True)
    # Exact transition equations before and after the cubic coefficient switch.
    b = norm(r,u,3,3)
    k = div(r,tau(r,u),u)
    c0 = div(r,tau(r,u,3),u)
    assert all(e[5] % 3 == 0 for e in b)
    assert norm(r,b,3,1) == norm(r,u,9,1)
    assert c0 == prod(r,(tau(r,k,i) for i in range(3)))
    assert norm(r,k,3,3) == div(r,tau(r,b),b)
    assert div(r,tau(r,k,3),k) == div(r,tau(r,c0),c0)
    assert closed(r0,b) == r0.power(closed(r0,k),1387)
    assert closed(r0,k) == div(r0,closed(r0,b),r0.power(closed(r0,c0),66))


def check_fixtures(r,r0):
    mu = r.power(r.xi,3)
    Y2 = r.power(r.Y,2)
    a = r.add(r.one,r.mul(mu,Y2))
    t = r.add(r.one,r.mul(r.xi,r.N))
    c = r.add(r.one,r.mul(r.xi,Y2))
    for u,expected in (
        ((a,a,a),(False,True,True)),
        ((mu,mu,mu),(True,True,False)),
        ((t,r.one,r.one),(True,False,True)),
        ((c,r.one,r.one),(True,False,True)),
    ):
        assert descent_test(r,r0,u)==expected
    one = (r.one,)*3
    # Cross-deck plus total norm has precisely the predicted closed obstruction
    # on the nine displayed phases; an anchored label sees all nine.
    labels = set()
    for j in range(9):
        x = r.power(mu,j)
        v = (x,)*3
        assert cycle_cocycle(r,v) == one and total_norm(r,v)==r.one
        labels.add(tuple(sorted(label(r0,v[0]).items())))
    assert len(labels)==9
    # Per-child norm/deck and even the product of all labels cannot see this.
    z = r.power(r.zeta,r.a)
    v=(z,r.power(z,2),r.one)
    assert v != one and all(norm(r,t,3,3)==r.one and tau(r,t,3)==t for t in v)
    assert prod(r0,(label(r0,t) for t in v))==r0.one
    assert cycle_cocycle(r,v) != one
    # Width remains on Q; pure G deletion and actual relative J scale differ.
    v=(t,c,r.one)
    J4=r.changes(N=r.scale(4,r.N))
    J64=r.changes(N=r.scale(64,r.N))
    G1=r.changes(N={})
    f=lambda w,I: tuple(r.evaluate(x,I) for x in w)
    A4=lambda w: f(cross(r,w),J4)
    assert A4(A4(A4(v))) == f(tuple(tau(r,x,3) for x in v),J64)
    assert cross(r,v) != A4(v)
    assert f((t,),G1)==(r.one,) and f((c,),G1)==(c,)
    assert f(cross(r,v),G1)==cross(r,f(v,G1))


def check_physical(a):
    p,m,r=Higher(4,1,a),Higher(4,-1,a),Higher(2,1,a)
    mu = r.power(r.xi,3)
    assert mu != tau(r,mu)
    for src,dst in ((p,m),(m,p)):
        j=dst.changes(t=dst.mul(dst.i,dst.t))
        dst.map_check(src,j)
        for h in (src.N,src.power(src.Y,2)):
            u=src.add(src.one,prod(src,(src.t,src.xi,h)))
            x,y=r.evaluate(u),r.evaluate(dst.evaluate(u,j))
            assert x!=y and norm(r,x,9,1)==norm(r,y,9,1)==r.one
            assert label(r,x)==label(r,y)==r.one
            assert cycle_cocycle(r,descended(r,x)) != cycle_cocycle(r,descended(r,y))
            assert dst.evaluate(tau(src,u),j)==tau(dst,dst.evaluate(u,j))
    return p,m,r


def check_actual_typed_steps():
    for a in (1,2):
        src=Higher(4,1,a)
        b=3-a
        target=Higher(4,1,b)
        images=src.changes(xi=src.power(src.xi,2), N=src.scale(2,src.N))
        src.map_check(target,images)
        for i in range(3):
            mu1=src.power(src.xi,3) if a==1 else src.power(src.xi,15)
            assert src.power(mu1,3)==src.zeta
            j=i if a==1 else (i+1)%3
            lhs=src.power(mu1,2*a*4**i)
            rhs=src.power(mu1,b*4**j)
            assert lhs==rhs
        assert pow(2,6,27)==pow(4,3,27)
        assert (2**6)%4==0


if __name__ == "__main__":
    physical_checks()
    check_actual_typed_steps()
    for a in (1,2):
        p,m,r0=check_physical(a)
        g=check_exponents(r0)
        for r in (p,m,r0):
            r.map_check(r,r.changes(xi=r.power(r.xi,4)))
            assert tau(r,r.xi,3)!=r.xi and tau(r,r.xi,9)==r.xi
            assert tau(r,r.N)==r.N
            check_fixtures(r,r0)
            for x in (r.evaluate(g),r.xi,prod(r,(
                r.xi,r.add(r.one,prod(r,(r.t,r.power(r.Y,2),r.xi))),
                r.add(r.one,prod(r,(r.t,r.xi,r.N))),
            ))):
                check_base_switch(r,r0,x)
    print("Both degree-nine polynomials, certified F_(2^18), exact cubic CRT/transport,")
    print("three independent descent guards, relative-vs-pure jets, original sign controls passed.")

