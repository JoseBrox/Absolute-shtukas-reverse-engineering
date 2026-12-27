"""Exact rational and finite F2 controls for the nonuniform native-mesh argument.
These are models of elementary inequalities, not native measured valuation computations.
"""
from fractions import Fraction as Q
from itertools import product, combinations
import random

rng=random.Random(28026)
# On a fixed earlier coordinate, a density profile is a sum of indicators
# of lower rectangles in (s,theta). This is a bounded double-monotone step profile.
lo,hi=Q(-1,3),Q(1,3)
def clamp(t): return min(hi,max(lo,t))
def density(profile,s,t):
    return sum((w for u,v,w in profile if s<=u and clamp(t)<=v),Q(0))
def cell_integral(profile,x,y,t0,t1):
    # Uniform exterior measure of density 1 on [lo,hi].
    return sum((w*max(Q(0),min(hi,v,t1)-max(lo,t0))
                for u,v,w in profile if x<=u<y),Q(0))
meshchecks=0
for iteration in range(400):
    xs=sorted({Q(0),Q(1),Q(4,9),Q(5,9)}|{Q(rng.randint(1,119),120) for _ in range(rng.randint(1,12))})
    delta=max(y-x for x,y in zip(xs,xs[1:]))
    profile=[(Q(rng.randint(0,24),24),Q(rng.randint(-8,8),24),Q(rng.randint(0,12),13))
            for _ in range(6)]
    for shift in (Q(-4,3),Q(-7,9),Q(-1,4),Q(0),Q(2,9),Q(5,9)):
        total=Q(0)
        envelopes=Q(0)
        last=None
        for x,y in zip(xs,xs[1:]):
            t0,t1=shift+x,shift+y
            first,end=density(profile,x,t0),density(profile,y,t1)
            assert first>=end
            if last is not None: assert first==last
            last=end
            value=cell_integral(profile,x,y,t0,t1)
            assert 0<=value<=(y-x)*(first-end)
            total+=value
            envelopes+=first-end
        assert envelopes==density(profile,xs[0],shift+xs[0])-density(profile,xs[-1],shift+xs[-1])
        assert total<=delta*envelopes
        meshchecks+=1

# Ordinary incidence identities checked in a toy finite F2 vector space.
# The conditions here are exactly nested terminal spaces and literal coordinate strips.
def plus(A,B): return {a^b for a in A for b in B}
def span(vs):
    out={0}
    for v in vs: out=plus(out,{0,v})
    return out
def sumspace(L):
    out={0}
    for A in L: out=plus(out,A)
    return out
def strip(a,b): return ((1<<b)-1)^((1<<a)-1)
def ker(A,mask): return {v for v in A if not v&mask}
def read(A,mask): return {v&mask for v in A}

brackets=prefixes=0
for iteration in range(120):
    basis=[1,2,4,8,16,32]
    # Build a random independent basis by elementary row additions.
    for _ in range(24):
        i,j=rng.sample(range(6),2)
        basis[i]^=basis[j]
    dims=sorted([rng.randint(0,6) for _ in range(5)],reverse=True)
    T=[span(basis[:d]) for d in dims]
    a=sorted([0,3]+[rng.randint(0,3) for _ in range(3)])
    b=sorted([3,6]+[rng.randint(3,6) for _ in range(3)])
    B=strip(a[0],a[-1])
    C=[ker(T[i],strip(a[i],b[i])) for i in range(5)]
    for midcount in range(4):
        for mid in combinations((1,2,3),midcount):
            nodes=(0,*mid,4)
            K=[ker(T[i],strip(a[j],b[i])) for i,j in zip(nodes,nodes[1:])]
            U=sumspace(K)
            Z=sumspace([C[i] for i in nodes])
            assert Z<=U
            for Ci in C:
                assert Ci<=U
                brackets+=1
            EU,EZ=read(U,B),read(Z,B)
            for idx,node in enumerate(nodes[1:]):
                mask=strip(a[0],a[node])
                P={v for v in EU if not v&~mask}
                assert P==sumspace([read(K[k],B) for k in range(idx+1)])
                P0={v for v in EZ if not v&~mask}
                assert P0==sumspace([read(C[j],B) for j in nodes[:idx+2]])
                prefixes+=1

# Fixed-format defect profile controls: f(k)=sum min(k,e).
# Exact depths and weights, and H times the high-to-low loss bound.
depths=0
for es in product(range(7),repeat=3):
    E=Q(sum(es),5)
    for h in range(1,6):
        for H in range(2*h,22,2):
            loss=Q(sum(min(H,e)-min(H-h,e) for e in es),5)
            assert 0<=H*loss<=h*E
            if H-h>=max(es): assert loss==0
            depths+=1

# Off-grid selection controls: independent finite cell probability spaces approximate
# the elementary fact that one can choose a sample no larger than its cell mean.
selections=0
for n in (9,27,81):
    for _ in range(30):
        costs=[[Q(rng.randrange(0,80),rng.randrange(1,100)) for _ in range(4)] for _ in range(n)]
        node_costs=[min(row) for row in costs]
        assert sum(node_costs)<=sum(sum(row)/len(row) for row in costs)
        # Four fixed anchors and one interior point per cell: max gap <= 2/n.
        xs=sorted({Q(0),Q(1),Q(4,9),Q(5,9)}|{(i+Q(row.index(min(row))+1,5))/n for i,row in enumerate(costs)})
        assert max(y-x for x,y in zip(xs,xs[1:]))<=Q(2,n)
        selections+=1
print(f"nonuniform_telescope_checks={meshchecks} finite_F2_brackets={brackets} prefix_identities={prefixes}")
print(f"single_head_depth_checks={depths} off_grid_selection_checks={selections}")
print("PASS: exact abstract controls; no native valuation or Lean run")

