#!/usr/bin/env python3
"""Independent reservoir enumeration and exact eight whole-chart obstructions."""
from pathlib import Path
from itertools import product, permutations, combinations
import runpy
import sympy as S
Q=runpy.run_path(Path(__file__).with_name('check_two_reservoir_old_gate.py'))
L,J,W=map(Q.get,('L','J','W'))
CAND=Q['CAND']; h,lg,pt,add,sub,mul,es,sz=map(Q.get,('gate','lg','pt','add','sub','mul','es','sz'))
p=Q['p'];strict=Q['strict']
pair=Q['canon_pair'];rel=J['relations']
P={k:tuple(int(c,16)for c in k)for k in CAND}
T,R7,U4,U5,U6,X=L['T'],L['R7'],L['A4'],L['A5'],L['A6'],J['R']

# Independent completeness test: enumerate arbitrary fiber subsets and
# independently close single fibers under the stabilizer's two generators.
sA=tuple(W.index((w[0],w[0]*w[1],w[2],w[3]))for w in W)
sB=tuple(W.index((w[0],w[1],w[3],w[2]))for w in W)
cB=tuple(W.index((w[0],w[1],w[3],w[2]*w[3]))for w in W)
def image(F,g):return sum(1<<g[i]for i in range(16)if F>>i&1)
def aspart(F=0,G=0):return J['canon'](-1 if F>>i&1 else (-2 if G>>i&1 else i) for i in range(16))
fixed=[];swap=[]
for F in range(1<<16):
    if F.bit_count()<2:continue
    V={F,image(F,sA),image(F,sB),image(F,cB)}
    if len(V)==1:fixed.append(F);continue
    if len(V)!=2:continue
    G=next(g for g in V if g!=F)
    if F<G and not F&G and all(image(G,a) in V for a in (sA,sB,cB)):
        swap.append((F,G))
alt={aspart(),*(aspart(F)for F in fixed),*(aspart(F,G) for F,G in combinations(fixed,2)if not F&G),
     *(aspart(F,G) for F,G in swap)}
assert len(fixed)==61 and len(swap)==3
assert alt==set(Q['gen']()) and len(alt)==305
assert {aspart(),*(aspart(F)for F in fixed)}==set(Q['gen'](True))

def lookup(tag):return next(R for k,R,_ in J['old']if k==tag)
def alias(k,A,B):
    assert pair(P[k],lookup(A))==pair(P[k],lookup(B))
def cmp(k,A,a,b):
    if isinstance(A,tuple) and isinstance(A[0],str):A=lookup(A)
    assert rel(P[k],A)==(a,b,False)
def positive(I):assert I[0]>0,I
def less(A,B):positive(sub(B,A))
def half(A):return mul(pt(S.Rational(1,2)),A)
def sq(A):return mul(A,A)
def residual(H,x,y):return sub(H,mul(pt(2),add(sq(x),sq(y))))
def symres(H):return sub(H,mul(pt(S.Rational(1,4)),sq(H)))
def cauchy(H,x,y,V):
    # Old H_V/4 center times J always. Word covariance is H H_V/4.
    delta=sub(es(sz(P[k])) if comp_first else es(sz(V)),mul(pt(S.Rational(1,4)),mul(H,es(sz(V)))))
    positive(delta)
    less(mul(residual(H,x,y),symres(es(sz(V)))),sq(delta))
key=iter(CAND)
k=next(key);R=P[k]
# Equal bit aliases pin x=y=H_T/4.
alias(k,('J',(0,)),('J',(2,)))
for i in range(1,6):assert pair(R,R7[i])==pair(T[0],R7[1])
cmp(k,R7[0],True,False)
# Old T--R7 is orthogonal across its actual private supports and fill modes.
# Opposite arm forces the R7 antisymmetric fill correlation zero; then a
# different same-arm ray forces its private amplitude overlap zero.
less(es(sz(R7[0])),pt(4))
for k,raw,which in ((next(key),('U',2,3,1,1,(0,1)),0),
                    (next(key),('U',0,1,1,-1,(2,3)),1)):
    cmp(k,raw,True,False)
    cmp(k,R7[0],True,False)
    # First coarser row is 2x+2p y=H or 2p x+2y=H.
    positive(sub(pt(1),p))
    H=es(sz(P[k])); x,y=(half(H),pt(0)) if which==0 else (pt(0),half(H))
    comp_first=True;cauchy(H,x,y,R7[0])

for k,op in ((CAND[3],-1),(CAND[5],1)):
    alias(k,('U',2,3,1,1,()),('U',1,2,op,1,()))
    assert pair(P[k],lookup(('J',(0,))))==pair(U5[0],lookup(('J',(0,))))
    positive(p);less(es(sz(P[k])),pt(4))

k=CAND[4]
# Repeat the eighth-candidate witness independently.
alias(k,('C',2,0,1,()),('C',2,3,1,()))
assert pair(P[k],L['Z'][0])==pair(U6[0],L['Y'][0])
assert sz(P[k])==sz(U6[0])
cmp(k,T[0],False,True)
less(es(sz(P[k])),pt(4))

k=CAND[6];R=P[k]
cmp(k,('U',0,1,1,-1,()),False,True)
cmp(k,T[0],False,True)
# Comparable old quarter has value 2p x=2p.
positive(p);H=es(sz(R));x,y=pt(1),sub(half(H),pt(1))
comp_first=False;cauchy(H,x,y,T[0])

k=CAND[7];R=P[k]
cmp(k,('J',(0,)),False,True);cmp(k,X[0],False,True)
positive(sub(es(sz(X[0])),pt(1)))
less(sub(half(es(sz(R))),pt(1)),pt(1))
print('independent arbitrary-fiber completeness: 305, including exactly three exchanged-reservoir partitions')
print('eight full 292 exclusions: exact physical table/relations plus rational strict inequalities')
