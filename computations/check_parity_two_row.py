#!/usr/bin/env python3
"""Complete four-site, two-row TU high-parity census; two exact SNF algorithms."""
from itertools import combinations, permutations, product
from collections import Counter
from sympy import Matrix,zeros
from check_parity_weighted import high_columns,smith


def manual_smith(M):
    """Integer row/column Euclidean steps, independent of SymPy's SNF."""
    A=[list(map(int,row)) for row in M.tolist()];nr,nc=M.shape;out=[]
    for k in range(min(nr,nc)):
        candidates=[(abs(A[i][j]),i,j) for i in range(k,nr) for j in range(k,nc) if A[i][j]]
        if not candidates:break
        _,i,j=min(candidates);A[k],A[i]=A[i],A[k]
        for row in A:row[k],row[j]=row[j],row[k]
        while True:
            i=next((i for i in range(k+1,nr) if A[i][k]),None)
            if i is not None:
                q=A[i][k]//A[k][k];A[i]=[a-q*b for a,b in zip(A[i],A[k])]
                if A[i][k]:A[k],A[i]=A[i],A[k]
                continue
            j=next((j for j in range(k+1,nc) if A[k][j]),None)
            if j is not None:
                q=A[k][j]//A[k][k]
                for row in A:row[j]-=q*row[k]
                if A[k][j]:
                    for row in A:row[j],row[k]=row[k],row[j]
                continue
            i=next((i for i in range(k+1,nr) if any(A[i][j]%A[k][k] for j in range(k+1,nc))),None)
            if i is None:break
            A[k]=[a+b for a,b in zip(A[k],A[i])]
        out.append(abs(A[k][k]))
    return out


def main():
    es=list(combinations(range(4),2));C=[high_columns(*e,4) for e in es];D=[(1,0),(0,1),(1,1)]
    blocks=[[[Matrix.vstack(*(a*v for a in d)) for v in group] for d in D] for group in C]
    colors=[dict(zip(range(1,4),p))|{0:0,4:4} for p in permutations(range(1,4))]
    sites=[[es.index(tuple(sorted((p[i],p[j])))) for i,j in es] for p in permutations(range(4))]
    todo=set(product(range(5),repeat=6));stats=Counter();count=0;total=0
    while todo:
        profile=min(todo);orbit={tuple(c[profile[g[i]]] for i in range(6)) for c in colors for g in sites}
        assert orbit<=todo;todo-=orbit;total+=len(orbit);cols=[]
        for i,s in enumerate(profile):
            for j in ((0,1) if s==4 else (s-1,) if s else ()):cols+=blocks[i][j]
        M=Matrix.hstack(*cols) if cols else zeros(32,0);S=smith(M)
        assert manual_smith(M)==S and all(x in (1,2) for x in S)
        stats[S.count(2)]+=1;count+=1
    assert total==5**6 and count==218 and [stats[i] for i in range(5)]==[92,74,41,9,2]
    print(f'{total} labeled profiles / {count} orbits. Two exact SNF algorithms agree. Orbit histogram (# twos 0…4): {[stats[i] for i in range(5)]}.')


if __name__=='__main__':main()
