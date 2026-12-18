#!/usr/bin/env python3
"""Exhaustive small matching tests and exact star/triangle/cut/shear controls."""
from fractions import Fraction
from itertools import combinations, product


def matchings(V):
    if not V:
        yield ()
        return
    a = V[0]
    for b in V[1:]:
        for m in matchings(tuple(i for i in V if i not in (a,b))):
            yield ((a,b),)+m


def row(e,n,keep=None):
    if keep is None: keep=set(range(n))
    return tuple(int(i in e and i in keep) for i in range(n))


def rank(rows,n):
    r=[]
    for a in rows:
        v=list(map(Fraction,a))
        for i,b in r:
            x=v[i]
            v=[u-x*w for u,w in zip(v,b)]
        k=next((k for k,x in enumerate(v) if x),None)
        if k is not None:
            v=[x/v[k] for x in v]
            r.append((k,v))
    return len(r)


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def signed_components(n,g,h,keep=None):
    if keep is None: keep=set(range(n))
    adj={i:[] for i in keep}
    pin=set()
    for a,b in g+h:
        if a in keep and b in keep:
            adj[a].append(b)
            adj[b].append(a)
        elif a in keep or b in keep:
            pin.add(a if a in keep else b)
    comp={}
    sign={}
    out=[]
    for i in sorted(keep):
        if i in comp: continue
        verts=[i]
        sign[i]=1
        comp[i]=len(out)
        for a in verts:
            for b in adj[a]:
                if b not in comp:
                    sign[b]=-sign[a]
                    comp[b]=comp[a]
                    verts.append(b)
                else:
                    assert sign[b]==-sign[a]
        out.append((verts,bool(set(verts)&pin)))
    return comp,sign,out


def signatures(n,g,h,e,keep=None):
    if keep is None: keep=set(range(n))
    comp,sign,out=signed_components(n,g,h,keep)
    er=row(e,n,keep)
    vals=[sum(er[i]*sign[i] for i in verts) for verts,pin in out if not pin]
    known=-1 if any(x%2 for x in vals) else 0 if any(vals) else None
    gh=[row(ed,n,keep) for ed in g+h]
    hrows=[row(ed,n,keep) for ed in h]
    local_parity=any(dot(er,v)%2
                     for v in product((0,1),repeat=n)
                     if all(dot(z,v)%2==0 for z in hrows))
    connected_parity=any(dot(er,v)%2
                     for v in product((0,1),repeat=n)
                     if all(dot(z,v)%2==0 for z in gh))
    assert connected_parity==(known==-1)
    assert (rank(gh+[er],n)>rank(gh,n))==(known is not None)
    if not any(er): return known,None
    return known,-1 if local_parity else 0


n=6
ms=list(matchings(tuple(range(n))))
assert len(ms)==15
edges=tuple(combinations(range(n),2))
stage_tests=0
for g,h in product(ms,repeat=2):
    vals={e:signatures(n,g,h,e) for e in edges}
    for e,(conn,local) in vals.items():
        assert local==(0 if e in h else -1)
    for m in h:
        for e,(conn,local) in vals.items():
            middle_shared=m not in g
            # Three partitions with two components, from the exact parity
            # and anti-invariance constraints of the linked receiver tuple.
            lm=(middle_shared and (conn==-1 or local==0))
            mf=(e not in h)
            lf=(middle_shared and (conn==-1 or (local==0 and e not in g)))
            attained=1 if (middle_shared and conn==local) else 2 if (lm or mf or lf) else 3
            expected=1 if (m not in g and conn==-1) else 3 if (m in g and e in h) else 2
            assert attained==expected
            stage_tests+=1


def translation(q,n=16):
    return tuple((i,i^q) for i in range(n) if i<(i^q))


def flip(i,j):
    return (1<<i)^(1<<j)


G=translation(flip(0,1))
H=translation(flip(0,2))
K=translation(flip(0,3))
Tr=translation(flip(1,2))
comp,sign,parts = signed_components(16,G,H)
assert all(comp[a]!=comp[b] for a,b in K)
assert all(comp[a]==comp[b] and sign[a]==sign[b] for a,b in Tr)
e=(0,flip(0,3))
keep=set(range(16))-{flip(0,1),flip(0,3)^flip(0,1)}
comp,sign,parts = signed_components(16,G,H,keep)
assert all(parts[comp[a]][1] for a in e)
# Actual source local optimum at the pin-cut edge uses the surviving h-pair.
vec=[0]*16
vec[0]=1
vec[flip(0,2)]=-1
assert all(dot(row(h,16,keep),vec)==0 for h in H)
assert dot(row(e,16,keep),vec)==1
# Exact selected CP262 shear: minus=0, plus=1 in x,y,z,w.
src=int("0111",2); low=int("1111",2)
mate=src^int("1010",2); lowmate=low^int("1010",2)
active_source_cells={int(i,2) for i in ("0111","1000","0000")}
assert mate==int("1101",2) and mate not in active_source_cells
h_pair=row((src,mate),16)
U_pair=list(h_pair)
U_pair[low]+=1
ell=tuple(int(i==low)-int(i==lowmate) for i in range(16))
assert dot(ell,h_pair)==0 and dot(ell,U_pair)==1
for p,h in product((2,3,5,7),range(1,5)):
    assert dot(ell,U_pair)%(p**h)==1
print(f"{stage_tests} exact six-letter specified-edge factor tests; 16-letter star/triangle and pinned cut; "
      "one CP262 unit shear obstruction over 16 finite residue settings")
