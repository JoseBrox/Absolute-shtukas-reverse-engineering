"""Exact checks of the marked-configuration motion lattice."""
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random
import sympy as S


def val(n,p):
    n=abs(n); assert n
    v=0
    while n%p==0:n//=p;v+=1
    return v


def forest(m,edges):
    par=list(range(m))
    def root(i):
        while i!=par[i]: i=par[i]
        return i
    for i,j in edges:
        a,b=root(i),root(j)
        if a==b:return False
        par[a]=b
    return True


def check():
    rng=Random(72); cases=0; graph_checks=0
    for m in range(3,8):
        edges=list(combinations(range(m),2))
        trees=[t for t in combinations(edges,m-1) if forest(m,t)] if m<=5 else []
        for p in (2,3,5,7):
            for _ in range(15):
                x=rng.sample(range(1000),m); x=[a-x[0] for a in x]
                v={ij:val(x[ij[1]]-x[ij[0]],p) for ij in edges}; g=min(v.values());e={ij:z-g for ij,z in v.items()}
                st=[]
                for ij in sorted(edges,key=lambda ij:-e[ij]):
                    if forest(m,st+[ij]):st.append(ij)
                assert len(st)==m-1
                mx=sum(e[ij] for ij in st); k=sum(max(0,e[ij]-1) for ij in st)
                if trees:
                    assert mx==max(sum(e[ij] for ij in t) for t in trees)
                    assert k==max(sum(max(0,e[ij]-1) for ij in t) for t in trees)
                correction=0; top=0
                for l in range(1,max(e.values())+1):
                    sizes=[]; seen=set()
                    for i in range(m):
                        if i in seen:continue
                        group={i}|{j for j in range(m) if j!=i and e[tuple(sorted((i,j)))]>=l}
                        assert all(e[ij]>=l for ij in combinations(sorted(group),2))
                        sizes.append(len(group));seen|=group
                    assert sum(z-1 for z in sizes)==sum(e[ij]>=l for ij in st)
                    correction+=sum((z-1)*(z-2)//2 for z in sizes)
                    if l==1:top=m-len(sizes)
                assert sum(e.values())-mx==correction and mx-k==top
                cases+=1
                if trees and p==2:
                    w=[Q(1,(x[j]-x[i])**2) for i,j in edges]
                    D=S.Matrix([[int(j==h)-int(i==h) for h in range(1,m)] for i,j in edges])
                    G=D.T*S.diag(*w)*D
                    expected=sum(product_q(Q(1,(x[j]-x[i])**2) for i,j in t) for t in trees)
                    assert G.det()==expected;graph_checks+=1
    print(cases,'exact local tree-index and cluster checks;',graph_checks,'exact metric determinant checks')


def product_q(a):
    out=Q(1)
    for x in a:out*=x
    return out


if __name__=='__main__':check()
