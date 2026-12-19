#!/usr/bin/env python3
"""Exact higher coefficient width guards on raw and repaired signed units."""

from itertools import product

from check_higher_orbit_norm_marks import Higher, tau, closed
from check_physical_sign_swap_and_coefficient_norm import Chart


def sub(r,x,y):
    return r.add(x,r.scale(-1,y))


def lmul(r,u,v):
    out=[{} for _ in u]
    for i,x in enumerate(u):
        for j,y in enumerate(v[:len(out)-i]):
            out[i+j]=r.add(out[i+j],r.mul(x,y))
    return tuple(out)


def pmul(r,u,v):
    out=[{} for _ in u]
    masks=(0,1,2,3)[:len(u)]
    for i,x in zip(masks,u):
        for j,y in zip(masks,v):
            if not (i&j) and (i|j)<len(u):
                out[i|j]=r.add(out[i|j],r.mul(x,y))
    return tuple(out)


def image(r,u):
    a,b,c=u[:3]
    return (a,b,b,r.scale(2,c)) if len(u)==4 else (a,b,b)


def ngroup(r,u,multiply,degree=9,step=1):
    out=(r.one,)+({},)*(len(u)-1)
    for k in range(degree):
        out=multiply(r,out,tuple(tau(r,x,step*k) for x in u))
    return out


def gamma3(r,u):
    _,b,c,d=u
    return r.add(sub(r,d,r.mul(b,c)),r.scale(pow(3,-1,r.m),r.power(b,3)))


def gammaD(r,u):
    return sub(r,u[3],r.mul(u[1],u[2]))


def test_native(a):
    p,m,e=Higher(4,1,a),Higher(4,-1,a),Higher(2,1,a)
    for r in (p,m,e):
        u=(r.one,r.t,r.xi,r.Y)
        v=(r.one,r.i,r.Z,r.power(r.xi,2))
        w=lmul(r,u,v)
        assert image(r,w)==pmul(r,image(r,u),image(r,v))
        assert w[:3]==lmul(r,u[:3],v[:3])
        assert gamma3(r,w)==r.add(gamma3(r,u),gamma3(r,v))
        assert gammaD(r,image(r,w))==r.add(gammaD(r,image(r,u)),gammaD(r,image(r,v)))
        assert gammaD(r,image(r,u))==sub(r,r.scale(2,u[2]),r.power(u[1],2))
        assert image(r,u)[:3]==image(r,u[:3])
        for degree,step in ((9,1),(3,3)):
            assert image(r,ngroup(r,u,lmul,degree,step))==ngroup(r,image(r,u),pmul,degree,step)
        for e2 in (r.xi,r.t):
            e2=r.scale(2,e2) if r.m==4 else e2
            e3=r.power(r.xi,2)
            lost=(r.one,{},e2,e3)
            assert e2 and e3 and image(r,lost)==(r.one,{},{},{})
            # Norm of square-zero raw layer is linear and sees only scalar parts.
            n=ngroup(r,lost,lmul)
            traces=[]
            for x in (e2,e3):
                y={}
                for j in range(9): y=r.add(y,tau(r,x,j))
                traces.append(y)
            assert n==(r.one,{},*traces)
            assert lmul(r,lost,(r.one,{},r.scale(-1,e2),r.scale(-1,e3)))==(r.one,{},{},{})
            assert tau(r,e3)!=e3 and gamma3(r,lost)==e3
            assert image(r,lost[:3])==(r.one,{},{})
        # Addition of the pure top layer cannot change the determinant on P;
        # but the raw norm/deck distinguish both its scalar and foreign directions.
        assert ngroup(r,(r.one,{},{},r.t),lmul)!=(r.one,{},{},{})
        assert ngroup(r,(r.one,{},{},r.xi),lmul)==(r.one,{},{},{})
        assert tau(r,r.xi)!=r.xi
        # Both genuine first-jet receivers factor through the named raw and repaired maps.
        # Pure deck retains these high jets; the actual allowed relative scaling kills them.
        for s in (4,64):
            assert not r.scale(s*s,r.xi) and not r.scale(s**3,r.xi)
        if r.m==4:
            assert r.scale(2,r.t) and r.scale(2,r.xi)
            assert image(r,(r.one,{},r.xi,{}))!=(r.one,{},{},{})
            assert image(r,(r.one,{},r.xi))==(r.one,{},{})
        else:
            assert image(r,(r.one,{},r.xi,{}))==(r.one,{},{},{})

    # Raw linked lifting distinguishes matching D halves, not only common repaired residues.
    up=(p.one,{},p.one,{})
    um=(m.one,{},{},{})
    assert tuple(e.evaluate(x) for x in image(p,up))==tuple(e.evaluate(x) for x in image(m,um))
    assert e.evaluate(up[2])!=e.evaluate(um[2])
    assert tuple(e.evaluate(x) for x in image(p,up[:3]))==tuple(e.evaluate(x) for x in image(m,um[:3]))
    u=(p.one,{},p.xi,p.t)
    v=(m.one,{},m.xi,m.i)
    assert e.evaluate(u[2])==e.evaluate(v[2])
    assert e.evaluate(gamma3(p,u))!=e.evaluate(gamma3(m,v))
    assert e.evaluate(p.scale(2,p.xi))=={} and e.evaluate(p.xi)==e.evaluate(m.xi)
    # Same hand twice is trivial on 2E and on E0, not on any lift of t.
    for r in (p,m):
        j2=r.changes(t=r.scale(-1,r.t))
        r.map_check(r,j2)
        assert r.evaluate(r.scale(2,r.t),j2)==r.scale(2,r.t)
        assert r.evaluate(r.t,j2)!=r.t
        assert e.evaluate(r.evaluate(r.t,j2))==e.evaluate(r.t)
        for x in (r.one,r.t,r.xi,r.Y,r.Z):
            lift=r.add(r.t,r.scale(2,x))
            assert r.evaluate(lift,j2)!=lift


def square_rank(r):
    basis=list(product(*(range(n) for n in r.exponents[:-1])))
    slots={e+(0,):i for i,e in enumerate(basis)}
    pivots={}
    for e in basis:
        v=sum(1<<slots[g] for g,a in r.monomial(tuple(2*i for i in e)+(0,)).items() if a)
        while v:
            h=v.bit_length()-1
            if h not in pivots:
                pivots[h]=v
                break
            v^=pivots[h]
    return len(basis),len(pivots)


class Small:
    """Truncated scalar lanes Z/h[x]/x^d; exact small groups."""
    def __init__(self,h,d):
        self.h=h
        self.d=d
        self.elements=tuple(product(range(h),repeat=d))
        self.zero=self.elements[0]
    def sum(self,*xs):
        return tuple(sum(z)%self.h for z in zip(*xs))
    def mul(self,x,y):
        return tuple(sum(x[i]*y[j-i] for i in range(j+1))%self.h for j in range(self.d))


class LinkedSmall:
    h=4
    elements=tuple((a,b) for a,b in product(range(4),repeat=2) if (a-b)%2==0)
    zero=(0,0)
    @staticmethod
    def sum(*xs):
        return tuple(sum(z)%4 for z in zip(*xs))
    @staticmethod
    def mul(x,y):
        return tuple(a*b%4 for a,b in zip(x,y))


def exact_small(r,expect,enumerate_subgroups=False):
    G=tuple(product(r.elements,repeat=2))
    zero=(r.zero,r.zero)
    def plus(u,v):
        b,c=u; B,C=v
        return r.sum(b,B),r.sum(c,C,r.mul(b,B))
    K=frozenset((r.zero,c) for c in r.elements if r.sum(c,c)==r.zero)
    power=set(G)
    dims=[]
    for j in range(4):
        k=len(K&power)
        assert k==1<<(k.bit_length()-1)
        dims.append(k.bit_length()-1)
        power={plus(x,x) for x in power}
    assert tuple(dims)==expect
    if enumerate_subgroups:
        # Independently find the largest possible kernel disjoint from K.
        seen={frozenset((zero,))}
        work=list(seen)
        while work:
            H=work.pop()
            for g in G:
                if g in H: continue
                new=set(H)
                coset=set(H)
                while True:
                    coset={plus(x,g) for x in coset}
                    if coset<=new: break
                    new|=coset
                new=frozenset(new)
                if new not in seen:
                    seen.add(new); work.append(new)
        maxker=max(len(H) for H in seen if len(H&K)==1)
        assert len(G)//maxker==1<<sum(dims)


if __name__=="__main__":
    for a in (1,2):
        test_native(a)
        assert square_rank(Higher(2,1,a))==(648,90)
    exact_small(Small(4,1),(1,1,1,0),True)
    exact_small(Small(2,2),(2,1,0,0),True)
    exact_small(Small(4,2),(2,2,1,0))
    exact_small(Small(4,3),(3,3,2,0))
    exact_small(LinkedSmall(),(2,1,1,0),True)
    print("Both marked higher orbits, norm/width diagrams and linked raw-lift guards passed.")
    print("Exact full rank of square (648,90); small-group filtrations and subgroup minima passed.")

