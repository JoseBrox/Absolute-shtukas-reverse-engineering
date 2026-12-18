#!/usr/bin/env python3
"""Symmetric rank/Smith residues, exact mixed laws, and an isospectral obstruction."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd


def matrix(t):
    a,b,c,x,y,z=t
    return ((a,x,y),(x,b,z),(y,z,c))


def det(t):
    a,b,c,x,y,z=t
    return a*b*c+2*x*y*z-a*z*z-b*y*y-c*x*x


def val(t,p,k):
    j=0
    while j<k and t%p==0:
        j+=1
        t//=p
    return j


def four_mul(a,b):
    # F4=F2[w]/(w²+w+1), encoded by binary coefficients.
    x,y=a&1,a>>1
    r,s=b&1,b>>1
    return (x*r ^ y*s) | ((x*s ^ y*r ^ y*s)<<1)


def field(q):
    if q==4:
        return (lambda a,b:a^b), (lambda a:a), four_mul, (lambda a:four_mul(a,a))
    return (lambda a,b:(a+b)%q), (lambda a:(-a)%q), (lambda a,b:a*b%q), (lambda a:pow(a,-1,q))


def rank(t,q):
    add,neg,mul,inv=field(q)
    m=list(map(list,matrix(t)))
    k=0
    for j in range(3):
        i=next((i for i in range(k,3) if m[i][j]),None)
        if i is None:
            continue
        m[k],m[i]=m[i],m[k]
        for i in range(k+1,3):
            c=neg(mul(m[i][j],inv(m[k][j])))
            for h in range(j,3):
                m[i][h]=add(m[i][h],mul(c,m[k][h]))
        k+=1
    return k


def w(n,q):
    if n==0:
        return (Q(1),)
    if n==1:
        return (Q(1,q),1-Q(1,q))
    if n==2:
        return (Q(1,q**3),Q(q*q-1,q**3),Q(q-1,q))
    assert n==3
    return tuple(Q(a,q**6) for a in (1,q**3-1,q**5-q*q,q*q*(q-1)*(q**3-1)))


def smith_law(n,q,k):
    if k==0 or n==0:
        return {(0,)*k:Q(1)}
    out={}
    for r,weight in enumerate(w(n,q)):
        if r==n:
            nexts={():Q(1)}
        else:
            nexts=smith_law(n-r,q,k-1)
        for ls,prob in nexts.items():
            tup=(r,)+ls
            tup=tup+(0,)*(k-len(tup))
            out[tup]=out.get(tup,0)+weight*prob
    return out


def kernel_log(g,M,p):
    n=sum(all(sum(a*x for a,x in zip(row,v))%M==0 for row in g)
          for v in product(range(M),repeat=3))
    j=0
    while n>1:
        assert n%p==0
        n//=p
        j+=1
    return j


def coefficient(q,j):
    a=Q(1,q)
    return (1-a)*(1-a**3)*a**j*sum((a**i for i in range(j//2+1)),Q(0))


def census_checks():
    for q in (2,3,4,5,7):
        c=Counter(rank(t,q) for t in product(range(q),repeat=6))
        assert tuple(Q(c[r],q**6) for r in range(4))==w(3,q)
    for p,k in ((2,1),(2,2),(2,3),(3,2),(5,1)):
        M=p**k
        c=Counter(val(det(t),p,k) for t in product(range(M),repeat=6))
        assert tuple(Q(c[j],M**6) for j in range(k))==tuple(coefficient(p,j) for j in range(k))
    p,k=2,2
    c=Counter()
    for t in product(range(p**k),repeat=6):
        g=matrix(t)
        a,b=kernel_log(g,p,p),kernel_log(g,p*p,p)
        c[(3-a,2*a-b)]+=1
    target=smith_law(3,p,k)
    assert set(c)==set(target)
    assert all(Q(number,p**(6*k))==target[t] for t,number in c.items())


def mutual_prob(q,k,l):
    R=max(k,l)
    den=q**(k+l)
    finite=sum((Q(q-1,q**(a+1))*q**((min(a,k)//2)+(min(a,l)//2))
                for a in range(R)),Q(0))
    return (finite+Q(q**(k//2+l//2),q**R))/den


def mix_brute(p,k,l):
    M=p**max(k,l)
    n=0
    for x,y,z,b,c in product(range(M),repeat=5):
        n+=(x*y-b*b)%p**k==0 and (x*z-c*c)%p**l==0
    return Q(n,M**5)


def star_checks():
    for p,k,l in ((2,1,1),(2,1,2),(2,2,2),(2,2,3),(2,3,3),(3,1,1),(3,2,2)):
        assert mix_brute(p,k,l)==mutual_prob(p,k,l)
    for q in (2,3,4,5,9):
        m=Q(1,q*q)+Q(1,q**3)-Q(1,q**4)
        pair=Q(2,q**4)-Q(1,q**6)
        assert mutual_prob(q,2,2)==pair
        assert pair-m*m==Q(1,q**2)*(1-Q(1,q**2))*(Q(1,q)-Q(1,q**2))**2>0
        assert mutual_prob(q,1,1)==Q(1,q*q)


def minors(v,b,c,d):
    return (v*v-b*b,v*v-c*c,v*v-d*d,b*c-v*d,b*d-v*c,c*d-v*b)


def bil(g,u,v):
    return sum(a*g[i][j]*b for i,a in enumerate(u) for j,b in enumerate(v))


def comparison_checks():
    A=(11,-55,-247)
    B=(5,143,209)
    assert sum(x*x for x in A)==sum(x*x for x in B)==64155
    assert A[0]*A[1]*A[2]==B[0]*B[1]*B[2]==149435
    for e in (A,B):
        a,b,c=e
        assert gcd(*e)==1 and gcd(a*a-b*b,a*a-c*c)==24
        assert all(gcd(x,6)==1 for x in e)
    for i in (0,1,2,9):
        d=5185+5184*i
        ts=((d,d,d)+A,(d,d,d)+B)
        mats=list(map(matrix,ts))
        delta=det(ts[0])
        assert delta==det(ts[1])==d**3-64155*d+298870>0
        assert all(max(map(abs,t))==d for t in ts)
        assert all(gcd(*minors(d,*e))==2 for e in (A,B))
        assert val(delta,2,8)==2 and val(delta,3,8)==0
        assert [[val(x,2,8) for x in minors(d,*e)[:3]] for e in (A,B)]==[[3,4,4],[3,5,5]]
        assert [[val(x,3,8) for x in minors(d,*e)[:3]] for e in (A,B)]==[[1,3,1],[1,2,1]]
        for p in (2,3):
            residues=[tuple(tuple(x%p for x in row) for row in g) for g in mats]
            assert residues[0]==residues[1]
        E=((1,1,0),(1,0,1))
        for g in mats:
            # Canonical depth-one form on the common mod-2 radical.
            assert [[(bil(g,u,v)//2)%2 for v in E] for u in E]==[[0,1],[1,0]]
    # Converse: all individual proper labelled principal presentations are
    # isometric (one edge sign can be switched on its pair). The cycle is not.
    P,N=(1,1,1,5,7,11),(1,1,1,5,7,-11)
    assert [minors(1,*t[3:])[:3] for t in (P,N)]==[(-24,-48,-120)]*2
    assert det(P)-det(N)==4*5*7*11 and (det(P),det(N))==(576,-964)
    assert [(val(det(t),2,8),val(det(t),3,8)) for t in (P,N)]==[(6,2),(2,0)]


if __name__=="__main__":
    census_checks()
    star_checks()
    comparison_checks()
    print("PASS: five residue fields (including F4), five prime-power determinant censuses, "
          "full mod-4 Smith transition, seven exact mixed star controls, "
          "four equal-height isospectral marked pairs at both 2 and 3 and a signed triangle control")
