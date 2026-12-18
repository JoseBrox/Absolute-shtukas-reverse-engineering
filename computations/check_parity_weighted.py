#!/usr/bin/env python3
"""Exact CP139 checks, independent of the token-graph proof.

Python 3 and SymPy. Computes integer Smith forms of the actual parity cut
columns for all 64 four-site graphs, the adjacent projector commutator, and
small finite histogram and orientation-cocycle checks. The cyclotomic block
minors themselves are checked independently by cyclotomic_three_color.py.
"""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from random import Random
from sympy import Matrix, ZZ, zeros
from sympy.matrices.normalforms import smith_normal_form


def components(vertices, edges):
    adj={x:[] for x in vertices}
    for x,y in edges: adj[x].append(y);adj[y].append(x)
    color={};count=bip=0
    for x in vertices:
        if x in color:continue
        count+=1;color[x]=0;todo=[x];ok=True
        while todo:
            y=todo.pop()
            for z in adj[y]:
                if z not in color:color[z]=1-color[y];todo.append(z)
                elif color[z]==color[y]:ok=False
        bip+=ok
    return count,bip


def high_columns(i,j,r):
    """Build from the displayed summand lattice, not cokernel relations."""
    cols=[];idx=1<<i;jdx=1<<j
    for s in range(1<<r):
        if s&(idx|jdx):continue
        fiber_top=zeros(1<<r,1);fiber_top[s|idx]=1;fiber_top[s|jdx]=1
        double_top=zeros(1<<r,1);double_top[s|idx|jdx]=1
        cols.extend([fiber_top,double_top])
    return cols


def smith(M):
    if not M.cols:return []
    S=smith_normal_form(M,domain=ZZ)
    return sorted(abs(int(S[i,i])) for i in range(min(S.rows,S.cols)) if S[i,i])


def graph_checks():
    r=4;vs=list(range(r));es=list(combinations(vs,2));N=1<<r
    for mask in range(1<<len(es)):
        G=[e for k,e in enumerate(es) if mask>>k&1];c,b=components(vs,G)
        cols=[v for e in G for v in high_columns(*e,r)];M=Matrix.hstack(*cols) if cols else zeros(N,0)
        assert smith(M)==[1]*(N-(1<<c))+[2]*((1<<c)-(1<<b)),G
    def P(i,j):
        M=zeros(r);M[i,i]=1;M[j,i]=1;return M
    U,V=P(0,1),P(1,2)
    assert U*V==zeros(r) and smith(V*U-U*V)==[1]
    print('64 graph Smith forms and adjacent projector commutator passed.')


def histograms():
    for L in (2,3,4,5,6):
        xs=list(range(1-L,L,2));fib=defaultdict(list)
        for x,y in product(xs,repeat=2):fib[x+y].append((x,y))
        actual=Counter()
        for s,lst in fib.items():
            lst.sort(reverse=True);score=[x for x,y in lst]
            assert [y for x,y in lst]==score[::-1]
            for x,y in zip(score,score[::-1]):assert x+y==s;actual[x,y]+=1
            assert len(lst)<=L
        assert actual==Counter(product(xs,repeat=2)) and len(fib[0])==L
    print('Exact pair histograms and zero-center widths passed for L=2 through 6.')


def orientations():
    E=list(combinations(range(4),2));S=list(permutations(range(4)))
    for f,g in product(S,repeat=2):
        h=tuple(f[g[x]] for x in range(4))
        for i,j in E:
            u,v=sorted((g[i],g[j]));assert (h[i]>h[j])==((g[i]>g[j])^(f[u]>f[v]))
    print('All 3456 S4 composition/edge orientation checks passed.')


def weighted_checks():
    vs=list(range(4));es=list(combinations(vs,2));N=1<<4
    columns=[high_columns(*e,4) for e in es]
    def val(x,p):
        if x==0:return 10000
        j=0
        while x%p==0:x//=p;j+=1
        return j
    def parts(edges):
        sets=[{v} for v in vs]
        for i,j in edges:
            A=next(C for C in sets if i in C); B=next(C for C in sets if j in C)
            if A!=B:sets.remove(A);sets.remove(B);sets.append(A|B)
        return sets
    def check(weights,primes):
        cols=[coeff*x for coeff, group in zip(weights,columns) if coeff for x in group]
        factors=smith(Matrix.hstack(*cols) if cols else zeros(N,0))
        for p in primes:
            predict=0;older=[]
            for t in range(5):
                G=[e for e,w in zip(es,weights) if val(w,p)<=t]
                if p==2:
                    u=0
                    for C in parts(G):
                        cc,bb=components(list(C),[s for s in older if s[0] in C]);u+=(cc==bb)
                else:u=components(vs,G)[1]
                predict+=N-(1<<u)
                actual=sum(max(0,t+1-val(x,p)) for x in factors)
                assert predict==actual,(weights,p,t,predict,actual)
                older=G
    for weights in product((0,1,2),repeat=len(es)):check(weights,(2,))
    rng=Random(138139)
    for _ in range(100):
        check([rng.choice((0,1,-2,3,4,5,6,-8,9,10,12,-18,25,35)) for e in es],(2,3,5,7))
    print('729 exhaustive dyadic and 100 seeded general weight vectors: all 5645 prime-depth lengths agree with integer Smith form.')


if __name__=='__main__':
    graph_checks();histograms();orientations();weighted_checks()
