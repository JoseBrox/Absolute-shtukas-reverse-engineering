#!/usr/bin/env python3
"""Exact controls for projective folding of the capped many-term local term."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd

def v(a,p):
    assert a
    a=F(a)
    def v_int(c):
        k=0
        while c%p==0:c//=p;k+=1
        return k
    return v_int(a.numerator)-v_int(a.denominator)

def norm(vals):
    m=min(vals)
    return tuple(x-m for x in vals),m

def nondeg(x):
    return sum(x)==0 and all(sum(s) for j in range(1,len(x)) for s in combinations(x,j))

def x(u,q):
    return tuple(map(F,(1,F(-q*u*(1+u),1+q*u),u,F(-(1+u),1+q*u))))

count=0
for p in (2,3,5,7,11,13,17,19,23,29,31,37):
    q=5 if p==2 else 1+p
    e=v(q-1,p)
    for k in range(13):
        a=x(1 if not k else p**(e+k)-1,q)
        assert nondeg(a)
        marks,_=norm([v(z,p) for z in a])
        assert marks==(0,k,0,k)
        folded=(a[0]*a[1],a[2]*a[3])
        assert folded[0]/folded[1]==q
        b,m=norm([v(z,p) for z in folded])
        assert b==(0,0) and m==k and min(3,sum(marks))==min(3,sum(b)+2*m)
        count+=1

# Strip arbitrary rational scale before computing original or folded valuations;
# compare a two-stage pair-of-pairs merge with the direct four-way fold.
coarsen=0
for raw in product(range(-1,3),repeat=8):
    a,_=norm(raw)
    old=[sum(a[i:i+2]) for i in range(0,8,2)]
    obs,m=norm(old)
    newobs,shift=norm([sum(obs[i:i+2]) for i in range(0,4,2)])
    direct,b=norm([sum(a[i:i+4]) for i in range(0,8,4)])
    assert direct==newobs and b==2*m+shift
    B=21
    mstar=max(0,(B-sum(obs)+3)//4)
    assert min(B,sum(a))==min(B,sum(obs)+4*min(m,mstar))
    coarsen+=1

# Independently check the exact information cost: for each fixed observed
# sum, clipped baselines and cap values induce the same equivalence classes.
classes=0
for B,q,observed in product(range(1,21),range(1,6),range(25)):
    threshold=max(0,(B-observed+q-1)//q)
    decision={}
    for m in range(25):
        state=min(m,threshold)
        value=min(B,observed+q*m)
        assert decision.setdefault(state,value)==value
    assert len(set(decision.values()))==len(decision)==threshold+1
    classes+=1

# Verify exact global tail-change costs with sup of primitive covector over Q.
base=(-6,3,1,2)
assert nondeg(base)
old=base[1:];new=(-6,1,2)
zo=(-1,1,1);zn=(1,2,2)
assert sum(a*b for a,b in zip(old,zo))==sum(a*b for a,b in zip(new,zn))==0
assert all(sum(a*b for a,b in zip(new,z)) for z in product((-1,0,1),repeat=3) if any(z))
# Check general covector transport formula, exact inverse and sup-norm cost 2.
moves=0
for i,j in product(range(4),repeat=2):
    if i==j:continue
    for z in product(range(-2,3),repeat=3):
        if not any(z):continue
        row=dict(zip((k for k in range(4) if k!=i),z))
        target={k:(-row[j] if k==i else row[k]-row[j]) for k in range(4) if k!=j}
        back={k:(-target[i] if k==j else target[k]-target[i]) for k in range(4) if k!=i}
        assert row==back
        assert sum(row[k]*base[k] for k in row)==sum(target[k]*base[k] for k in target)
        assert max(map(abs,target.values()))<=2*max(map(abs,row.values()))
        assert gcd(*target.values())==gcd(*row.values())
        moves+=1

print(f"PASS: {count} actual rational prime/depth witnesses, {coarsen} exact capped coarsenings, {moves} covector transports with sharp least-height boundary.")
ram=0
for b,S,e,f in product(range(1,8),range(12),range(1,8),range(1,5)):
    drop=f*(e*min(b,S)-min(b,e*S))
    assert 0<=drop<=f*(e-1)*b
    assert (drop>0)==(e>1 and e*S>b)
    ram+=1
assert min(3,2)-F(min(3,4),2)==F(1,2)
print(f"PASS: {classes} exact readout partitions and {ram} finite-extension branch controls.")
