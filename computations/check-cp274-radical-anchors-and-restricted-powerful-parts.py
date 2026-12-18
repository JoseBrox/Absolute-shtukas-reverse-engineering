#!/usr/bin/env python3
"""Exact CP274 slice/deletion, powerful normalization, and global-anchor controls."""

from fractions import Fraction as F
from itertools import product
from math import factorial, isqrt, lcm, prod


def vp(n,p):
    assert n>0
    a=0
    while n%p==0:
        a+=1
        n//=p
    return a


def primes(c):
    return [p for p in range(2,c+1) if all(p%d for d in range(2,isqrt(p)+1))]


def powerful(n):
    return prod(p**r for p in primes(isqrt(n)) if (r:=vp(n,p))>=2)


def S(values):
    return prod(map(powerful,values))


words=tuple(range(16))
slices={a:tuple(w for w in words if all(x<0 or ((w>>i)&1)==x for i,x in enumerate(a)))
        for a in product((-1,0,1),repeat=4)}


def rep(x,J,e,p):
    pivot=min(J,key=lambda i:(-e[i],i))
    return {i:(x.get(i,0)-x.get(pivot,0))%(p**e[i]) for i in J}


def section(x,J,I,e,p):
    a=rep(x,J,e,p)
    return rep(a,I,e,p)


def slice_checks(n=48):
    values=tuple(n+i+1 for i in words)
    checked=cosets=0
    for p in (2,3,5,7,37):
        v=tuple(vp(x,p) for x in values)
        for cut in range(1,max(v)+2):
            e=tuple(min(cut,a) for a in v)
            for I in slices.values():
                word_set=set(I)
                nested=[J for J in slices.values() if set(J)<=word_set]
                M=max(e[i] for i in I)
                qI=p**(sum(e[i] for i in I)-M)
                if prod(p**e[i] for i in I)<=128:
                    x=[dict(zip(I,pt)) for pt in product(*(range(p**e[i]) for i in I))]
                    classes={tuple(rep(pt,I,e,p).values()) for pt in x}
                    assert len(classes)==qI
                    cosets+=1
                for J in nested:
                    d=[i for i in I if i not in J]
                    m=max(e[i] for i in J)
                    md=max((e[i] for i in d),default=0)
                    qJ=p**(sum(e[i] for i in J)-m)
                    length=sum(e[i] for i in d)-max(0,md-m)
                    assert qI==p**length*qJ
                    if d:
                        t=max(d,key=lambda i:e[i])
                        assert length==sum(e[i] for i in d if i!=t)+min(md,m)
                    for i in J:
                        base={i:1}
                        assert rep(section(base,J,I,e,p),J,e,p)==rep(base,J,e,p)
                    # A section on each basis generator composes exactly, with the
                    # same least index tie rule on all nested physical slices.
                    for K in nested:
                        if set(K)<=set(J):
                            for r in K:
                                assert section(section({r:1},K,J,e,p),J,I,e,p)==section({r:1},K,I,e,p)
                    checked+=1
    for I in slices.values():
        LI=lcm(*(values[i] for i in I))
        for J in slices.values():
            if set(J)<=set(I):
                LJ=lcm(*(values[j] for j in J))
                dropped=prod(values[i] for i in I if i not in J)
                assert LI%LJ==0 and F(dropped,factorial(15))<=LI//LJ<=dropped
    return checked,cosets


def ordinary_cases():
    n=48
    I=tuple(n+1+w for w in words)
    even=tuple(n+1+w for w in words if w&1)
    four=tuple(n+1+w for w in words if w&3==3)
    low=I[:8]
    def ledger(x):
        orders=[vp(v,2) for v in x]
        return max(orders),sum(orders)-max(orders),sum(e for e in orders if e>=2)
    exact=[ledger(x) for x in (I,low,even,four)]
    assert exact==[(6,11,13),(3,4,5),(6,11,13),(6,7,13)]
    pos=tuple(n+1+w for w in words if (w&1)==((w>>1)&1))
    neg=tuple(n+1+w for w in words if (w&1)!=((w>>1)&1))
    assert [ledger(x)[2] for x in (pos,neg)]==[13,0]
    assert max(I,key=lambda n:vp(n,2))==64 and max(I,key=lambda n:vp(n,3))==54
    assert vp(683+686,37)==2 and vp(684+687,37)==0
    assert all(x%37 for x in range(683,700))
    for m in range(1,81):
        assert S(2*(m+j) for j in range(1,9))==2**6*S(m+j for j in range(1,9))
        assert S(4*(m+j) for j in range(1,5))==2**9*S(m+j for j in range(1,5))
        assert S(2*(2*(m+j)) for j in range(1,5))==2**6*S(2*(m+j) for j in range(1,5))
    return exact


def slack(offsets,p):
    d=max(offsets)-min(offsets)
    H=3
    while p**H<=d:
        H+=1
    # All relevant counts by bucket, independently of the formula for the
    # simultaneous minimizing progression.
    counts=[]
    for h in range(1,H+1):
        q=p**h
        counts.append([sum((t+i)%q==0 for i in offsets) for t in range(q)])
    return min(2*max(0,counts[0][t%p]-1)+sum(counts[h-1][t%(p**h)] for h in range(3,H+1)) for t in range(p**H))


def further_constants():
    odd=tuple(range(1,17,2)); choices=0
    for I in slices.values():
        J=tuple(i+1 for i in I)
        f=[1]
        for i in J:
            y=[0]*(len(f)+1)
            for j,c in enumerate(f):
                y[j]+=i*c
                y[j+1]+=c
            f=y
        assert max(f)<=sum(f)==prod(i+1 for i in J)
        d=max(J)-min(J)
        D=prod(p**slack(J,p) for p in primes(d))
        # Exact valuations after choosing a test n: divisibility of the product slack.
        for n in (1,48,64,128):
            values=[n+i for i in J]
            P=prod(values)
            radical=prod(p for p in primes(max(values)) if P%p==0)
            assert P*P%(D*S(values)*radical**2)==0
            choices+=1
    for p in (3,5,7):
        assert slack(odd,p)==slack(tuple(range(1,9)),p)
    assert slack(odd,2)==0
    assert prod(i+2 for i in odd)==prod(range(3,18,2))
    return choices


def spectator_diagonals():
    checks=0
    for p in (2,3):
        for A in (1,2,3):
            q=p**A
            for s in (1,2,4):
                common={(t,)*s for t in range(q)}
                if q**s<=5000:
                    independent=set(product(range(q),repeat=s))
                    assert len(independent)//len(common)==q**(s-1)
                assert any((s*c)%q==1 for c in range(q))==(s%p!=0)
                checks+=1
    return checks


if __name__=='__main__':
    print('literal/nested slice checks and enumerated cosets:',slice_checks(),'; actual ledgers:',ordinary_cases(),
          '; exact Further slack controls:',further_constants(),'; copied-diagonal controls:',spectator_diagonals())
