#!/usr/bin/env python3
"""Exact tests for a second active moving orbit with no new private rank."""
from pathlib import Path
import runpy
from collections import Counter
import sympy as S
from itertools import product, permutations

P=runpy.run_path(Path(__file__).with_name('check_active_private_nonlinear_port_orbit.py'))
J=P['J']; oldY=P['X']; hp=P['hp']
def raw(w,d,k):
    a,B=w[:2],w[2:]
    if d:a,B=B,a
    plus=(1,1)
    if a==plus:return (0,int(B!=plus))
    if J['ray'](a,k)==1:return (0,1 if B==plus else 2)
    return (1,a) if B==plus else (0,0)
Z=[J['canon'](raw(w,d,k) for w in J['W']) for d,k in product(range(2),range(3))]
assert len(set(Z+oldY))==12 and Z[0]==tuple(int(c,16) for c in'0111122230004000')
assert all(P['es'](V)==hp and tuple(sorted(Counter(V).values()))==(1,1,3,4,7) for V in Z)
for d,k in product(range(2),range(3)):
    for pi in permutations(range(3)):
        for t in range(2):
            expected=Z[3*d+(pi[k] if t==d else k)]
            assert J['canon'](raw(P['fold'](w,t,pi),d,k)for w in J['W'])==expected
# Physical double-middle has weight 1/4, no actual moving packet endpoint.
def dm(w):
    return sum(w[:2])==sum(w[2:])==0
assert sum(dm(w)for w in J['W'])==4
assert sum(2*dm(w)for w in J['W'])==8
assert sum((2*dm(w))**2 for w in J['W'])==16
for k in range(4):
    paired=k^1
    for w in J['W']:
        far=tuple(w[j] for j in range(4) if j not in (k,paired))
        if w[k]==-1 and w[paired]==1 and far[0]==far[1]:
            q=list(w);q[k]=1
            assert not dm(w) and not dm(q)
G=dict(P['G']); comp=0
for i,Q in enumerate(Z):
    d,k=divmod(i,3)
    for name,R,v in J['old']:
        a,b,u,v=v
        val=hp/2*(b+v*J['p'] if d else a+u*J['p'])
        key=J['signature'](Q,R)
        assert S.expand(G.setdefault(key,val)-val)==0
        f,g,ind=J['relations'](Q,R)
        assert not ind and (not f or S.expand(val-hp)==0) and (not g or S.expand(val-P['es'](R))==0)
        comp+=int(f or g)
    for j,R in enumerate(J['base']+J['R']):
        if j<4:
            a,b=(J['basea'][j] if not d else J['basea'][j][::-1]);val=hp*a
        else:val=hp/2 if d==(j-4)//3 else hp*J['b']
        key=J['signature'](Q,R)
        assert S.expand(G.setdefault(key,val)-val)==0 and not any(J['relations'](Q,R))
    for j,R in enumerate(oldY):
        samearm=d==j//3;sameray=k==j%3
        val=(hp**2/2+(1 if sameray else -1)*(hp-hp**2/2)/2) if samearm else 0
        key=min(J['signature'](Q,R),J['signature'](R,Q))
        assert S.expand(G.setdefault(key,val)-val)==0 and not any(J['relations'](Q,R))
    for j,R in enumerate(Z):
        if j<=i:continue
        val=hp**2-hp if d==j//3 else 0
        key=min(J['signature'](Q,R),J['signature'](R,Q))
        assert S.expand(G.setdefault(key,val)-val)==0 and not any(J['relations'](Q,R))
assert len(G)==147 and comp==24
print("second active orbit:",len(G),"combined exact full table classes,",comp,"new/old comparable occurrences")

# Unit generators for the private-port algebra (orientation of an arrow
# may be replaced by its complement).
from sympy import eye,Matrix
from itertools import combinations
rays=[Matrix([1,0]),Matrix([0,1]),Matrix([1,1])]
for i,j in combinations(range(3),2):
    k=3-i-j
    E=Matrix.hstack(rays[i],rays[j]); F=Matrix.hstack(rays[i],rays[k])
    P=E*Matrix([[1,0],[0,0]])*E.inv()
    Q=F*Matrix([[1,0],[0,0]])*F.inv()
    assert abs((E.inv()*(Q-P)*E)[0,1])==1
    F=Matrix.hstack(rays[j],rays[k]); Q=F*Matrix([[1,0],[0,0]])*F.inv()
    assert abs((E.inv()*(Q-(eye(2)-P))*E)[1,0])==1
print("unit private-port triangular and full-matrix witnesses")
