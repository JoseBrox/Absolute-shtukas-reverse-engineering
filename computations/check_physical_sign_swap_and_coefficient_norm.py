#!/usr/bin/env python3
"""Exact monic mod-4 sign swaps and coefficient norms (Python 3)."""

from functools import lru_cache
from itertools import product


class Chart:
    """Parameters: i, zeta, t_X, Y, Z_arch, xi, N."""

    def __init__(self, modulus, sign):
        self.m = modulus
        self.sign = sign  # None denotes the linked chart before sign read.
        self.zero_exp = (0,) * 7
        self.one = self.const(1)
        self.variables = tuple(
            {tuple(int(j == k) for j in range(7)): 1} for k in range(7)
        )
        self.i, self.zeta, self.t, self.Y, self.Z, self.xi, self.N = self.variables
        self.exponents = (2, 2, 4 if sign is None else 2, 3, 3, 3, 2)
        b, c = 919**3, 271**3
        rb = next(r for r in range(1, 64, 4) if (r*r + 919) % 64 == 0)
        rc = next(r for r in range(1, 64, 4) if (r*r + 271) % 64 == 0)
        self.beta, self.chi = self.scale(919*rb, self.i), self.scale(271*rc, self.i)
        q = -919*rb*271*rc
        self.q = self.const(q)
        R = ({(0,0,2,0,0,0,0): c % modulus}
             if sign is None else self.const(sign*q))
        self.R = R
        t_power = ((b if sign is None else sign*q) * pow(c, -1, modulus)) % modulus
        self.rules = (
            self.const(-1),
            self.scale(-1, self.add(self.one, self.zeta)),
            self.const(t_power),
            self.add(self.const(b+c), self.scale(-2, R)),
            self.add({(0,0,0,1,1,0,0): 3 % modulus},
                     self.scale(2, self.add(self.beta,self.chi))),
            self.zeta,
            {},
        )

    def const(self, n):
        return {self.zero_exp: n % self.m} if n % self.m else {}

    def add(self, a, b):
        return {k:(a.get(k,0)+b.get(k,0)) % self.m for k in a.keys()|b.keys()
                if (a.get(k,0)+b.get(k,0)) % self.m}

    def scale(self, n, a):
        return {k:n*v % self.m for k,v in a.items() if n*v % self.m}

    @lru_cache(maxsize=None)
    def monomial(self, exp):
        for j in reversed(range(7)):
            if exp[j] >= self.exponents[j]:
                tail = list(exp)
                tail[j] -= self.exponents[j]
                out = {}
                for other, coefficient in self.rules[j].items():
                    t = self.monomial(tuple(a+b for a,b in zip(tail,other)))
                    out = self.add(out, self.scale(coefficient,t))
                return out
        return {exp: 1}

    def mul(self, a, b):
        out = {}
        for e, u in a.items():
            for f, v in b.items():
                t = self.monomial(tuple(i+j for i,j in zip(e,f)))
                out = self.add(out,self.scale(u*v,t))
        return out

    def power(self, a, n):
        out = self.one
        while n:
            if n&1:
                out = self.mul(out,a)
            a = self.mul(a,a)
            n //= 2
        return out

    def evaluate(self, poly, images=None):
        images = self.variables if images is None else images
        out = {}
        for exp, coefficient in poly.items():
            t = self.const(coefficient)
            for x,n in zip(images,exp):
                if n:
                    t = self.mul(t,self.power(x,n))
            out = self.add(out,t)
        return out

    def map_check(self, source, images):
        for j, power in enumerate(source.exponents):
            assert self.power(images[j],power)==self.evaluate(source.rules[j],images)

    def changes(self, **kw):
        ans=list(self.variables)
        index=dict(i=0,zeta=1,t=2,Y=3,Z=4,xi=5,N=6)
        for k,v in kw.items():
            ans[index[k]]=v
        return tuple(ans)

    def norm(self, u):
        ans=self.one
        for j in range(3):
            sig=self.mul(self.power(self.zeta,j),self.xi)
            ans=self.mul(ans,self.evaluate(u,self.changes(xi=sig)))
        assert all(exp[5]==0 for exp in ans)
        return ans


def physical_checks():
    pre, plus, minus, common = Chart(4,None), Chart(4,1), Chart(4,-1), Chart(2,1)
    assert 919**3-271**3==9*438**3
    for ring in (pre,plus,minus,common):
        assert ring.mul(ring.beta,ring.chi)==ring.q
        assert ring.power(ring.R,2)==ring.const(919**3*271**3)
        assert ring.const(271**3)==ring.const(3 % ring.m)

    # Same hand on the original linked chart; opposite hands using R/q.
    q=pre.q[pre.zero_exp]
    hand=pre.mul(pre.i,pre.t)
    handed=pre.mul(hand,pre.scale(pow(q,-1,4),pre.R))
    for image in (hand,handed):
        M=pre.changes(t=image)
        pre.map_check(pre,M)
        assert pre.evaluate(pre.R,M)==pre.scale(-1,pre.R)
        assert pre.evaluate(pre.Y,M)==pre.Y and pre.evaluate(pre.Z,M)==pre.Z
    assert pre.evaluate(hand,pre.changes(t=hand))==pre.scale(-1,pre.t)!=pre.t
    assert pre.evaluate(handed,pre.changes(t=handed))==pre.t
    assert pre.power(pre.i,4)==pre.one

    for source,dest in ((plus,minus),(minus,plus)):
        m=dest.changes(t=dest.mul(dest.i,dest.t))
        dest.map_check(source,m)
        back=source.changes(t=source.scale(-1,source.mul(source.i,source.t)))
        source.map_check(dest,back)
        assert all(source.evaluate(y,back)==x for x,y in zip(source.variables,m))
        common.map_check(dest,common.variables)
        common.map_check(source,common.changes(t=common.mul(common.i,common.t)))
        dest.map_check(pre,dest.variables)  # Actual sign restriction.
        assert dest.evaluate(pre.R)==dest.R
        # The linked involution restricts by i on + and -i on −.
        assert dest.evaluate(handed)==dest.scale(dest.sign,dest.mul(dest.i,dest.t))
    assert common.i!=common.one and common.mul(common.i,common.t)!=common.t
    assert common.power(common.i,2)==common.one
    print("Both marked sign maps, a literal involution, and full nontrivial S0 return.")

    # F/G curve arrows use this N as independent first jet in width two;
    # width-one G is the named projection N=0, not a second sign.
    for ring in (plus,minus,common):
        swap=ring.changes(t=ring.mul(ring.i,ring.t))
        lower=ring.changes(N={})
        A4=ring.changes(xi=ring.power(ring.xi,4),N={})
        ring.map_check(ring,lower)
        ring.map_check(ring,A4)
        assert ring.evaluate(ring.N,swap)==ring.N
        assert not ring.evaluate(ring.N,lower)
        for x in ring.variables:
            assert ring.evaluate(ring.evaluate(x,swap),lower)==ring.evaluate(ring.evaluate(x,lower),swap)
            assert ring.evaluate(ring.evaluate(x,swap),A4)==ring.evaluate(ring.evaluate(x,A4),swap)
    return plus,minus,common


def norm_controls(plus,minus,common):
    for ring in (plus,minus,common):
        tangent=ring.mul(ring.t,ring.mul(ring.xi,ring.N))
        constant=ring.mul(ring.t,ring.mul(ring.power(ring.Y,2),ring.xi))
        swap=ring.changes(t=ring.mul(ring.i,ring.t))
        A4=ring.changes(xi=ring.power(ring.xi,4),N={})
        for delta in (tangent,constant):
            assert not ring.power(delta,2)
            u=ring.add(ring.one,delta)
            transported=ring.evaluate(u,swap)
            assert u!=transported
            assert ring.norm(u)==ring.norm(transported)==ring.one
            reduction=common.evaluate(u)
            assert common.evaluate(transported)!=reduction
        assert not ring.evaluate(tangent,A4)
        assert ring.evaluate(constant,A4)!=ring.evaluate(ring.evaluate(constant,swap),A4)

    assert common.evaluate(plus.t)==common.evaluate(minus.t)
    for fixture in (
        lambda r:r.mul(r.t,r.mul(r.xi,r.N)),
        lambda r:r.mul(r.t,r.mul(r.power(r.Y,2),r.xi)),
    ):
        ap=plus.add(plus.one,fixture(plus))
        am=minus.add(minus.one,fixture(minus))
        assert common.evaluate(ap)==common.evaluate(am)   # Initially linked.
        j=plus.changes(t=plus.mul(plus.i,plus.t))
        after=plus.evaluate(am,j)
        assert common.evaluate(ap)!=common.evaluate(after)
        assert common.norm(common.evaluate(ap))==common.norm(common.evaluate(after))==common.one
    assert common.norm(common.i)==common.i!=common.one
    assert common.norm(common.zeta)==common.one
    # Compare conjugate-product norm with the cubic determinant formula
    # on coefficients genuinely involving the nonreduced common chart.
    A=common.add(common.one,common.i)
    B=common.t
    C=common.Y
    u=common.add(A,common.add(common.mul(B,common.xi),
                         common.mul(C,common.power(common.xi,2))))
    det=common.add(common.power(A,3),
                   common.mul(common.zeta,common.power(B,3)))
    det=common.add(det,common.mul(common.power(common.zeta,2),common.power(C,3)))
    det=common.add(det,common.scale(-3,common.mul(common.zeta,common.mul(A,common.mul(B,C)))))
    assert common.norm(u)==det
    print("Originally linked physical probes: bare t detected, tangent and constant hidden.")


def count_controls(common):
    # The coefficient residue F64 is generated by zeta and xi. Keep only
    # their basis directions; nilpotents of the FULL common chart remain.
    basis=[common.mul(common.power(common.zeta,j),common.power(common.xi,k))
           for j,k in product(range(2),range(3))]
    field=[]
    for digits in product(range(2),repeat=6):
        x={}
        for d,b in zip(digits,basis):
            x=common.add(x,common.scale(d,b))
        field.append(x)
    units=[a for a in field if a]
    assert len(units)==63 and all(common.power(a,63)==common.one for a in units)
    assert sum(common.norm(a)==common.one for a in units)==21
    assert len({tuple(common.norm(a).items()) for a in units})==3
    coefficient_exponents=common.exponents[:-2]
    base_dimension=len(list(product(*(range(n) for n in coefficient_exponents))))//2
    assert base_dimension==36
    assert base_dimension*3==108
    # Divide out residue degree 1 or 3 for the principal unit groups.
    assert 108-3-(36-1)==70
    assert 2*base_dimension==72
    print("Finite field norm and monic dimensions: constant kernel 21·4^70, tangent 4^72.")


if __name__ == "__main__":
    plus,minus,common=physical_checks()
    norm_controls(plus,minus,common)
    count_controls(common)
