#!/usr/bin/env python3
"""Exact table and private-ray checks for the active rank-four nonlinear orbit."""
from pathlib import Path
import runpy
from collections import Counter
import sympy as S
from itertools import product,combinations

J=runpy.run_path(Path(__file__).with_name('check_common_nonlinear_ray_orbit.py'))
p,h0=J['p'],J['h0']; l7=S.symbols('log7')
hp=3+p/2-S.Rational(7,16)*l7
def es(P):
    h=J['entropy'](P); assert not any(h[4:])
    return S.expand(h[0]+S.Rational(h[1])*S.Rational(8,3)*(1-p)
                    +S.Rational(h[2])*S.Rational(8,5)*(S.Rational(27,8)-h0)+S.Rational(h[3])*l7)
def raw(w,d,k):
    a,B=w[:2],w[2:]
    if d:a,B=B,a
    plus=(1,1)
    if a==plus:return (0,int(B!=plus))
    if J['ray'](a,k)==1:return (0,2 if B==plus else 0)
    return (1,a)if B==plus else (0,2)
X=[J['canon'](raw(w,d,k) for w in J['W']) for d,k in product(range(2),range(3))]
assert len(set(X))==6 and X[0]==tuple(int(c,16) for c in'0111200032224222')
assert all(es(P)==hp for P in X)
assert all(tuple(sorted(Counter(a).values()))==(1,1,3,4,7) for a in X)
assert {tuple(sorted(Counter(a).values())) for a in X}.isdisjoint(
     {tuple(sorted(Counter(P).values())) for _,P,v in J['old']}|
     {tuple(sorted(Counter(P).values())) for P in J['base']+J['R']})
# Bounds 0<Hp<2 by rigorous integer comparisons, no floating arithmetic.
assert 2**79<3**50<2**80 and 2**2807<7**1000<2**2808
assert S.Rational(7,2)-3*S.Rational(79,50)/16-7*S.Rational(2807,1000)/16<2
assert S.Rational(7,2)-3*S.Rational(80,50)/16-7*S.Rational(2808,1000)/16>0

# Check explicit physical form-action equivariance (A/B local chart moves).
W=J['W']
def fold(w,d,pi):
    a=list(w); i,j=2*d,2*d+1
    f=(w[i],w[j],w[i]*w[j])
    a[i],a[j]=f[pi[0]],f[pi[1]]
    return tuple(a)
for d,k in product(range(2),range(3)):
    for pi in __import__('itertools').permutations(range(3)):
        for t in range(2):
            expected=X[3*d+(pi[k] if t==d else k)]
            assert J['canon'](raw(fold(w,t,pi),d,k)for w in W)==expected

G={}; Ctotal=Counter()
for i,P in enumerate(X):
    d,k=divmod(i,3)
    for name,Q,v in J['old']:
        a,b,u,v=v
        z=hp/2*(b+v*p if d else a+u*p)
        w=J['signature'](P,Q)
        assert S.expand(G.setdefault(w,z)-z)==0,(i,name,G[w],z)
        f,g,ind=J['relations'](P,Q)
        assert not ind
        if f:assert S.expand(z-hp)==0
        if g:assert S.expand(z-es(Q))==0
        if f or g:Ctotal[name[0]]+=1
    for jj,Q in enumerate(J['base']+J['R']):
        if jj<4:a,b=(J['basea'][jj] if not d else J['basea'][jj][::-1]);z=hp*a
        else:z=hp/2 if d==(jj-4)//3 else hp*J['b']
        w=J['signature'](P,Q)
        assert S.expand(G.setdefault(w,z)-z)==0,(i,jj,G[w],z)
        f,g,ind=J['relations'](P,Q)
        assert not(f or g or ind)
    for jj,Q in enumerate(X):
        if jj<=i:continue
        z=hp*hp-hp if d==jj//3 else 0
        w=min(J['signature'](P,Q),J['signature'](Q,P))
        assert S.expand(G.setdefault(w,z)-z)==0,(i,jj,G[w],z)
        assert not any(J['relations'](P,Q))

# Rank-two private line choices are actual, pairwise primitive in the
# signed local representation, not three coordinate-independent bits.
from sympy import Matrix, eye
rays=[Matrix([1,0]),Matrix([0,1]),Matrix([-1,-1])]
assert all(abs(Matrix.hstack(a,b).det())==1 for a,b in combinations(rays,2))
t0=Matrix([[-1,1],[0,1]]);t1=Matrix([[1,0],[1,-1]])
assert t0**2==t1**2==(t0*t1)**3==eye(2)
for g in (t0,t1):
    assert all(any(g*a==b or g*a==-b for b in rays) for a in rays)
print("active private rank-four orbit:",len(G),"full classes,",sum(Ctotal.values()),"comparable occurrences on complete 250-base")
