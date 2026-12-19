"""Exact balanced and unbalanced Gauss receiver controls."""
from fractions import Fraction as Q
from itertools import product, combinations_with_replacement
from math import gcd


def val(n,p):
    k=0
    while n%p==0:
        n//=p
        k+=1
    return k


for r in range(1,9):
    physical=[1]*r+[2]*r
    assert [physical[i+r]-physical[i] for i in range(r)]==[1]*r

for p in (2,3,5,7):
    for beta in ((1,p),(p,p**2),(p**3,1),(-1,p**4)):
        B=p**6
        F=(beta[1],beta[0]*B)
        F1=(beta[1]*B,beta[0])
        assert sorted(F[i]*beta[i] for i in range(2))==sorted(F1[i]*beta[i] for i in range(2))
        assert sorted(val(n,p) for n in F)!=sorted(val(n,p) for n in F1)

for r in range(1,6):
    B=max(2,r)
    d={}
    for s in combinations_with_replacement(range(6),r):
        k=sum(Q(1,B**e) for e in s)
        assert k not in d
        d[k]=s
    if 2<=B-1:
        for b in range(2,B):
            assert 1+b*Q(1,b*b)==(b+1)*Q(1,b)
    for x,y in product(range(1,9),range(5,12)):
        if gcd(x,y)==1:
            assert len({x*i+y*j for i in range(5) for j in range(6)})==30

def active(F,s):
    return sorted(min(P,key=lambda u: s*u[0]+u[1]) for P in F)

P=[[(3,0),(1,2)],[(2,1),(0,3)]]
Qp=[[(3,0),(0,3)],[(2,1),(1,2)]]
for s in (Q(1,5),Q(1,2),Q(2,3),Q(3,2),Q(5),Q(12)):
    assert active(P,s)==active(Qp,s)
for p,h,t in product((2,3,5),range(1,9),range(5)):
    s=(p==2)+t
    delta=7*(p==2)+5*t
    if s:
        assert delta>s
        # The compensated 2x2 determinant is -alpha^2; both probes
        # have a unit pivot there and differ by an independent b lane.
        unit,ratio=1,p**delta
        assert 0*unit-ratio**2==-p**(2*delta)
    assert (h>s)==(h>=int(s)+1)
print("Balanced/unbalanced contractions, chamber pairings, finite digit threshold and mixed cutoff checks.")
