#!/usr/bin/env python3
"""Gaussian/Eisenstein determinant counts and exact residue-heat controls."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import isqrt


def primes(n):
    a=bytearray(b"\1")*(n+1)
    if n<2:
        return []
    a[:2]=b"\0\0"
    for p in range(2,isqrt(n)+1):
        if a[p]:
            a[p*p:n+1:p]=b"\0"*((n-p*p)//p+1)
    return [p for p in range(2,n+1) if a[p]]


def mul(x,y,tr):
    a,b=x
    c,d=y
    return a*c-b*d,a*d+b*c+tr*b*d


def sub(x,y):
    return x[0]-y[0],x[1]-y[1]


def conj(x,tr):
    return x[0]+tr*x[1],-x[1]


def norm(x,tr):
    a,b=x
    return a*a+tr*a*b+b*b


def divis(x,y,tr):
    n=norm(y,tr)
    a,b=mul(x,conj(y,tr),tr)
    return a%n==0 and b%n==0


def split_generator(p,tr):
    for b in range(1,2*isqrt(p)+3):
        d=4*p-(4-tr*tr)*b*b
        if d<0:
            break
        a=isqrt(d)
        if a*a==d and (a-tr*b)%2==0:
            x=((a-tr*b)//2,b)
            assert norm(x,tr)==p
            return x
    raise ValueError((p,tr))


def prime_ideals(R,tr):
    ram=2 if tr==0 else 3
    for p in primes(R):
        if p==ram:
            yield p,(1,1 if tr==0 else -1)
        elif p%(4 if tr==0 else 3)==1:
            a=split_generator(p,tr)
            yield p,a
            yield p,conj(a,tr)
        elif p*p<=R:
            yield p*p,(p,0)


def ideal_norms(R,tr):
    ram=2 if tr==0 else 3
    for p in primes(R):
        if p==ram:
            yield p
        elif p%(4 if tr==0 else 3)==1:
            yield p
            yield p
        elif p*p<=R:
            yield p*p


def density(R,tr):
    S=10**36
    lo=hi=S
    for q in ideal_norms(R,tr):
        n,d=q**4-q*q-q+1,q**4
        lo,hi=lo*n//d,-((-hi*n)//d)
    # At most two ideals of any integer norm in these quadratic fields.
    return Q(lo,S)-Q(2,R)-Q(1,R*R),Q(hi,S)


def rational_density(R):
    S=10**36
    lo=hi=S
    for q in primes(R):
        n,d=q**4-q*q-q+1,q**4
        lo,hi=lo*n//d,-((-hi*n)//d)
    return Q(lo,S)-Q(1,R)-Q(1,2*R*R),Q(hi,S)


def lattice_box(B,tr):
    V=list(product(range(-B,B+1),repeat=2))
    R=(4 if tr==0 else 6)*B*B
    width=2*R+1
    mask=bytearray(b"\1")*(width*width)
    mask[R*width+R]=0
    for q,a in prime_ideals(R,tr):
        c,d=mul(a,a,tr)
        T=2*R//q
        for u,v in product(range(-T,T+1),repeat=2):
            x,y=c*u-d*v,c*v+d*u+tr*d*v
            if -R<=x<=R and -R<=y<=R:
                mask[(x+R)*width+y+R]=0
    prod=Counter(mul(x,y,tr) for x,y in product(V,repeat=2))
    squares=Counter(mul(z,z,tr) for z in V)
    return sum(a0*b0*mask[(x-u+R)*width+y-v+R]
               for (x,y),a0 in prod.items() for (u,v),b0 in squares.items())


def brute(B,tr):
    R=(4 if tr==0 else 6)*B*B
    V=list(product(range(-B,B+1),repeat=2))
    ps=[mul(a,a,tr) for q,a in prime_ideals(R,tr)]
    n=0
    for x,y,z in product(V,repeat=3):
        a=sub(mul(x,y,tr),mul(z,z,tr))
        n+=a!=(0,0) and all(not divis(a,p,tr) for p in ps)
    return n


def roots(q,k):
    if k==0:
        return 1
    if k==1:
        return q*q
    return (q*q-1)*q**(2*k-2)+q**3*roots(q,k-2)


def reps(a,tr):
    N=norm(a,tr)
    out={}
    for x in product(range(N),repeat=2):
        z=mul(x,conj(a,tr),tr)
        out.setdefault((z[0]%N,z[1]%N),x)
    assert len(out)==N
    return list(out.values())


def local_checks():
    cases=[(0,(1,1),2,3),(0,(2,1),5,2),(0,(3,0),9,1),
           (-1,(1,-1),3,3),(-1,(3,1),7,1),(-1,(2,0),4,2)]
    for tr,pi,q,kmax in cases:
        a=(1,0)
        for k in range(1,kmax+1):
            a=mul(a,pi,tr)
            V=reps(a,tr)
            assert len(V)==q**k
            assert sum(divis(sub(mul(x,y,tr),mul(z,z,tr)),a,tr) for x,y,z in product(V,repeat=3))==roots(q,k)
    for q in (2,3,4,5,7,9,13,16,27):
        b=[Q(roots(q,k),q**(3*k)) for k in range(20)]
        v=[x-y for x,y in zip(b,b[1:])]
        for n in range(19):
            coeff=sum(a*v[n-i] for i,a in enumerate((Q(1),-Q(1,q),-Q(1,q**3),Q(1,q**4))) if n>=i)
            expect=(1-Q(1,q))*(1 if n==0 else (-Q(1,q**3) if n==1 else 0))
            assert coeff==expect
    # Norm-squarefree and ideal-squarefree are different predicates.
    for tr,x in ((0,(3,0)),(0,(5,0)),(-1,(2,0)),(-1,(7,0))):
        assert isqrt(norm(x,tr))**2==norm(x,tr)
        assert all(not divis(x,mul(a,a,tr),tr) for q,a in prime_ideals(isqrt(norm(x,tr)),tr))
    for tr,p in ((0,2),(-1,3)):
        assert any(divis((p,0),mul(a,a,tr),tr) for q,a in prime_ideals(p,tr))
    def heat(q,u):
        return (1-Q(1,q))*(1-u/q**3)/((1-u/q)*(1-u*u/q**3))
    u=Q(1,2)
    assert heat(5,u)**2 < heat(5,u*u)       # split Gaussian p=5
    assert heat(3**2,u*u) > heat(3,u*u)    # inert Gaussian p=3
    assert heat(2,u) > heat(2,u*u)         # ramified Gaussian p=2
    assert heat(7,u)**2 < heat(7,u*u)       # split Eisenstein p=7
    assert heat(2**2,u*u) > heat(2,u*u)    # inert Eisenstein p=2
    assert heat(3,u) > heat(3,u*u)         # ramified Eisenstein p=3
    # Equal determinant height and equal marked tuple height, with every slot
    # nonzero, but opposite ideal-squarefree verdicts at a single split prime.
    cases = (
        (0,3, ((1,2),(-1,-1)), ((2,0),(-1,0)), (2,1), 5),
        (-1,5, ((1,1),(-1,-2)), ((2,-1),(-2,1)), (3,1), 7),
    )
    for tr,X,bad,good,pi,p in cases:
        x=(X,0)
        actual=[]
        for y,z in (bad,good):
            assert min(norm(y,tr),norm(z,tr))>0
            assert max(norm(x,tr),norm(y,tr),norm(z,tr))==X*X
            actual.append(sub(mul(x,y,tr),mul(z,z,tr)))
        assert actual==[mul(pi,pi,tr),(p,0)]
        assert norm(actual[0],tr)==norm(actual[1],tr)==p*p
        assert divis(actual[0],mul(pi,pi,tr),tr)
        assert all(not divis(actual[1],mul(a,a,tr),tr) for q,a in prime_ideals(p,tr))


def rational_box(B):
    R=4*B*B
    sf=bytearray(b"\1")*(R+1)
    sf[0]=0
    for p in primes(isqrt(R)):
        q=p*p
        sf[q:R+1:q]=b"\0"*((R-q)//q+1)
    v=Counter(x*y for x,y in product(range(B,2*B+1),repeat=2))
    counts=[0,0,0]
    for z in range(1,B):
        for prod,m in v.items():
            Qv=prod-z*z
            if sf[Qv]:
                counts[0]+=m
                if Qv%2:
                    counts[1]+=m
                if Qv%3:
                    counts[2]+=m
    return counts


if __name__=="__main__":
    local_checks()
    expected={0:{9:28688404,16:764428244},-1:{9:34406054,16:950696942}}
    for tr,name in ((0,"Gaussian"),(-1,"Eisenstein")):
        assert all(lattice_box(b,tr)==brute(b,tr) for b in (1,2))
        lo,hi=density(1_000_000,tr)
        assert Q(598709 if tr==0 else 742214,10**6)<lo<hi<Q(598712 if tr==0 else 742217,10**6)
        for B,expect in expected[tr].items():
            N=(2*B+1)**6
            n=lattice_box(B,tr)
            assert n==expect
            delta=Q(n,N)
            assert max(abs(delta-hi),abs(delta-lo))<Q(12 if B==9 else 7,1000)
            if tr==0 and B==9:
                assert delta>hi
            else:
                assert delta<lo
            print(f"{name} B={B}: {n}/{N}; density enclosure in millionths "
                  f"[{(10**6*lo)//1},{-((-10**6*hi)//1)}]; "
                  f"signed excess in millionths [{(10**6*(delta-hi))//1},{-((-10**6*(delta-lo))//1)}]",flush=True)
    B=512
    N=(B+1)**2*(B-1)
    v=rational_box(B)
    assert v==[72080150,52511776,55636399]
    lo,hi=rational_density(1_000_000)
    for count,sc,err in zip(v,(Q(1),Q(8,11),Q(27,35)),(Q(1,10000),Q(75,100000),Q(32,100000))):
        assert Q(count,N)>sc*hi and Q(count,N)-sc*lo<err
    print(f"Rational restriction: {v}/{N} "
          "(Q, Q(i), Q(zeta3)); exact conductor-dependent ideal divisibility",flush=True)
