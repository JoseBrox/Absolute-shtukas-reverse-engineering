
#!/usr/bin/env python3
"""Exact rational controls for finite Beal flags and mixed partition caps."""
from fractions import Fraction as F
from itertools import product
from math import gcd,prod

def val(n,p):
    assert n
    a,b=F(n).numerator,F(n).denominator
    t=0
    while a%p==0:
        a//=p; t+=1
    while b%p==0:
        b//=p; t-=1
    return t

def pair_congruences():
    cases=0
    for p,ij,t,m,u in product((2,3,5,7),((0,1),(1,2),(0,2)),
                              (0,1,2),range(0,16),(1,-1)):
        i,j=ij
        a=p**i*t
        b=p**j*t
        q=p**(j-i)
        z=p**m*u
        r0=F(z,p**(2*a))
        r1=F(z,p**(2*b))
        if r0.denominator!=1 or r1.denominator!=1:
            actual=False
        else:
            # Explicit pair-CRT residue check, not order comparison.
            actual=(r1.numerator-pow(r0.numerator,q,p))%p==0
        assert actual == (t==0 or m>=2*b+1)
        cases+=1
    return cases

def direct_pivots(c,delta,t):
    assert 0<=t<=c/2
    low=min(2*t,delta)
    if delta>=2*t:
        m,n=c-4*t,F(2)
        if n<=m:
            p,q=c-8*t,F(3)
        else:
            p,q=4-c,c+1-8*t
    else:
        m,n=c-2*delta,1+c-4*t
        if m<=n:
            p,q=c+1-8*t,c+1-4*delta
        else:
            p,q=c-4*delta-1,c+2-8*t
    two=low+(2*t+min(m,n))/2
    three=two+(4*t+min(p,q))/4
    return two,three

def deltas(m,c):
    if m%2:
        return (c-2,)
    if m%4==0:
        return (c-1,c-F(1,2))
    return (c,c-1)

def mixed():
    count=nonnegative=0
    for m in range(4,61):
        c=1+F(m,2)
        a=(c-2)/4
        b=(2*c-3)/8
        for d in deltas(m,c):
            for k in range(int(16*c)+1):
                t=F(k,32)
                p2,p3=direct_pivots(c,d,t)
                e=p3-p2-min(4*t,c-4*t)/4
                assert 0<=e<=F(3,4)
                nonnegative+=1
                if c>=4 and c/8<=t<=c/2-F(3,4):
                    target=0 if t<=a else 2*(t-a) if t<=b else F(1,4)
                    assert e==target,(m,c,d,t,e,target)
                    count+=1
    return count,nonnegative

def optimizer_bounds():
    count=0
    # w^8 lets all comparisons use rational arithmetic.
    gt=lambda w8,u: u>=0 and w8>=u**8
    le=lambda w8,u: u>=0 and w8<=u**8
    for m in range(4,201):
        c=1+F(m,2)
        long8=(c-2)**8/F(75**2)
        assert gt(long8,(c-3)/4)
        assert le(long8,F(2,5)*(c-2)) # (5/8)w <= a
        assert gt(long8,c/4)==(m>=14)
        for d in deltas(m,c):
            h=c-d
            if h==2: K=(3*c-3)/2
            elif h==1: K=(3*c-1)/2
            elif h==F(1,2): K=3*c/2+F(1,4)
            else: K=3*c/2
            b1=K-c/2
            b2=(5*c+2)/2-K
            one=F(25,3)*b2**4>=16*b1**4
            short8=F(9,625)*b1**8 if one else F(3,400)*(b1*b2)**4
            assert gt(short8,(2*c-3)/4) # first triple node reaches plateau
            assert le(short8,F(4,5)*c) # last triple node in first orientation
            assert le(short8,F(4,5)*b1) # last triple node below pair upper switch
            # Negative-conormal line never beats plateau on this band.
            assert le(short8,F(4,5)*(d+F(3,4)))
            count+=1
    return count

def conormal_sufficiency():
    # Finite rational model of the exact conormal division calculation.
    # Take valuations as integers here; the proof works with fractional orders.
    count=0
    for p,a,g,L,mh in product((2,3,5),range(5),range(5),range(2),range(3)):
        if L>g:
            continue
        m=2*a+g+1+mh
        main=F(p)**(m-2*a)
        den=F(p)**g
        qp=main/den
        h=F(p)**(g-L)
        u=F(p)**(m-1-2*a)
        residual=(u-qp*h)/den
        assert qp.denominator==1 and residual.denominator==1
        count+=1
    return count


def mul(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))

def det(a):
    return a[0][0]*a[1][1]-a[0][1]*a[1][0]

def E12(a):
    return ((1,a),(0,1))

def E21(a):
    return ((1,0),(a,1))

def reduction(a,M):
    return tuple(tuple(x%M for x in row) for row in a)

def lift(a,M):
    k=next(t for t in range(M)
           if gcd(a[0][0]+t*a[1][0],M)==1)
    b=reduction(mul(E12(k),a),M)
    l=-b[1][0]*pow(b[0][0],-1,M)%M
    b=reduction(mul(E21(l),b),M)
    h=-b[0][1]*pow(b[1][1],-1,M)%M
    b=reduction(mul(E12(h),b),M)
    u=b[0][0]
    v=pow(u,-1,M)
    assert b==((u,0),(0,v))
    out=((1,0),(0,1))
    for factor in (E12(-k),E21(-l),E12(-h),E12(u),E21(-v),E12(u),
                   ((0,-1),(1,0))):
        out=mul(out,factor)
    assert det(out)==1 and reduction(out,M)==reduction(a,M)
    assert max(abs(x) for row in out for x in row)<=(2*M+2)**6
    return out

def lift_and_count():
    n=count=0
    for ms in ((4,3),(8,9),(2,3,5),(4,5,7)):
        M=prod(ms)
        for seed in range(101):
            q={}
            for m in ms:
                q[m]=reduction(mul(mul(E12(seed+1),E21(m+seed*seed)),
                                   E12(seed**3+3)),m)
            a=tuple(tuple(sum(q[m][i][j]*(M//m)*pow(M//m,-1,m)
                               for m in ms)%M for j in range(2)) for i in range(2))
            out=lift(a,M)
            assert all(reduction(out,m)==q[m] for m in ms)
            n+=1
    for p,k in product((2,3,5),range(1,4)):
        q=p**k
        rows=[(a,b) for a,b in product(range(q),repeat=2) if a%p or b%p]
        norm=lambda a,b: ((1,b*pow(a,-1,q)%q) if a%p
                          else (a*pow(b,-1,q)%q,1))
        assert len({norm(*u) for u in rows})==q+q//p
        for j,(a,b) in enumerate(rows):
            c,d=rows[(271*j+127)%len(rows)]
            assert ((a*d-b*c)%q==0)==(norm(a,b)==norm(c,d))
            count+=1
    return n,count

if __name__=="__main__":
    print("two-slot exact residue tests:",pair_congruences())
    print("strict mixed-window and general partition comparisons:",mixed())
    print("exact short/long optimizer power controls:",optimizer_bounds())
    print("conormal division model checks:",conormal_sufficiency())
    print(f"common integral flag lifts and wedge/count tests: {lift_and_count()}")
