#!/usr/bin/env python3
"""AX exact projected ordinary chart checks, no synthetic Gaussian realization."""
from fractions import Fraction as F
from itertools import product

orig=[(1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1)]
v=[a[:2] for a in orig]
assert v==[(1,2),(1,0),(1,1),(0,1),(1,0),(0,0)]
assert (orig[2][0]-orig[4][0],orig[2][1]-orig[4][1],orig[2][2]-orig[4][2])==(0,1,-2)
assert all([a[0] for a in ((1,0),(0,1),(1,1),(1,q))]==[1,0,1,1]
           for q in (2,3,7,2,3,7))

def slot(x,t):
    t1,t2,t3=t
    score=(x+t1,-x-t1,x+t2,-x-t2,x+t3)
    h=max((1,4),key=lambda j:score[j])
    l=max((2,3),key=lambda j:score[j])
    R=(score[h],score[l])
    assert R[0]>R[1] and v[h]==(1,0)
    assert abs(v[h][0]*v[l][1]-v[h][1]*v[l][0])==1
    assert (2*v[2][0]-v[h][0],2*v[2][1]-v[h][1])==v[0]
    for j in range(5):
        for e in range(2):
            assert not v[j][e] or R[e]>=score[j]
    return score,h,l,R

def entry(word,eps):
    z=1
    for j,e in zip(word,eps):
        z*=v[j][e]
    return z

settings=[(F(43,100),F(67,100),F(97,100)),
          (F(44,100),F(66,100),F(96,100))]
xs=[F(-2),F(-7,10),F(-67,100),F(-4,10),F(0),F(1)]
upper_checks=inverse_checks=0
for t in settings:
    for n in range(1,5):
        for k in range(len(xs)):
            slots=[slot(xs[(k+i)%len(xs)],t) for i in range(n)]
            rows=list(product(range(2),repeat=n))
            for w in product(range(5),repeat=n):
                grade=sum(s[0][j] for s,j in zip(slots,w))
                for eps in rows:
                    if entry(w,eps):
                        assert sum(s[3][e] for s,e in zip(slots,eps))>=grade
                        upper_checks+=1
            for eps in rows:
                # Coefficients and genuine original tags of the inverse image.
                # A low b2 branch uses b2 - high, not a renaming of b2 to e2.
                options=[]
                for s,e in zip(slots,eps):
                    h,l=s[1:3]
                    options.append([(1,h)] if e==0 else
                                   ([(1,l),(-1,h)] if l==2 else [(1,l)]))
                words=[]
                grade=sum(s[3][e] for s,e in zip(slots,eps))
                for signed in product(*options):
                    coeff=1
                    w=[]
                    for m,j in signed:
                        coeff*=m
                        w.append(j)
                    assert sum(s[0][j] for s,j in zip(slots,w))>=grade
                    words.append((coeff,w))
                for a in rows:
                    assert sum(c*entry(w,a) for c,w in words)==(a==eps)
                inverse_checks+=1
print(upper_checks,"ordinary tensor coefficient/grade upper controls")
print(inverse_checks,"exact unit canonical inverse lists using only admitted original words")

t=settings[0]
scores,h,l,R=slot(F(0),t)
assert l==2 and all(v[j]!=(0,1) for j in range(5) if scores[j]>=R[1])
assert v[l]==(1,1)
print("one-word canonical e2 lift fails on an actual plus-low type; integer subtraction works")

b=F(1,48000)
assert 12*b<F(1,500)
assert (F(1,3)-F(3,20))*F(13,50)-F(1,500)==F(137,3000)
assert F(137,3000)**2/2==F(18769,18000000)
assert 2*(F(1,2)-F(1,3))**2==F(1,18)
assert F(89,1500)**2/2==F(7921,4500000)
assert F(49,10000)-F(1,500)==F(29,10000)
print("exact common-section exponents and all-low obstruction margin")
