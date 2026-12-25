#!/usr/bin/env python3
"""Finite controls for the relative staircase lemma, not models of native W."""
from itertools import product
from math import gcd
from random import Random

def adm(cols, n, p, m):
    # Independent principal ideal row/column elimination over Z/p^h.
    k=len(cols)
    rows=[[c[i]%m for c in cols]+[int(i==j) for j in range(n)] for i in range(n)]
    divs=[m]*n
    for t in range(min(n,k)):
        g,i,j=min((gcd(m,rows[i][j]),i,j) for i in range(t,n) for j in range(t,k))
        if g==m:break
        rows[t],rows[i]=rows[i],rows[t]
        for r in rows:r[t],r[j]=r[j],r[t]
        rr=rows[t]; u=pow(rr[t]//g,-1,m//g); rr[:]=[(a*u)%m for a in rr]
        assert rr[t]==g
        for i in range(t+1,n):
            r=rows[i]; assert not r[t]%g; z=r[t]//g
            if z:r[:]=[(a-z*b)%m for a,b in zip(r,rr)]
        for j in range(t+1,k):assert not rr[j]%g;rr[j]=0
        divs[t]=g
    cond=[(r[k:],g) for r,g in zip(rows,divs) if g>1]
    return lambda v:all(sum(a*b for a,b in zip(c,v))%g==0 for c,g in cond)

# Both synthetic sides use the same increasing flag P and primitive terminal
# suffix Q. Every terminal basis element has its original late unit coordinate
# and an integral earlier shear. Right output is on beta, not on internal J.
def setup(t,right,doubles):
    ds=[2,3,5,7,11,13,17,19][:t-2]
    p_early=3*t+5
    a=list(range(t))
    b=[2*t+2+i for i in range(t)]
    # beta lies on the right, beyond D_n=(a_n,t+1].
    beta=[t+1+i for i in range(t-2)]
    lower0=p_early+2
    f=[lower0+3*i for i in range(t)]
    top=f[-1]+4*t+4
    e=[top+t-1-i for i in range(t)]
    n=e[0]+1
    cols=[[int(i==j) for i in range(n)] for j in range(n)]
    for h,v in enumerate(ds,1):
        alpha=f[h]-1; bb=f[h]+1
        cols[alpha][h]=1              # paid comparator uses unit lower sender
        cols[bb][h]=v                 # old i sees only this bigger coefficient
        if right:
            tail=f[-1]+h
            cols[tail][h]=1
            cols[tail][beta[h-1]]=1     # exact common last-carrier anchor
        if doubles:
            tail=f[-1]+t+h
            cols[tail][h]=2*v          # independent successor witness difference
    def head(i):return slice(a[i],b[i])
    def old(i):return cols[f[i]:e[i]]
    def cross():
        return cols[f[0]:e[-1]]
    def xvec(cs):
        x=[0]*n
        for h,xh in enumerate(cs,1):x[beta[h-1] if right else h]=xh
        return x
    return ds,n,head,old,cross,xvec

rng=Random(25107); gates=0; varied=0; relative=0
for t,right,doubles,p,h in product((3,4,5),(False,True),(False,True),(2,3,5,7),(1,2)):
    m=p**h
    ds,n,head,old,cross,xvec=setup(t,right,doubles)
    old_gate=[adm([c[head(i)] for c in old(i)],len(range(*head(i).indices(n))),p,m) for i in range(t)]
    H=slice(0,head(t-1).stop)
    cross_gate=adm([c[H] for c in cross()],len(range(*H.indices(n))),p,m)
    for k in range(24):
        cs=([int(i==k) for i in range(len(ds))] if k<len(ds) else [rng.randrange(m) for _ in ds])
        x=xvec(cs)
        assert cross_gate(x[H])
        remain=True
        for i in reversed(range(t)):
            # i=0 and i=t-1 always pass; intermediate test i is exactly its
            # one new internal or outer row, since future rows have units.
            exp=not (1<=i<t-1) or cs[i-1]%gcd(m,ds[i-1])==0
            assert old_gate[i](x[head(i)])==exp
            gates+=1
            if remain and 1<=i<t-1:
                if right:
                    # The true next witness carries every beta using the
                    # narrow z_tail; remove later rows with available units
                    # or the already-passed immediate larger test p_i row.
                    d=-cs[i-1]
                else:d=cs[i-1]
                g=gcd(m,ds[i-1])
                assert (d%g==0)==exp
                if doubles:
                    assert (d+2*ds[i-1]*rng.randrange(m))%g==d%g
                    varied+=1
                relative+=1
            remain=remain and exp
        assert remain==all(c%gcd(m,d)==0 for c,d in zip(cs,ds))
print('Full-head finite gates:',gates,'; eligible relative steps:',relative,'; shifted successor classes:',varied)

# Ordinary sections of these fixtures are explicitly diagonal: true old
# coordinates have integer coefficient in d_i Z, with unit comparator. This
# is not an inference that all ordinary intersections reduce freshly in W.
caps=0; strict=0
for q in range(1,161):
    for d in range(1,q+1):
        if q%d:continue
        C=set(range(0,q,d))
        for p,h in product((2,3,5,7),(1,2,3)):
            m=p**h
            K={u for u in C if (m*u)%q==0}
            image={(m*u)%q for u in C}
            assert len(C)==len(K)*len(image)
            assert len(K)==gcd(q//d,m)<=gcd(q,m)
            strict+=len(K)<gcd(q,m);caps+=1
print('Finite conditional torsion cap identities:',caps,';',strict,'strict contractions.')
print('Scope: exact finite controls only; no native W weighted sum or native obstruction established.')
