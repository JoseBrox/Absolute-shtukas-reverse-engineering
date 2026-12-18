#!/usr/bin/env python3
"""Exact standalone parity extension and explicit parity-carry boundary."""
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
from fractions import Fraction as Q
import runpy
import sympy as S

old=runpy.run_path(Path(__file__).with_name("check_literal_flat_spectator_star.py"))
phys=dict(old["phys"]); labels=old["labels"]; norms=dict(old["norms"])
canon,table,reduce,equal,cov=(old[k] for k in ("canon","table","reduce","equal","cov"))
p,t,edges,atoms=(old[k] for k in ("p","t","edges","atoms"))
index={e:i for i,e in enumerate(edges)}
classes=dict(old["classes"])
comp,ind=old["comp"],old["ind"]
u,v=S.symbols("u v")

def physical_par(e):
    i,j=[k+1 for k,q in enumerate(edges) if q!=e]
    return [a[i]*a[j] for a in atoms]

# The same D table is installed in every physical word outside triad indices.
generic=[]
for j,k in combinations(range(3),2):
    for sig in (-1,1):
        generic += [tuple(sig*(int(i==j)-int(i==k)) for i in range(3))]*32
generic += list(product((1,-1),repeat=3))
def row(a,k):
    if k<256:
        if a==(1,1,1,1): return ((-2,)*3 if k<128 else (2,)*3),-1
        if a==(-1,1,1,1) and k<128: return (0,)*3,2
        return (0,)*3,0
    return (generic[k-256] if k<256+len(generic) else (0,)*3),0
N=12800
rows=[(a,k,*row(a,k)) for a in atoms for k in range(800)]
assert len(rows)==N
assert sum(c==2 for a,k,d,c in rows)==128 and sum(c==-1 for a,k,d,c in rows)==256
for a in atoms:
    for j in range(3): assert sum(row(a,k)[0][j] for k in range(800))==0
for i,j in product(range(3),repeat=2):
    assert Q(sum(d[i]*d[j] for a,k,d,c in rows),N)==Q(int(i==j),4)
assert sum(c for a,k,d,c in rows)==0
for i in range(4):
    assert Q(sum(a[i]*c for a,k,d,c in rows),N)==(-4*t if i==0 else 0)
assert Q(sum((c+4*t*a[0])**2 for a,k,d,c in rows),N)==2*t*(3-8*t)
for i in range(3):
    assert sum(d[i]*(c+4*t*a[0]) for a,k,d,c in rows)==0
for e in edges:
    a1,a2=[k+1 for k,q in enumerate(edges) if q!=e]
    for a,k,d,c in rows:
        if a[a1]!=a[a2]:
            a_flip=tuple(-b if i in (a1,a2) else b for i,b in enumerate(a))
            assert (d,c)==row(a_flip,k)

# Exact primitive integral rank on the eight outer atoms. Columns are
# e_i or e_i+e_j. Within any two parity graphs, multiply each row by
# its sign of a common flipped bit; every two-entry column then becomes
# a signed incidence column. The rank rule below is simultaneously valid
# over every F_l and over Q, with pivot minors of absolute value 1.
outer=list(product((1,-1),repeat=3))
def word(i,j,k,bi,bj,bk):
    a=[0]*3
    a[i],a[j],a[k]=bi,bj,bk
    return outer.index(tuple(a))
def basis(e,r,s,coefficient):
    i=index[e]; j,k=[q for q in range(3) if q!=i]
    A=[]
    for bi in (1,-1):
        pp=word(i,j,k,bi,1,1); pm=word(i,j,k,bi,1,-1)
        mp=word(i,j,k,bi,-1,1); mm=word(i,j,k,bi,-1,-1)
        for ids,par in (((pp,),1),((pm,mp),1),((pm,),-1),((mm,),-1)):
            A.append((ids,r*par+s*bi,par+bi*coefficient))
    return sorted(A,reverse=True,key=lambda x:x[1])

def coord_basis(coeff):
    return sorted([((i,),sum(a*b for a,b in zip(z,coeff)),
                    sum(a*b for a,b in zip(z,coeff))) for i,z in enumerate(outer)],
                  reverse=True,key=lambda x:x[1])

@lru_cache(None)
def rank(columns):
    ds=list(range(8))
    def root(i):
        while ds[i]!=i:
            i=ds[i]
        return i
    for c in columns:
        if len(c)==2:
            a,b=map(root,c); ds[a]=b
    components={root(i) for i in range(8)}
    anchored={root(c[0]) for c in columns if len(c)==1}
    return 8-len(components)+len(anchored)

def outerpair(A,B):
    graph=[c for c,_,_ in A+B if len(c)==2]
    assert any(all(outer[i][k]==-outer[j][k] for i,j in graph) for k in range(3))
    def inter(i,j):
        return i+j-rank(tuple(c for c,_,_ in A[:i]+B[:j]))
    return S.expand(sum((inter(i+1,j+1)-inter(i+1,j)-inter(i,j+1)+inter(i,j))*a[2]*b[2]
               for i,a in enumerate(A) for j,b in enumerate(B))/S.Integer(8))

for e,f in combinations(edges,2):
    # The ordering at 1/2 is valid throughout 0 < u,v < 1. At u=0
    # or v=0 it still refines the tied levels, leaving the pairing invariant.
    equal(outerpair(basis(e,1,Q(1,2),u),basis(f,1,Q(1,2),v)),u*v)
    equal(outerpair(basis(e,1,Q(1,2),u),basis(e,1,Q(1,2),v)),1+u*v)
for e in edges:
    for a,b,c in product((Q(0),Q(2,5),Q(1,2),Q(1)),repeat=3):
        co=(a,b,c); j,k=[i for i,q in enumerate(edges) if q!=e]
        equal(outerpair(basis(e,1,Q(1,2),0),coord_basis(co)),min(co[j],co[k]))

def oldcov(a,b):
    return reduce(sum(cov(min(q,s),max(q,s)) for q in labels[a] for s in labels[b]))
def coefficient(label,e):
    ans=0
    for q in labels[label]:
        if q==e: ans+=1
        if q.startswith("C"+e): ans+=Q(1,2)
        if q.startswith("U"+e): ans+=p
    return ans
def minc(a,b):
    order=[0,p,Q(1,2),1]
    return order[min(order.index(a),order.index(b))]
def parity_against(e,mark):
    x,y=[f for f in edges if f!=e]
    return minc(coefficient(mark,x),coefficient(mark,y))

for e in edges:
    name="P_"+e
    phys[name]=physical_par(e); norms[name]=S.Integer(1)
for i,a in enumerate(phys):
    for b in list(phys)[i:]:
        if a in labels and b in labels: continue
        if a in labels: value=parity_against(b[-1],a)
        else: value=S.Integer(int(a==b))
        R=table(phys[a],phys[b]); key=canon(R)
        prev=classes.get(key)
        if prev is None: classes[key]=value,(a,b)
        else: equal(value,prev[0])
        if all(sum(x!=0 for x in col)==1 for col in zip(*R)):
            equal(value,norms[a]);comp+=1
        if a!=b and all(sum(x!=0 for x in row)==1 for row in R):
            equal(value,norms[b]);comp+=1
        if all(R[j][k]*16==sum(R[j])*sum(row0[k] for row0 in R)
                  for j in range(len(R)) for k in range(len(R[0]))):
            equal(value,0);ind+=1
assert len(phys)==90
print(len(phys),"marks",len(phys)*(len(phys)+1)//2,"pairs",len(classes),
      "classes; 0 conflicts;",comp,"comparable and",ind,"independent checks")

# Compound labels are real independent carries: C on (x,e) and P_e
# commute in each spectator fibre, with disjoint centred covariance.
def cpar(e):
    c="C"+e+"1:"
    equal(parity_against(e,c))
    return list(zip(phys[c],physical_par(e)))
A=table(cpar("y"),cpar("z"))
B=table(phys["Cw1:z"],cpar("w"))
assert canon(A)==canon(B)
left=oldcov("Cy1:","Cz1:")+Q(1,4)
right=oldcov("Cw1:z","Cw1:")+parity_against("w","Cw1:z")
equal(left,Q(5,4));equal(right,Q(3,2))
print("equal physical compound tables",A,B,"have covariances",left,right)
