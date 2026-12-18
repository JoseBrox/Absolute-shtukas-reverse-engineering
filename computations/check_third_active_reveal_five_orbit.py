#!/usr/bin/env python3
"""Check the exchanged reveal-five orbit on the 262 existing marks."""
from pathlib import Path
import runpy
from collections import Counter
import sympy as S
from itertools import product, permutations

L=runpy.run_path(Path(__file__).with_name('check_second_active_private_orbit.py'))
P=runpy.run_path(Path(__file__).with_name('check_active_private_nonlinear_port_orbit.py')); J,YY,ZZ=L['J'],L['oldY'],L['Z']
W=J['W']; p,h0,hp=P['p'],P['h0'],P['hp']
log7,log11=S.symbols('log7 log11')
H=4-S.Rational(11,16)*log11
N=H-H**2/4
U=S.symbols('U') # Y--T private comparison; exact equal-table identities are independent of its value
def es(P):
    h=J['entropy'](P); assert not h[-1]
    return S.expand(h[0]+S.Rational(h[1])*S.Rational(8,3)*(1-p)
                    +S.Rational(h[2])*S.Rational(8,5)*(S.Rational(27,8)-h0)
                    +S.Rational(h[3])*log7+S.Rational(h[4])*log11)
def raw(w,d,k):
    a,B=w[:2],w[2:]
    if d:a,B=B,a
    plus=(1,1)
    return w if (a==plus and B!=plus or J['ray'](a,k)==-1 and B==plus) else 0
T=[J['canon'](raw(w,d,k) for w in W) for d,k in product(range(2),range(3))]
assert len(set(T))==6 and T[0]==tuple(int(c,16) for c in'0123000040005000')
assert all(es(a)==H and tuple(sorted(Counter(a).values()))==(1,1,1,1,1,11) for a in T)
assert {tuple(sorted(Counter(a).values())) for a in T}.isdisjoint(
     {tuple(sorted(Counter(P).values())) for _,P,v in J['old']}|
     {tuple(sorted(Counter(P).values())) for P in J['base']+J['R']+YY+ZZ})
assert 2**3<11<2**4 # guarantees 0<H<4, hence N>0
for d,k in product(range(2),range(3)):
    for pi in permutations(range(3)):
        for t in range(2):
            assert J['canon'](raw(P['fold'](w,t,pi),d,k)for w in W)==T[3*d+(pi[k] if t==d else k)]

# Both-bottom support is disjoint from all true old moving packet endpoints
# and from both-middle, and c=4 indicator has norm 1 and mean 1/4.
low=lambda w:all(x==-1 for x in w)
dm=lambda w:sum(w[:2])==sum(w[2:])==0
assert sum(low(w)for w in W)==1 and not any(low(w)and dm(w)for w in W)
for k in range(4):
    paired=k^1
    for w in W:
        far=tuple(w[j] for j in range(4) if j not in (k,paired))
        if w[k]==-1 and w[paired]==1 and far[0]==far[1]:
            q=list(w);q[k]=1
            assert not low(w) and not low(q)
# 6 sign labels 01,02,03,12,13,23. Eta is the normalized antisymmetric
# difference of two cubic monomials exchanged by 0<->2,1<->3.
etaA=(0,1,2);etaB=(1,3,5)
assert etaA!=etaB and set((5,1,3,2,4,0)[i]for i in etaA)==set(etaB)
existing=[(i,) for i in range(6)]+[(0,1),(1,5),(0,4),(4,5),(0,2,4),(3,4,5)]
assert len(set(existing+[etaA,etaB]))==len(existing)+2

G={}; Ctotal=0; typegroups=Counter()
for i,X in enumerate(T):
    d,k=divmod(i,3)
    for name,Q,v in J['old']:
        a,b,u,v=v
        val=H/4*(a+b+p*(u+v));key=J['signature'](X,Q)
        assert S.expand(G.setdefault(key,val)-val)==0
        f,g,ind=J['relations'](X,Q)
        assert not ind and (not f or S.expand(val-H)==0) and (not g or S.expand(val-es(Q))==0)
        Ctotal+=int(f or g)
    for j,Q in enumerate(J['base']+J['R']):
        val=H*(J['baseh'][j] if j<4 else J['h'])/4
        key=J['signature'](X,Q)
        assert S.expand(G.setdefault(key,val)-val)==0 and not any(J['relations'](X,Q))
    for j,Q in enumerate(YY+ZZ):
        s,t=divmod(j%6,3)
        val=H*hp/4 + ((U if j<6 else 0)*(1 if k==t else -1)if s==d else 0)
        key=J['signature'](X,Q)
        assert S.expand(G.setdefault(key,val)-val)==0 and not any(J['relations'](X,Q))
    for j,Q in enumerate(T):
        if j<=i:continue
        val=H**2/4-N/3 # both types, using h^2=N/3 and sigma^2=2N/3
        key=min(J['signature'](X,Q),J['signature'](Q,X))
        typegroups[(key,d==j//3)]+=1
        assert S.expand(G.setdefault(key,val)-val)==0 and not any(J['relations'](X,Q))
assert len(typegroups)==2 and len({k for k,b in typegroups})==1
assert len(G)==73 and Ctotal==6
print("third active orbit: 73 full table classes, 6 comparable occurrences, forced same/cross-arm table coincidence")
