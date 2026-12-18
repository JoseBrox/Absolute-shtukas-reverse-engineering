#!/usr/bin/env python3
"""Full 72 family: exact aliases and actual flag overlap criteria."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
import sympy as S

V=list(product((-1,1),repeat=4)); ix={w:j for j,w in enumerate(V)}
sites=tuple(range(4)); A=(0,1);B=(2,3); AB={A,B}
def subsets(T):return [r for k in range(len(T)+1) for r in combinations(T,k)]
M={}
for I in subsets(sites)[1:]:M["B",I]=[tuple(w[j] for j in I) for w in V]
for i,j in combinations(sites,2):
    carry=subsets(tuple(k for k in sites if k not in (i,j)))
    for a,b in product((-1,1),repeat=2):
        for C in carry:M["U",i,j,a,b,C]=[(int(w[i]==a and w[j]==b),*(w[k] for k in C)) for w in V]
    for (u,v),a in product(((i,j),(j,i)),(-1,1)):
        for C in carry:M["C",u,v,a,C]=[(w[u],w[v] if w[u]==a else 0,*(w[k] for k in C)) for w in V]
for (i,j),(k,l) in ((A,B),(B,A)):
    for a,b in product((-1,1),repeat=2):
        M["UP",i,j,a,b]=[(int(w[i]==a and w[j]==b),w[k]*w[l]) for w in V]
    M["P",i,j]=[w[i]*w[j] for w in V]
    for C in subsets((k,l))[1:]:
        M["PB",i,j,C]=[(w[i]*w[j],*(w[k] for k in C)) for w in V]
M["PP",]=[(w[0]*w[1],w[2]*w[3]) for w in V]
def part(X):
    seen={};return tuple(seen.setdefault(x,len(seen)) for x in X)
old={part(X):z for z,X in M.items()}
assert len(old)==len(M)==224

S3=tuple(permutations(range(3))); id0=(0,1,2)
T0=(0,2,1); T1=(2,1,0); W0=(1,0,2)
basisv=(S.Matrix([1,0]),S.Matrix([0,1]),S.Matrix([-1,-1]))
oldrho={g:S.Matrix.hstack(basisv[g[0]],basisv[g[1]]) for g in S3}
def parity(g):return (-1)**sum(g[i]>g[j] for i in range(3) for j in range(i+1,3))
rho={g:parity(g)*M0 for g,M0 in oldrho.items()}
def coord(g,w,i,j):
    f=(w[i],w[j],w[i]*w[j])
    return f[g[0]],f[g[1]]
def alias(g,h,z):
    return old.get(part([M[z][ix[coord(g,w,0,1)+coord(h,w,2,3)]] for w in V]))
def coeff(z):
    _,i,j,a,C=z
    return tuple(Q(1) if k==i or k in C else Q(1,2) if k==j else 0 for k in sites)

def local_grade_ok(g,u,v,i,j):
    x,y=u[i],u[j];a,b=v[i],v[j]
    if x+y!=a+b or abs(x-y)!=abs(a-b):return False
    return x==y or g[int(x<y)]==int(a<b)

def own_stab(g,s,t):
    # Same phase: after removing common gauge, the two nonzero
    # source-to-low deviations (when present) are primitive units.
    S0=S.diag(int(s<0),int(t<0))
    return S0*rho[g]==S0

def classification(g,h,z):
    a=alias(g,h,z)
    if a is None:return "not physical alias"
    if z[0] in ("B","PB","P","PP"):
        assert a[0] in ("B","PB","P","PP")
        return "pure"
    if z[0]=="C":
        assert a[0]=="C"
        if z[:4]!=a[:4]:return "split residue tag changes"
        u,v=coeff(z),coeff(a)
        if not local_grade_ok(g,u,v,0,1) or not local_grade_ok(h,u,v,2,3):
            return "split local grade changes"
        return "same split"
    assert z[0] in ("U","UP") and a[0] in ("U","UP")
    if z[1:5]!=a[1:5]:return "singleton residual tag changes"
    if z[1:3] in AB:
        G=g if z[1:3]==A else h
        return "same own singleton/carry" if own_stab(G,z[3],z[4]) else "own shear changes"
    assert z[0]==a[0]=="U" and z[5]==a[5]
    for i,G in ((z[1],g),(z[2],h)):
        j=i^1
        assert (G==id0 or (G==(T0 if i%2==0 else T1) and j not in z[5])),(g,h,z,a)
    return "same cross singleton/carry"

for g in S3:
    for s,t in product((-1,1),repeat=2):
        wanted=(g==id0 or (s==1 and t==1) or (s==1 and g==T0) or (t==1 and g==T1))
        assert own_stab(g,s,t)==wanted
        # The test also works at all residue primes, since nonzero row
        # differences include a unit (the statuses contribute unit scalars).
        d=S.diag(int(s<0),int(t<0))*(rho[g]-S.eye(2))
        assert not any(d) or any(abs(v)==1 for v in d)

def res(g,h):
    return {z:alias(g,h,z) for z in M if classification(g,h,z).startswith("same") or classification(g,h,z)=="pure"}
def fin(g,h):
    C=Counter(classification(g,h,z) for z in M)
    return 224-C["not physical alias"],len(res(g,h))
mat=[[fin(g,h) for h in S3] for g in S3]
for j,g in enumerate(S3):print(g,mat[j])
print("ordered S3 local matrices",S3)
print("actual common distribution",dict(Counter(f[1] for row in mat for f in row)))
assert fin(id0,id0)==(224,224)
assert fin(T0,id0)==fin(id0,T0)==(132,122)
assert fin(T0,T0)==(96,76)
# Three-cycle, swaps and the freely allowed aliases are not conflated
# with actual common marks.
for g,h in product(S3,repeat=2):
    invg=tuple(g.index(i) for i in range(3))
    invh=tuple(h.index(i) for i in range(3))
    assert {v:u for u,v in res(g,h).items()}==res(invg,invh)

I=set.intersection(*(set(res(g,h)) for g,h in product(S3,repeat=2)))
expected={m for m in M if m[0] in ("B","P","PB","PP") or (m[0] in ("U","UP") and m[1:3] in AB and m[3:5]==(1,1))}
assert I==expected and len(I)==34
assert Counter(f[1] for row in mat for f in row)=={224:1,122:4,76:4,65:2,61:4,47:4,45:8,34:9}
print("36 distinct chart images; universal embedded named intersection = pure 24 + ten ++ views")
