#!/usr/bin/env python3
"""Exact finite packet observations, Kummer relation metric, and dyadic jets."""

from fractions import Fraction as F
from itertools import product
from random import Random


def lg(n):
    k=n.bit_length()-1
    assert n==2**k
    return k


def v2(x):
    if not x:
        return float('inf')
    x=F(x)
    def nu(m): return (abs(m)&-abs(m)).bit_length()-1
    return nu(x.numerator)-nu(x.denominator)


def apply(A,x,m):
    return tuple(sum(a*b for a,b in zip(row,x))%m for row in A)


def image(A,P,m):
    return {apply(A,x,m) for x in P}


def conditional(P,K):
    assert K<=P
    return lg(len(P))-lg(len(K))


def finite_defects():
    rng=Random(25811)
    count=0
    for h in range(2,5):
        m=2**h
        P=set(product(range(m),repeat=2))
        for b in range(h+1):
            v=2**b
            K=set(product(range(0,m,v),repeat=2))
            for _ in range(14):
                A,B=tuple(tuple(rng.randrange(-3,4) for _ in range(2)) for _ in range(2))
                J=(A,B)
                U=image(J,P,m); V=image(J,K,m)
                pa,pb=image((A,),P,m),image((B,),P,m)
                ka,kb=image((A,),K,m),image((B,),K,m)
                proj={(x[0],y[0]) for x,y in product(ka,kb)}
                corr=conditional(U&proj,V)
                ker={x for x in P if apply(J,x,m)==(0,0)}
                assert conditional(P,K)==conditional(U,V)+conditional(ker,K&ker)
                assert conditional(P,K)<=lg(len(ker))+conditional(pa,ka)+conditional(pb,kb)+corr
                a=min(v2(t) for row in J for t in row)
                d=v2(A[0]*B[1]-A[1]*B[0])
                if a==float('inf'):
                    crit=[]
                elif d==float('inf'):
                    crit=[a]
                else:
                    crit=[a,d-a]
                predicted=sum(min(h,b+s)-max(b,min(h,s)) for s in crit)
                HV={(x,y) for x,y in P if x%v==y%v==0}
                assert conditional(U&HV,V)==predicted and corr<=predicted<=sum(crit)
                # Refine by all one-digit cuts: test the exact grade identity
                # independently from the Smith computation above.
                grades=da=db=0
                for c in range(h-1,-1,-1):
                    j=2**c
                    reduce=lambda S:{(x%(2*j),y%(2*j)) for x,y in S}
                    Gc={x for x in P if all(t%j==0 for t in x)}
                    Uf=reduce(U&Gc); Vf=reduce(V&Gc)
                    Ua=reduce(image(J,Gc,m)); Va=reduce(image(J,K&Gc,m))
                    da+=conditional(Uf,Ua);db+=conditional(Vf,Va)
                    grades+=conditional(Ua,Va)
                assert grades==conditional(U,V)+db-da
                assert db<=h*sum(crit)
                count+=1
    return count


def actual_packet():
    r2,r3,e=(2,-1,0),(3,0,-1),(1,0,0)
    dot=lambda a,b:sum(x*y for x,y in zip(a,b))
    assert dot(r2,(1,2,3))==dot(r3,(1,2,3))==0 and dot(e,(1,2,3))==1
    # r2,r3,p1 form a simultaneous integral basis of the path lattice.
    assert r2[1]*r3[2]-r2[2]*r3[1]==1
    G=[[dot(x,y) for y in (r2,r3)] for x in (r2,r3)]
    assert G==[[5,6],[6,10]] and G[0][0]*G[1][1]-G[0][1]**2==14
    mul=lambda x,y:(x[0]*y[0]+3*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
    def power(x,n):
        out=(1,0)
        for _ in range(n): out=mul(out,x)
        return out
    points=[]
    for root in ((3,1),(3,-1)):
        W=power(root,4)
        assert power(power(root,2),4)==power(W,2) and power(power(root,3),4)==power(W,3)
        points.append(W)
    assert points[0]!=points[1]
    return points,G


def qadd(x,y): return x[0]+y[0],x[1]+y[1]


def qmul(x,y):
    a,b=x; c,d=y
    return a*c+b*d,a*d+b*c+b*d


def qinv(x):
    a,b=x
    y=a+b,-b
    n,z=qmul(x,y)
    assert n and not z
    return y[0]/n,y[1]/n


def jet(r):
    return qadd(qinv((F(1),F(2**r,2**(2*r)+1))),(F(-1),F(0)))


def near_singular_controls():
    for r in range(1,21):
        a=jet(r)
        assert min(map(v2,a))==r
    # Enumerate the genuine unramified local ring mod 2^3 at r=1.
    h,v,m=3,2,8
    mod=lambda x:tuple(y%m for y in x)
    ring=list(product(range(m),repeat=2)); zero=(0,0)
    a=tuple((t.numerator*pow(t.denominator,-1,m))%m for t in jet(1))
    P=set(product(ring,repeat=2))
    K={p for p in P if all(y%2**v==0 for y in p[1])}
    J=lambda p:(p[0],mod(qadd(p[0],qmul(a,p[1]))))
    A={J(p) for p in P}; B={J(p) for p in K}
    ker={p for p in P if J(p)==(zero,zero)}
    assert ker<=K and len(ker)==4
    assert conditional(P,K)==conditional(A,B)==4
    assert {p[0] for p in A}=={p[0] for p in B} and {p[1] for p in A}=={p[1] for p in B}
    return len(ker),conditional(P,K),conditional(A,B)


if __name__=='__main__':
    print('exact joint/grade packet cases:',finite_defects(),'; positive Kummer packets and Gram:',actual_packet(),
          '; quadratic kernel count, source bits, hidden joint bits:',near_singular_controls())
