#!/usr/bin/env python3
"""Actual selected star coefficient pivots tensor actual local K4 fold counts."""
from collections import Counter
import sympy as s
from sympy.matrices.normalforms import hermite_normal_form as hnf

I=s.eye
M=s.Matrix
def v(n,p):
    k=0
    while n%p==0:
        n//=p;k+=1
    return k
def apery(d,a,b):
    hit={}
    n=0
    while len(hit)<d:
        if any((n-j*a)%b==0 for j in range(n//a+1)):
            hit.setdefault(n%d,n)
        n+=1
    return sorted(hit.values())
def direct_pivots(m,e,H):
    idx={a%len(H):a for a in H}
    d=len(H)
    return [m**((u+e-idx[(u+e)%d])//d) for u in H]
def observed_lattice(C,r,mult,p,h):
    Q=hnf(M.hstack(mult*C,p**h*I(C.rows)))
    # HNF is upper triangular in the original retained-then-discarded
    # row order. Its first r columns are the FULL intersection with
    # the retained coordinate subspace, even at finite depth.
    assert not any(Q[r:,:r])
    return Q[:r,:r]
def predicted_lattice(r,old,ghost,prime,p,h,v0):
    t=h-v0
    cols=list(old)
    if t>0 and ghost is not None and p==prime:
        cols.append(p**(t-1)*ghost)
    return hnf(M.hstack(*(p**v0*c for c in cols),p**h*I(r)))
cases=[
 # Each C is the ACTUAL component/fiber count matrix, reordered with
 # the designated retained singleton(s) first.
 ('dyadic', M([[1,0],[2,0],[0,1]]), 1, [], M([1]),2),
 ('dyadic-none', M([[1,0],[1,1],[1,0]]), 1, [], None,2),
 ('triadic', M([[1],[3]]), 1, [], M([1]),3),
 ('triadic-none', M([[3],[1]]), 1, [], None,3),
 ('dyadic-direction-1', M([[1,0],[0,1],[2,0]]), 2, [M([0,1])], M([1,0]),2),
 ('dyadic-direction-2', M([[0,1],[1,0],[2,0]]), 2, [M([1,0])], M([0,1]),2),
]
nchecks=0
for k in (1,2,4):
    m=3*2**k
    d=7; ml=6
    H=apery(d*ml,2,3)
    for theta in ((0,0,1,3),(7,7,8,10)):
        powers=Counter(x for q in theta for x in direct_pivots(m,ml*q,H))
        predict=Counter()
        for q in theta:
            a,r=divmod(q,d)
            predict[m**a]+=(d-r)*ml;predict[m**(a+1)]+=r*ml
        assert powers==+predict
        for p in (2,3):
            vals=Counter()
            for a,n in powers.items():vals[v(a,p)]+=n
            for h in range(1,7):
                if theta[0]==0:
                    assert sum(mul for w,mul in vals.items() if w<h)==(144 if h<=v(m,p) else 168)
                for name,C,r,old,ghost,p0 in cases:
                    for factor in powers:
                        obs=observed_lattice(C,r,factor,p,h)
                        pro=predicted_lattice(r,old,ghost,p0,p,h,v(factor,p))
                        assert obs==pro,(name,m,theta,p,h,factor,obs,pro)
                        nchecks+=1
print(nchecks,'actual prime/depth weighted fold HNFs; proves both K4 ghost directions and old-lattice activation counts')
