#!/usr/bin/env python3
"""Exact finite arithmetic controls for AP27CK (requires SymPy)."""
from fractions import Fraction as F
from itertools import combinations
from sympy import Matrix, eye, zeros
from sympy.matrices.normalforms import hermite_normal_form as hnf

# A discrete labelled carrier models the nested cuts, not the proof of AV.
# Smaller coordinate levels are earlier. All four have the same residual.
levels=list(map(F,[-1,0,1,2,3,4,5,6,7,8,9,10,11,12,13]))
n=len(levels); I=eye(n)
a0,u0,t0=F(3),F(6),F(10)
a_min,a_max,t_min,t_max=F(2),F(4),F(9),F(11)
cuts=[(a_min,u0,t0),(a_max,u0,t0),(a0,u0,t_min),(a0,u0,t_max)]
tau=F(1,4)
# Both frames share the same prefix; each Q suffix is its own complement.
# True Q and zero-carried R are deliberately different on the late axis.
U=I.copy(); U[4,14]=1; U[10,14]=-2; U[11,14]=1; U[0,14]=7
U[3,12]=2; U[5,13]=-1
tags=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
def vec(mat,j):
    return mat[:,j]
def P(x): return [j for j,y in enumerate(levels) if y<=x]
def R(x): return [j for j,y in enumerate(levels) if y>=x]
def hstack(columns,r):
    return Matrix.hstack(*columns) if columns else zeros(r,0)
def full(ids,shadow):
    ac=[cuts[j] for j in ids]
    a,A=min(x[0] for x in ac),max(x[0] for x in ac)
    u,J=min(x[1] for x in ac),max(x[1] for x in ac)
    t,T=min(x[2] for x in ac),max(x[2] for x in ac)
    assert a-tau>0 and A+2*tau<u and J+2*tau<t
    cols=[]; src=[P(a-tau),R(A+tau),P(u-tau),R(J+tau),P(t-tau),R(T+tau)]
    # chi is the integral projection to the unchanged Q(0) along P(0).
    # In this triangular fixture every R(T+tau) index is 0-late.
    start=next(j for j in range(n) if j not in P(F(0)))
    chi=U*Matrix.diag(*([0]*start+[1]*(n-start)))*U.inv()
    for r,ys in enumerate(src):
        for j in ys:
            f=((chi*I[:,j]) if shadow else U[:,j]) if r==5 else I[:,j]
            cols.append(Matrix.vstack(*(c*f for c in tags[r])))
    Aidx=src[0]; Kidx=sorted(set(src[4]) & set(src[1])); Zidx=src[5]
    Pcols=[I[:,j] for j in Aidx]+[3*I[:,j] for j in Kidx]
    Pcols+=[(chi*I[:,j] if shadow else U[:,j]) for j in Zidx]
    return hstack(cols,3*n), hstack(Pcols,n)
def residue_data(full,pred,q):
    # Independent cardinality: kernel size of the first-two-row projection
    # on the full finite synthesized image, not a division-by-3 inverse.
    H=hnf(full.row_join(q*eye(3*n)))
    H12=hnf(full[:2*n,:].row_join(q*eye(2*n)))
    hp=hnf(pred.row_join(q*I))
    D=Matrix.vstack(zeros(2*n,pred.cols),pred)
    assert all(x.q==1 for x in H.inv()*D)
    assert H.det()==H12.det()*hp.det()
    return hp
ids=(0,1,2,3); mods=(2,3,4,7,9,27)
cases=0
for ids1 in [c for m in (1,2,3,4) for c in combinations(ids,m)]:
    tru, it=full(ids1,False); sha, sh=full(ids1,True)
    for q in mods:
        ht=residue_data(tru,it,q); hs=residue_data(sha,sh,q)
        assert ht.det()==hs.det()  # equal type expected; not equality of image.
        cases+=2

def member(H,x): return all(y.q==1 for y in H.inv()*x)
# Ordinary witness representatives after deleting each unique extremizer;
# the middle two channels deliberately carry the coefficient 3.
wit=(I[:,levels.index(F(2))], 3*I[:,levels.index(F(4))],
     3*I[:,levels.index(F(9))], U[:,levels.index(F(11))])
drops=0
for j in ids:
    _,common=full(ids,False)
    _,rest=full(tuple(k for k in ids if k!=j),False)
    for q in mods:
        HC=hnf(common.row_join(q*I)); HR=hnf(rest.row_join(q*I))
        assert member(HR,wit[j])
        assert member(HC,wit[j])==(q==3 and j in (1,2))
        drops+=1
# One true late direction couples to a paid original band at the first
# 3 digit and to a terminal gap even away from 3. This is only a fixture.
x=U[:,14]; _,common=full(ids,False); _,shadow=full(ids,True)
assert x[4]==1 and x[10]==-2
for q in mods:
    assert member(hnf(common.row_join(q*I)),x)
    assert not member(hnf(shadow.row_join(q*I)),x)
print('Independent full-image/pure-carrier exact residue tests:',cases)
print('Deletion/paid-depth membership controls:',drops)
print('True late column versus common zero-carried comparison: checked mod', ','.join(map(str,mods)))
