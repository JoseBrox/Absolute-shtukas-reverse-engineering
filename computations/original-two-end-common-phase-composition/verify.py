#!/usr/bin/env python3
"""AK exact finite support/weighted quotient controls (not canonical Gaussian evaluation)."""
from fractions import Fraction as Q
from itertools import product
from math import floor
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form

def ord3(x):
    if not x:return 10**6
    x=Q(x);n=abs(x.numerator);d=x.denominator;v=0
    while n%3==0:n//=3;v+=1
    while d%3==0:d//=3;v-=1
    return v
def tensor(a,b):return tuple(x*y for x in a for y in b)
def e(i,n):return tuple(int(i==j) for j in range(n))
def idx(cols):
    M=Matrix.hstack(*map(Matrix,cols)); H=hermite_normal_form(M)
    return ord3(H.det())
def pmul(n,c):return tuple(3**n*x for x in c)

# Left old strict inverse and full-unit containment on finite genuine-graph controls.
E=tuple(e(i,4) for i in range(4))
F1=E;F2=E[::-1];A=Q(1);V=Q(1,2)
checks=repairs=negative=0
for k,T,x,y in product((-1,0,1,3),(6,8,16,24),(-Q(1,64),Q(1,64),Q(1,32),Q(3,32)),(Q(1,65),Q(1,64),Q(1,32))):
    F3=((1,0,k,1),(0,1,1,0),E[2],E[0])
    for F,G in ((F1,F2),(F1,F3),(F2,F3)):
        for j in range(5):assert abs(Matrix((F[:j]+G[:4-j])).det())==1
    vals=(A+y,V-x,-V+x,-A-y)
    old=tuple(s+t for t in (A,-A,-V,V) for s in vals)
    def cols(q):
        return tuple(tensor(col,v) for col,phys in (((1,0),F1),((0,1),F2),((1,1),F3),((1,q),F1)) for v in phys)
    Bq,Bu=cols(3),cols(1)
    tags=tuple(j for j,t in enumerate(old) if t>=0)
    assert len(tags)==8
    Fq=Matrix.hstack(*(Matrix(Bq[j]) for j in tags))
    assert ord3(Fq.det())==sum(j//4==3 for j in tags)
    inv=Fq.inv()
    C=[inv*Matrix(v) for v in Bq]
    bounds=sorted({Q(0),Q(1),*((-T*h)%1 for h in old)})
    for a,b in zip(bounds,bounds[1:]):
        z=(a+b)/2; heights=tuple(floor(T*h+z) for h in old)
        H=max(heights)
        assert idx([pmul(H-heights[j],Bu[j]) for j in tags])==idx(
            [pmul(H-heights[j],col) for j,col in enumerate(Bu)])
        seen=False
        negative+=any(old[m]<0 and m//4==3 and heights[m]==0 for m in range(16))
        for j,c in enumerate(C):
            for i,v in enumerate(c):
                f=tags[i]; deg=ord3(v)+heights[f]-heights[j]
                assert deg>=-1
                if deg<0:
                    assert f//4==3 and 0<=old[f]<=Q(1,T) and heights[f]==0
                    seen=True
        repairs+=seen;checks+=1
assert repairs and negative
print(checks,'held common phases of exact old pivot pullback;',repairs,'positive-strip repairs;',negative,'phases with physical-negative old level-zero tag4 inputs')

# One marked support projector, with arbitrary right support line not adapted to old right scores.
checks=hits=0
for a0,a1,b0,b1,c,j in product((0,1,3),(0,1,3),(0,1,3),(0,1,3),(1,3,9),(0,1)):
    H=2; aa=(a0,a1);bb=(b0,b1)
    L=[pmul(H+aa[i]+bb[k],e(2*i+k,4)) for i in range(2) for k in range(2)]
    right=[]
    for k in range(2):
        v=max(aa[0]+bb[k],aa[1]+bb[k]-ord3(c))
        right.append(pmul(v,tensor((1,c),e(k,2))))
    left=[pmul(aa[i]+bb[j],e(2*i+j,4)) for i in range(2)]
    base=idx(L); R=idx(L+right); QL=idx(L+left); Both=idx(L+right+left)
    overlap=base-R-QL+Both
    assert 0<=overlap<=H
    hits+=overlap>0;checks+=1
print(checks,'filtered pure-support quotient checks;',hits,'nontrivial overlaps bounded by the product support')

# Purely finite warning: disjoint source axes alone say nothing without a preserved projector.
# p=e0⊗f1; q=e1⊗f0; images of p and q agree up to sign mod L.
p,q=e(1,4),e(2,4)
L=[e(0,4),tuple(x+y for x,y in zip(p,q)),pmul(1,q),e(3,4)]
assert idx(L)==1 and idx(L+[p])==idx(L+[q])==idx(L+[p,q])==0
Pproj=lambda v:(v[0],0,v[2],0) # project to original second-factor f0
assert all(idx(L+[Pproj(v)])==1 for v in (L[0],L[2],L[3]))
assert idx(L+[Pproj(L[1])])==0
print('disjoint-source warning: one common extra digit when the proposed projector fails')
