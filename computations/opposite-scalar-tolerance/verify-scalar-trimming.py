#!/usr/bin/env python3
"""Independent pointwise check of (4,9) trimming and ordinary intersections."""
from itertools import product
from math import gcd, lcm

def vp(n,p):
    assert n>0
    e=0
    while n%p==0:
        n//=p
        e+=1
    return e

def words(xs):
    n=len(xs)
    data=[]
    for signs in product((1,-1),repeat=n):
        score=sum(s*x for x,s in zip(xs,signs))
        k=signs.count(1)
        data.append((signs,score,4**k*9**(n-k)))
    return data

def ideal(cuts,threshold):
    D=0
    for _,score,d in cuts:
        if score>=threshold:
            D=gcd(D,d)
    return D

def ktrim(paid,money_twice):
    k=c=0
    for x in sorted(paid):
        if 2*(c+x)>money_twice: break
        c+=x
        k+=1
    return k

def formula(xs,threshold):
    W=sum(map(abs,xs))
    if W<threshold: return 0
    P=[x for x in xs if x>=0]
    Q=[-x for x in xs if x<0]
    k2, k3=ktrim(P,W-threshold),ktrim(Q,W-threshold)
    return 2**(2*(len(P)-k2))*3**(2*(len(Q)-k3))


def main():
    single=capped=joint=0
    for n in range(1,5):
        for xs in product((-3,-1,0,1,2),repeat=n):
            W=sum(map(abs,xs)); inputs=words(xs)
            for t in range(-W-1,W+2):
                d=ideal(inputs,t)
                assert d==formula(xs,t)
                single+=1
                if d and vp(d,2)+vp(d,3)<2*n:
                    assert all(z!=d for _,y,z in inputs if y>=t)
                for p,h in product((2,3),range(2*n+2)):
                    expected=h if d==0 else min(h,vp(d,p))
                    assert vp(gcd(d,p**h),p)==expected
                    capped+=1

    bad_common=0
    for n in range(1,5):
        for base in product((-4,-2,0,2,4),repeat=n):
            xp=tuple(x+1 for x in base)
            xm=tuple(x-1 for x in base)
            plus,minus=words(xp),words(xm)
            W=max(sum(map(abs,xp)),sum(map(abs,xm)))
            for t in range(-W-1,W+2):
                dp,dm=ideal(plus,t),ideal(minus,t)
                assert dp==formula(xp,t) and dm==formula(xm,t)
                d=lcm(dp,dm)
                common=[z for (u,y,z),(v,w,r) in zip(plus,minus)
                        if y>=t and w>=t and (u,z)==(v,r)]
                if dp and dm:
                    assert all(vp(d,p)==max(vp(dp,p),vp(dm,p)) for p in (2,3))
                    assert all(z%d==0 for z in common)
                    if d and not common: bad_common+=1
                else:
                    assert d==0 and not common
                joint+=1

    n=5
    plus,minus=words((1,)*n),words((-1,)*n)
    assert ideal(plus,n)==4**n and ideal(minus,n)==9**n
    assert lcm(ideal(plus,n),ideal(minus,n))==36**n
    assert not any(y>=n and w>=n for (_,y,_),(_,w,_) in zip(plus,minus))
    print(f"{single} exact trim/gcd cases; {capped} ordinary capped checks")
    print(f"{joint} crossed threshold cases; {bad_common} nonzero meets without a common word")


if __name__ == "__main__":
    main()
