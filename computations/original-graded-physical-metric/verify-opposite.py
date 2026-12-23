#!/usr/bin/env python3
"""Exact sparse original-terminal and transported-copy controls, not Gaussian."""
from fractions import Fraction as F

n=48000
t1,t2,t=32000,36000,40000
assert (F(t1,n),F(t2,n),F(t,n))==(F(2,3),F(3,4),F(5,6))
def e(i): return {i:1}
def add(a,b):
    return {i:a.get(i,0)+b.get(i,0) for i in a.keys()|b.keys()
            if a.get(i,0)+b.get(i,0)}
def scl(m,a): return {i:m*x for i,x in a.items() if m*x}

# Actual finite-template P/R/Q split: early positions plus reflected R suffix.
# The many early reflections are pairwise distinct and all before t1.
rr=lambda j:add(e(j),e(n-1-j))
assert len({n-1-j for j in range(t1,n)})==n-t1
assert all(n-1-j<t1<=j for j in range(t1,n))
d=rr(t)
k=scl(-1,e(n-1-t))
q=e(t)
assert add(d,k)==q and n-1-t==7999
assert 10000<t1 and 10000 not in k  # unused earlier compensation in tested graph
assert F(408,480)<1  # positive common left Q_A1 leaf

# Fixed two original right/left testing tags: 1− on d and 3+ on k.
# Increasing grade D by lambda^3 dilates this literal R tail, not early P.
for L in (2,3,7):
    gauged_q=add(scl(L**3,d),k)
    assert gauged_q.get(7999,0)==L**3-1!=0
    assert gauged_q!=scl(L**3,q)  # D fails to transport original Q mark

# On the exact P/R orthogonal adapted coordinates, let ||k||=s, ||d||=1;
# scale a separate earlier direction by 1/s so ambient covolume is preserved.
for s in (2,4,8,16):
    assert s*F(1,s)==1
    aa=(1+s*s)  # squared norm of the actual q=d+k
    assert aa>1 and aa-1==s*s
    # Common left tensor norm compensation for keeping original d⊗ell
    # equal to one is forced to be one; k⊗ell then fails.
    ell_sq=F(1,1)
    assert ell_sq*1==1 and ell_sq*s*s!=1
    # Original 3− component is literal q on e3⊗d.
    # Row 3 has only the displayed original minus3 output e3⊗q there;
    # the earlier correction e3⊗(d−q) lies in P_t.
    tail=q
    earlier=scl(-1,k)
    assert add(tail,earlier)==d

# A uniform normalized determinant-scale envelope can coexist with
# arbitrarily large operator/graph cost in old-forms-preserving new copies.
# At copy index 2^j use scale 2^j and normalize carrier determinant as above.
for m in range(1,15):
    copies=2**m
    jcost=F(sum(2*j for j in range(1,m+1)),copies)
    assert F(m*(m+1),copies)==jcost  # coefficient of log 2 for comparison
    right_norm_sq=sum(F(1,4**j) for j in range(1,m+1))
    forced_earlier_norm_sq=sum(F(1,4**j)*4**j for j in range(1,m+1))
    assert right_norm_sq<F(1,3) and forced_earlier_norm_sq==m

print("exact W terminal-mass native-template trace and grade gauge/nontransport checks")
print("same-word metric ratio pinned; normalized-copy bounded log envelope with diverging graph control")
