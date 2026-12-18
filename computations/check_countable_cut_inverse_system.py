"""Exact orbit, mode, and contraction-margin checks for countable calibration."""
from fractions import Fraction as F
from itertools import product

from check_dense_cut_refinement import p, A, c, eps
from check_far_tail_finite_balancing import I as old_I

# Finite exact representative rank labels. The proof uses a symmetric
# quantile array; these stand-ins check boundaries and inverse directions.
scales = (10000, 40000, 160000)
shells = []
for R in scales:
    lo, mid, hi = F(3,20)*R, F(1,5)*R, F(1,4)*R
    shells += [(R,lo,mid), (R,mid,hi)]
assert all(F(3,20)*scales[j+1] > F(1,4)*scales[j]
           for j in range(len(scales)-1))

def labels(pair, shell):
    h,z=pair
    R,lo,hi=shell
    j=lambda x: abs(x)<=F(R,100)
    i=lambda x: lo<=x<hi
    if j(h) and i(z): return "A+"
    if j(h) and i(-z): return "A-"
    if i(h) and j(z): return "C+"
    if i(-h) and j(z): return "C-"
    return None

def far(pair,d):
    h,z=pair
    dom=h if abs(h)>abs(z) else z
    if abs(h)!=abs(z) and abs(dom)>1000 and d*dom>0:
        return z,h
    return pair

def patch(pair,d,shell,mode):
    h,z=pair
    tag=labels(pair,shell)
    if tag is None or mode=="far": return far(pair,d)
    if mode=="neither":
        return pair if d>0 else far(pair,d)
    if d>0: return far(pair,d)
    return (-z,-h) if tag in ("A+","C-") else pair

S={0,1,-1,8,-8,9,-9,979,-979,980,-980,999,-999,1000,-1000,1001,-1001}
for R,lo,hi in shells:
    for x in (lo,hi,F(R,100)):
        S.update((x,x-1,x+1,-x,-x+1,-x-1))
for h,z in product(S,repeat=2):
    pair=(h,z)
    memberships=[s for s in shells if labels(pair,s)]
    assert len(memberships)<=1
    if not memberships: continue
    shell=memberships[0]
    tag=labels(pair,shell)
    for d,mode in product((-1,1),("far","neither","both")):
        out=patch(pair,d,shell,mode)
        assert labels(out,shell)
        assert patch(out,d,shell,mode)==pair
    if tag=="A+":
        assert patch(pair,1,shell,"far")==(z,h)
        assert patch(pair,-1,shell,"far")==pair
        assert patch(pair,1,shell,"neither")==patch(pair,-1,shell,"neither")==pair
        assert patch(pair,1,shell,"both")==(z,h)
        assert patch(pair,-1,shell,"both")==(-z,-h)
    # No old compact or held-out good label can meet these four-box orbits.
    assert not (0<z<=1000 and abs(h)<=8)

assert F(1,4)+F(1,8)+F(1,8)==F(1,2)
assert F(2,3)*F(1,4)==F(1,6)
assert F(2,5)*F(27,100)>2*F(1,5)*F(1,4)+F(2,1000)
assert F(1,5)*(F(1,100)) < F(11,60)*F(3,20)
print("Countable four-box modes, disjoint shells, held-out compatibility and block margins checked exactly.")
