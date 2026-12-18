#!/usr/bin/env python3
"""Exact finite checks for the ninth mark and the alternate four-mark extension."""
from pathlib import Path
from collections import Counter
from itertools import product, permutations, chain, combinations
import runpy
import sympy as S
ctx=runpy.run_path(Path(__file__).with_name("check_invariant_nonlinear_word_scores.py"))
old,W,tab,entropy,todo,prime=[ctx[k] for k in ('old','W','tab','entropy','todo','prime')]
p,h0=S.symbols('p h0')
h1=2+S.Rational(3,2)*p
h3=h0-(1-p)/2
# Exact positivity/entropy upper bounds used by the constructions.
assert 2**79<3**50<2**80 and 2**232<5**100<2**233
a0=(h0/4,h0/4); a1=(1,h1/2-1); a2=a1[::-1]; a3=(h3/2,0); a4=a3[::-1]
Pcodes=['0123400050006000','0000123452346234','0123044405550666','0111200030004000','0123400040004000']
R=[tuple(int(c,16) for c in k) for k in Pcodes]
alpha=[a0,a1,a2,a3,a4]; hs=[h0,h1,h1,h3,h3]
assert all(a in todo for a in R)
def es(P):
    h=entropy(P); assert not any(h[3:])
    return S.expand(h[0]+S.Rational(h[1])*S.Rational(8,3)*(1-p)
                    +S.Rational(h[2])*S.Rational(8,5)*(S.Rational(27,8)-h0))
assert all(S.expand(es(r)-h)==0 for r,h in zip(R,hs))
assert all(r not in {x[1] for x in old} for r in R)
assert len({tuple(sorted(Counter(r).values())) for r in [R[0],R[1],R[3]]})==3
assert {tuple(sorted(Counter(r).values())) for r in R}.isdisjoint(
       {tuple(sorted(Counter(r).values())) for _,r,v in old})

# All true active arcs preserve g, and g is centered and orthogonal to the
# four actual bits across the equiprobable physical sixteen-word alphabet.
g=((3,0,0),(0,-2,1),(0,1,1))
gv=[g[int((a+b+2)/2)][int((c+d+2)/2)] for a,b,c,d in W]
assert sum(gv)==0 and sum(t*t for t in gv)==30
assert all(sum(gv[i]*W[i][j] for i in range(16))==0 for j in range(4))
for k in range(4):
    paired=k^1
    for i,w in enumerate(W):
        far=tuple(w[j] for j in range(4) if j not in (k,paired))
        if w[k]==-1 and w[paired]==1 and far[0]==far[1]:
            q=list(w);q[k]=1
            assert gv[i]==gv[W.index(tuple(q))]
for e in combinations(range(4),2):
    # Existing six Walsh signs: selected degree-two modes vanish against
    # constants and every old degree-one fill.
    for pair in ((0,1),(5,1),(0,4),(5,4)):
        assert sum(z[pair[0]]*z[pair[1]]*z[list(combinations(range(4),2)).index(e)]
                   for z in product((-1,1),repeat=6))==0
modes=[(0,1),(5,1),(0,4),(5,4)]
for x,y in product(modes,repeat=2):
    assert sum(z[x[0]]*z[x[1]]*z[y[0]]*z[y[1]] for z in product((-1,1),repeat=6))==64*int(x==y)

def signature(P,Q):
    # Permute equal-sized nonsingleton rows exactly. After their positions
    # are fixed, singleton rows can be forgotten into counts in each column
    # (their distinct one-entry supports place no further constraint).
    C=tab(P,Q); counts=Counter(P)
    groups=[[i for i,n in counts.items() if n==j] for j in sorted(set(counts.values())-{1})]
    return min(tuple(sorted(tuple(c[j] for j in chain.from_iterable(lst))
                            +(sum(c[j] for j,n in counts.items() if n==1),) for c in C))
               for lst in product(*(permutations(G) for G in groups)))
def relations(P,Q):
    C=tab(P,Q); D=list(zip(*C))
    return (all(sum(x>0 for x in c)==1 for c in C),
            all(sum(x>0 for x in c)==1 for c in D),
            all(16*x==Counter(P)[i]*sum(col) for col in C for i,x in enumerate(col)))

class_counts=[]; total=0;modes_old=dict()
for r,(a,b),hr in zip(R,alpha,hs):
    cl={}; comp=[]
    for name,q,v in old:
        c0=S.expand(a*(v[0]+p*v[2])+b*(v[1]+p*v[3]))
        k=signature(r,q)
        assert S.expand(cl.setdefault(k,c0)-c0)==0,(r,name,cl[k],c0)
        rf,qf,ind=relations(r,q); assert not ind
        if rf:assert S.expand(c0-hr)==0,(r,name,'fine')
        if qf:assert S.expand(c0-es(q))==0,(r,name,'coarse')
        if rf or qf:comp.append(name)
        total+=int(rf)+int(qf)
    class_counts.append(len(cl)); print("new/old classes",len(cl),"comparables",comp)
assert class_counts==[35,68,68,68,68]

def mm(R,Rp):
    return tuple(sorted(Counter(R).values())), tuple(sorted(Counter(Rp).values()))
for case in ((0,1,2),(1,2,3,4)):
    cl={}
    for i,j in combinations(case,2):
        a,b=mm(R[i],R[j])
        key=(a,b,signature(R[i],R[j]))
        rev=(b,a,signature(R[j],R[i]))
        k=min(key,rev)
        z=S.expand(2*sum(x*y for x,y in zip(alpha[i],alpha[j])))
        f,g0,ind=relations(R[i],R[j])
        assert not(f or g0 or ind)
        assert S.expand(cl.setdefault(k,z)-z)==0
    print("compatible mixed catalogue",case,"new/new classes",len(cl))
print("1200 new/old table checks with",total,"comparable occurrences; exact Walsh invariance")
