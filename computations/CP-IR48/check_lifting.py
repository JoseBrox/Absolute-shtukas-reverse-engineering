#!/usr/bin/env python3
"""Exact tests of the short path, congruences and primitivity grid."""
from fractions import Fraction as Q
from math import gcd,isqrt,prod
from random import Random


def primes():
    n=2
    P=[]
    while True:
        if all(n%p for p in P if p*p<=n):
            P.append(n)
            yield n
        n+=1


def quadratic(heavy):
    # Find two primes with identical local unit characters.
    odd = sorted(set(heavy) - {2})
    seen = {}
    for q in primes():
        if q == 2 or q in heavy:
            continue
        key = (q % 8,) + tuple(pow(q, (p - 1) // 2, p) for p in odd)
        if key in seen:
            d = q * seen[key]
            assert d <= 2**(4*max(2, len(heavy)) + 24)
            assert d % 8 == 1 and isqrt(d)**2 != d
            assert all(pow(d, (p - 1) // 2, p) == 1 for p in odd)
            return d
        seen[key] = q


def sqrt_pp(d,p,e):
    opts=[0]
    m=1
    for _ in range(e):
        opts=[x+j*m for x in opts for j in range(p) if ((x+j*m)**2-d)%(p*m)==0]
        m*=p
    assert opts
    return opts[0]


def add(x,y,t):
    return (x[0]+y[0]*t,x[1]+y[1]*t)


def dot(x,y):
    return x[0]*y[0]+x[1]*y[1]


def norm(x):
    return max(abs(x[0]),abs(x[1]))


def gauss(u,v):
    while True:
        if dot(v,v)<dot(u,u):
            u,v=v,u
        q=round(Q(dot(u,v),dot(u,u)))
        if not q:
            return u,v
        v=add(v,u,-q)


def determinant(x,y):
    return x[0]*y[1]-x[1]*y[0]


def balanced(data,d,heavy,Qmax,choices):
    # A and B give the light-prime conditions. H gives the norm condition.
    A=B=H=1
    r=0
    for p,e in data.items():
        m=p**e
        if p in heavy:
            t=sqrt_pp(d,p,e)
            r+=H*((t-r)*pow(H,-1,m)%m)
            H*=m
        elif choices[p]:
            A*=m
        else:
            B*=m
    j=r*B*pow(A,-1,H)%H
    u,v=gauss((A*H,0),(A*j,B))
    R=A*B*H
    assert abs(determinant(u,v))==R
    # In a Gauss reduced basis, every vector of sup norm ≤ ||u||₂
    # has both coordinates at most 3 in absolute value, by projection.
    S=[add((i*u[0],i*u[1]),v,j) for i in range(-3,4) for j in range(-3,4) if (i,j)!=(0,0)]
    x=min(S,key=norm)
    y=min((w for w in S if abs(determinant(x,w))==R),key=norm)
    assert norm(y)>=norm(x)
    assert norm(x)*norm(y)<=R
    ok=4*(1+d)*Qmax*norm(x)**2>=R
    if ok:
        assert norm(y)**2<=4*(1+d)*Qmax*R
    return ok,x,y


def find(data,heavy,Qmax,rng):
    d=quadratic(heavy)
    choices={p:rng.randrange(2) for p in data if p not in heavy}
    ok,x,y=balanced(data,d,heavy,Qmax,choices)
    steps=1
    if ok:
        return x,y,d,steps
    h=gcd(*x)
    primitive=tuple(t//h for t in x)
    for p in choices:
        side=int(primitive[0]%p!=0)
        if side==choices[p]:
            continue
        choices[p]=side
        ok,x,y=balanced(data,d,heavy,Qmax,choices)
        steps+=1
        if ok:
            return x,y,d,steps
        assert determinant(x,primitive)==0
    raise AssertionError("all vertices of the forced path were short")


def grid(data,heavy,x,y,d,rng):
    R=abs(determinant(x,y))
    forbidden={Q(j,17) for j in range(-8,9)}
    E0=len(forbidden)+1
    L=(E0+3)*2**len(data)+2*4**len(data)
    H=1+rng.randrange(1,1000)
    B=4*(L+1)*norm(y)*H*(1+d)
    h=determinant(x,y)
    j=round(Q(-B*y[0],h))
    k=round(Q(B*x[0],h))
    u=next(i for i in range(1,L+1)
           if j+i and all((j+i)%p for p in data if y[0]%p==y[1]%p==0))
    for v in range(1,L+1):
        a,b=add(((j+u)*x[0],(j+u)*x[1]),y,k+v)
        if gcd(a,b,R)!=1 or not b or Q(a,b) in forbidden:
            continue
        assert abs(a)*H*(1+d)<=abs(b)
        assert max(abs(a),abs(b))<=6*(L+1)*(1+d)*norm(y)*H
        for p,e in data.items():
            m=p**e
            if p in heavy:
                assert b%p and (a*a-d*b*b)%m==0
            else:
                assert (a*b)%m==0
        return
    raise AssertionError("the grid failed")


def main():
    rng=Random(1702)
    P=[]
    for p in primes():
        P.append(p)
        if len(P)==22:
            break
    # Empty support and the absolute discriminant construction.
    assert all(p%8 == 1 and all(p%t for t in range(2,isqrt(p)+1))
               for p in (17,41,73,89,97,113,137,193,233))
    x,y,d,steps=find({},set(),1,rng)
    grid({},set(),x,y,d,rng)
    tests=reductions=1
    detours=two=0
    for _ in range(500):
        data={p:rng.randrange(1,6) for p in rng.sample(P,rng.randrange(1,10))}
        Qmax=rng.choice([p**e for p,e in data.items()]+[1,10**18])
        Qmax=max((p**e for p,e in data.items() if p**e<=Qmax),default=1)
        heavy={p for p,e in data.items() if p**e>Qmax}
        x,y,d,steps=find(data,heavy,Qmax,rng)
        assert steps<=len(data)-len(heavy)+1
        grid(data,heavy,x,y,d,rng)
        tests+=1
        reductions+=steps
        detours+=steps>1
        two+=2 in heavy
    for j in range(4,17):
        data={p:1 for p in P[:j]}
        class AllA:
            def randrange(self,n):
                return 1
        x,y,d,steps=find(data,set(),P[j-1],AllA())
        assert steps<=j+1
        grid(data,set(),x,y,d,rng)
        tests+=1
        reductions+=steps
        detours+=steps>1
    assert detours>0 and two>0
    print(f"Passed {tests} exact grids, {reductions} lattice reductions, "
          f"{detours} nontrivial paths, {two} heavy dyadic tests.")


if __name__=="__main__":
    main()
