#!/usr/bin/env python3
"""Exact controls for the labeled CP216 restrictions and actual conormal receiver order."""
from fractions import Fraction
from itertools import combinations, product


def rk(cols, n, p):
    echelon = {}
    for a in cols:
        v = [0]*n
        for i in a:
            v[i] += 1
        for j in range(n):
            v[j] %= p
            if v[j] == 0:
                continue
            if j in echelon:
                scalar = v[j]
                for k in range(j, n):
                    v[k] = (v[k] - scalar*echelon[j][k]) % p
            else:
                inv = pow(v[j], -1, p)
                echelon[j] = tuple((c*inv) % p for c in v)
                break
    return len(echelon)


def expected(verts, cols):
    adj = {i: [] for i in verts}
    pins = set()
    for col in cols:
        if len(col) == 2:
            a, b = col
            adj[a].append(b)
            adj[b].append(a)
        elif len(col) == 1:
            pins.add(col[0])
    sign = {}
    comp = unpinned_even = unpinned_odd = 0
    for a in verts:
        if a in sign:
            continue
        comp += 1
        vertices = [a]
        sign[a] = 0
        odd = False
        for i in vertices:
            for j in adj[i]:
                if j not in sign:
                    sign[j] = 1-sign[i]
                    vertices.append(j)
                elif sign[j] == sign[i]:
                    odd = True
        if not set(vertices) & pins:
            if odd:
                unpinned_odd += 1
            else:
                unpinned_even += 1
    return (len(verts)-unpinned_even-unpinned_odd,
            len(verts)-unpinned_even, comp, unpinned_odd)


masks = [(1 << i) ^ (1 << j) for i, j in combinations(range(4), 2)]
groups = [tuple((v,v^mask) for v in range(16) if v < (v^mask)) for mask in masks]
assert all(len(group) == 8 for group in groups)
edges = sum(groups, ())
assert len(set(edges)) == 48
assert expected(set(range(16)), edges) == (14, 16, 2, 2)
for v in range(16):
    kept = set(range(16))-{v}
    reduced = [tuple(i for i in e if i in kept) for e in edges]
    assert expected(kept, reduced) == (14, 15, 2, 1)
    neighbors = {v ^ m for m in masks}
    a,b = next((a,b) for a,b in combinations(sorted(neighbors),2)
               if tuple(sorted((a,b))) in edges)
    z = [0]*16
    for edge, coeff in (((v,a),1),((v,b),1),((a,b),-1)):
        assert tuple(sorted(edge)) in edges
        for i in edge:
            z[i] += coeff
    assert z == [2*(i==v) for i in range(16)]
graph_checks = 0
for active in product((0,1),repeat=6):
    chosen = [e for on, group in zip(active,groups) if on for e in group]
    for gone in [()] + [(u,) for u in range(16)] + [(u,u^15) for u in range(8)]:
        keep = set(range(16)) - set(gone)
        projected = [tuple(i for i in e if i in keep) for e in chosen]
        r2,r3,_,_ = expected(keep,projected)
        assert rk(projected,16,2)==r2 and rk(projected,16,3)==r3
        if sum(active)==1 and len(gone)<=1:
            assert r2==r3==8
        graph_checks += 1

# t=F, basis 1,t,t^2,t^3; native receiver deletion retains (a,b).
# Test actual finite kernels and the image of the characteristic-zero kernel.
lift_checks = 0
for h in range(1,5):
    m = 2**h
    pz = {(0,2*d%m) for d in range(m)}
    for scalar in (1,2):
        actual = {(a,b) for a,b in product(range(m),repeat=2) if (scalar*a)%m==0}
        inherited_from_Rh = set()
        for a,b,c,d in product(range(m),repeat=4):
            if all((scalar*x)%m==0 for x in (a,b-2*d,c-4*d)):
                inherited_from_Rh.add((a,b))
            lift_checks+=1
        assert pz <= inherited_from_Rh <= actual
        assert len(actual)//len(pz) == (2 if scalar==1 else 4)
        assert len(actual)//len(inherited_from_Rh) == (1 if h==1 and scalar==2 else 2)
        if h==1 and scalar==2:
            assert (1,0) in actual-pz and (0,1) in actual-pz  # epsilon*(1,0)=(0,1)
        elif scalar==2:
            assert all((0,a) in pz for a,b in actual)


def vp(a,p):
    t=0
    while a%p==0:
        t+=1
        a//=p
    return t


def mult_mod(a,b,d,p):
    out={}
    for i,u in a.items():
        for j,v in b.items():
            t,k=divmod(i+j,d)
            out[k]=out.get(k,0)+u*v*p**t
    return {k:v for k,v in out.items() if v}


def add_monomial(dj,di,p):
    a={0:-p}
    q,r=divmod(di,dj)
    a[r]=a.get(r,0)+p**q
    return {i:v for i,v in a.items() if v}


# Compute exact monic quotient remainders of mixed deleted products, and
# independently read the unique small valuation in the Eisenstein basis.
conductor_checks=0
for p,n in product((2,3,5),range(1,4)):
    ds=[p**(n-i) for i in range(n+1)]
    for j,dj in enumerate(ds):
        others=[i for i in range(n+1) if i!=j]
        for multiplicities in product((0,1,2),repeat=n):
            out={0:1}
            for i,r in zip(others,multiplicities):
                f=add_monomial(dj,ds[i],p)
                for _ in range(r):
                    out=mult_mod(out,f,dj,p)
            values=[Fraction(vp(a,p))+Fraction(k,dj) for k,a in out.items()]
            gamma=sum((r*min(1,Fraction(p)**(j-i)) for i,r in zip(others,multiplicities)),
                      Fraction(0))
            assert min(values)==gamma and (dj*gamma).denominator==1
            conductor_checks+=1

print(f"{graph_checks} marked graph projections; 16 native triangle witnesses; "
      f"{lift_checks} exact finite jet controls; {conductor_checks} cyclotomic-free conductor remainders")
