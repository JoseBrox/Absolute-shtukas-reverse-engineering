#!/usr/bin/env python3
"""Replay the literal suffix routes and the 3-local marked incidence tests."""
from fractions import Fraction as Q
from itertools import combinations

B=((1,0),(0,1),(1,1),(1,2))
weights=((2,2,2,1),(2,0,2,0),(0,2,2,0),(0,0,2,1))
def det(a,b):
    return a[0]*b[1]-a[1]*b[0]
assert [det(B[i],B[j]) for i,j in combinations(range(4),2)]==[1,1,2,-1,-1,1]
def rank(active):
    if not active: return 0
    return 1+int(any(det(B[i],B[j]) for i,j in combinations(active,2)))
def mask(n,condition):
    return sum(1<<(4*m+i) for m in range(n) for i in range(4) if condition(i))
def sign(mode,w):
    return (-1)**((mode&w).bit_count())
for n in (1,2):
    d=2**n
    stock=range(d**4)
    rm=mask(n,lambda i:i==3)
    rfree=set()
    ranks=[]
    for level in (1,2):
        tags=[tuple(w&mask(n,lambda i:wt[i]>=level) for w in stock) for wt in weights]
        active=[]
        for mode in stock:
            inc=[]
            for j,label in enumerate(tags):
                seen={}
                for w,q in enumerate(label):
                    v=sign(mode,w)
                    if q in seen and seen[q]!=v: break
                    seen[q]=v
                else:
                    inc.append(j)
            active.append(tuple(inc))
        ranks.append(sum(map(rank,active)))
        # Actual first-letter r and crossed x*r modes; x,r axes have masks 1,8.
        if level==1:
            assert active[8]==(0,3) and active[9]==(0,)
            rfree={s:act for s,act in enumerate(active) if not s&rm}
            for mode in stock:
                counts={}
                for w in stock:
                    q=w&~rm
                    counts[q]=counts.get(q,0)+sign(mode,w)
                assert all(Q(v,d)==(0 if mode&rm else sign(mode,q)) for q,v in counts.items())
        else:
            assert active[8]==active[9]==()
            assert all(active[i]==a for i,a in rfree.items())
            assert all(not a for i,a in enumerate(active) if i&rm)
    assert ranks==[d**4+d*(3*d-2),d**3+d*(2*d-1)]
    assert ranks[0]-ranks[1]==d*(d-1)*(d*d+1)
    print(f"literal suffix length {n}: routed ranks {ranks[0]}/{ranks[1]}, lost {ranks[0]-ranks[1]}")

def bit(i,k):
    return bool(i&(1<<k))
def raisebit(v,k,reverse=False):
    return tuple(v[i^(1<<k)] if bit(i,k)!=reverse else 0 for i in range(len(v)))
def add(*t):
    return tuple(map(sum,zip(*t)))
def sc(v,c):
    return tuple(c*x for x in v)
def U(v):
    return add(raisebit(v,0),raisebit(v,1),raisebit(raisebit(v,0),1))
def S(v):
    l,hi=v[:8],v[8:]
    left=add(raisebit(l,0),raisebit(raisebit(l,1),0,True))
    return left+add(U(l),U(hi),sc(left,-1))
def F(v):
    return add(S(v),raisebit(v,2),S(raisebit(v,2)))
def E(v):
    return tuple(Q(a+b,2) for a,b in zip(v[:8],v[8:]))
def Xi(v):
    f=E(v)
    m=[sum((-1)**((i^j).bit_count())*f[j] for j in range(8) if i&j==j) for i in range(8)]
    return m[2]-m[3]-m[6]+Q(m[5]+m[7],2)
def Rho(v):
    # Read r=0 and invert the old cyclic unit basis by adjacent differences.
    a3=v[3]-v[2]
    a3b=v[7]-v[6]-a3
    return Q(a3b-3*a3,4)
p=[(1,)*16]
for j in range(7):
    p.append(F(p[-1]))
a2b=raisebit(S(S(p[0])),2)
a3=S(S(S(p[0])))
a3b=raisebit(a3,2)
assert (Xi(a2b),Rho(a2b))==(1,0)
assert [Xi(w) for w in p]==[0,0,0,3,0,0,0,0]
assert [Rho(w) for w in p]==[0,0,0,0,1,0,0,0]
assert p[4]==sc(a3b,4) and E(a3)==E(a3b)==(0,)*8
assert E(a2b)==(0,)*7+(2,)
assert E(p[3])==(0,)*7+(6,)
for h in range(1,19):
    q=3**h
    vh=sc(p[3],3**(h-1))
    # A nonzero held old contribution is kept exactly during both perturbations.
    old=add(vh,sc(p[4],5)); assert Rho(old)==5
    assert Xi(old)/q==1
    assert not any(x%q for x in E(old))
    for k in range(7):
        den=3**(h+k)
        vector_only=add(old,sc(p[0],den))
        assert Rho(vector_only)==5 and Xi(vector_only)==Xi(old)
        off=add(E(vector_only),sc(E(old),-1))
        assert sc(off,Q(1,q))==(3**k,)*8
        for w,step in ((p[3],3**(k+1)),(a2b,3**k)):
            new=add(old,sc(w,den))
            assert all((x-y)%den==0 for x,y in zip(new,old))
            assert Rho(new)==5 and not any(x%q for x in E(new))
            assert (Xi(new)-Xi(old))/q==step
    # Every literal two-column basis reaches both independent target directions.
    for i,j in combinations(range(4),2):
        a,b=B[i]; c,d=B[j]
        inv=pow(det(B[i],B[j]),-1,q)
        for x,y in ((1,0),(0,1)):
            u,v=inv*(d*x-c*y)%q,inv*(a*y-b*x)%q
            assert ((a*u+c*v)%q,(b*u+d*v)%q)==(x,y)
for h in range(1,8):
    q=3**h
    assert [a for a in range(q) if all((a*x)%q==0 for x in E(p[3]))]==[0,3**(h-1),2*3**(h-1)]
print("actual head marks, fixed old tag, both sharp depth ambiguities: h=1..18 and k=0..6")
print("each two-column basis is an exact 3-local route; fresh and ordinary remain distinct")
