#!/usr/bin/env python3
"""Actual six-slot Walsh + moving-split total fold: cyclotomic rank-five repair."""
from itertools import product, combinations
import sympy as S
z=S.Symbol('z'); ph=S.Poly(S.cyclotomic_poly(30,z),z)
def red(f):return S.rem(S.Poly(f,z),ph).as_expr()
def rz(M):return M.applyfunc(red)
d=1+2*(z**6+z**24);u=2+d;v=2-d
assert red(d*d)==5 and red(u*v)==-1 and red(u+v)==4
for a in (u,v):
    mult=S.Matrix(8,8,lambda i,j:S.Poly(red(a*z**j),z).nth(i))
    assert abs(mult.det())==1
K=S.Matrix([1,1,1,1,-u,-v])
I=S.eye(6);Q=S.Matrix.hstack(S.Matrix([-1,-1,-1,u,v]),S.eye(5))
can=S.Matrix.hstack(K,*[I[:,i] for i in range(1,6)])
assert can.det()==1 and rz(Q*K)==S.zeros(5,1) and rz(S.ones(1,5)*Q)==S.ones(1,6)
for a,b in combinations(range(4),2):
    H=I[a,:]-I[b,:]
    assert H*K==S.zeros(1,1)
    assert rz(H[:,1:]*Q)==H
assert all(red(x*y)==1 for x,y in [(1,1),(-u,v),(-v,u)])
for J in range(1,64):
    projected=[K[j] for j in range(6) if J>>j&1]
    assert all(red(a) in (1,red(-u),red(-v)) for a in projected)
# Actual real split grading on the four one-minus slots and two true targets.
# Coordinates B are signs; target residual on (0,j) is ± 2 k_j.
Z=[tuple(1-2*(i==a) for i in range(4)) for a in range(4)]+[(1,1,1,1)]*2
for minj in range(1,4):
    own=[[0]*3 for _ in range(4)]+[[(1-2*(j==minj))*2*t for j in range(1,4)] for t in (1,-1)]
    for j in range(1,4):
        for sigma in (-1,1):
            # doubled score, avoiding rational symbol handling
            C=[2*row[0]+row[j]+2*sigma*own[i][j-1] for i,row in enumerate(Z)]
            assert C[0]==-1 and C[j]==1 and all(C[i]==3 for i in range(1,4) if j!=i)
            assert sorted(C[4:])==[-1,7]
            assert [i for i in range(6) if C[i]==7] in ([4],[5])
            for cut in (1,3,7):
                supp=[i for i in range(6) if C[i]>=cut]
                assert 0 not in supp and Q[:,supp].rank()==len(supp)
        C_rev=[2*row[j]+row[0] for row in Z]
        assert [i for i in range(6) if C_rev[i]>=1]==[i for i in range(6) if i!=j]
        assert rz(S.Matrix([(I[j,:]*K)[0]]))==S.Matrix([1])
# Strict actual singleton top line on the previously certified modal lane.
# On any hub edge the high true target beats the pure sibling by 4p-3b/2.
import runpy
b0=runpy.run_path(__file__.replace('check_active_cyclotomic_total_fold.py','check_frozen_m_star_source_spectral_packing.py'))
assert b0['Sub'](b0['Sc'](4,b0['p']),b0['Sc'](b0['Q'](3,2),b0['rich']))[0]>0
print("unimodular cyclotomic rank-five fold, all Walsh/literal pivots, actual hub split structure, and unique singleton top pass")
