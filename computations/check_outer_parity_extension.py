"""Exact physical tables and rank ledger for naive outer parity carries."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product

letters=list(product((-1,1),repeat=4))
def sig_pair(alt,bias):
    out=[]
    for x,y,z,w in letters:
        if not alt:
            a=(x,y if x==bias else 0,z)
            b=(x,y if x==bias else 0,w)
        else:
            a=(x,y if x==bias else 0,z*w)
            b=(x,z if x==bias else 0,y*w)
        out.append((a,b))
    cnt=Counter(out)
    return tuple(tuple(cnt[u,v] for v in sorted(set(z[1] for z in out)))
                 for u in sorted(set(z[0] for z in out)))
def canon(t):
    return min(tuple(sorted(tuple(row[j] for j in pi) for row in t))
               for pi in permutations(range(len(t[0]))))
for sign in (-1,1):
    assert canon(sig_pair(False,sign))==canon(sig_pair(True,sign))

states=list(product((-1,1),repeat=3))
def row(i):
    return [int(j==i) for j in range(8)]


def flag(rest,a,b):
    items=[]
    for i,x in enumerate(states):
        v=row(i)
        if x[a]==1 and x[b]==-1:
            swapped=list(x);swapped[a],swapped[b]=-1,1
            v[states.index(tuple(swapped))]+=1
        items.append((F(x[rest],2)+(1 if x[a]==1 else -1),v))
    return items


def cut(A,l):
    return [v for x,v in A if x>=l]


def rank(cols):
    A=[list(map(F,r)) for r in zip(*cols)]
    k=0
    for j in range(len(cols)):
        n=next((i for i in range(k,len(A)) if A[i][j]),None)
        if n is None:continue
        A[n],A[k]=A[k],A[n]
        for i in range(k+1,len(A)):
            q=A[i][j]/A[k][j]
            for h in range(j,len(cols)):
                A[i][h]-=q*A[k][h]
        k+=1
        if k==len(A):break
    return k

lev=(F(3,2),F(1,2),F(-1,2))
A=[cut(flag(0,1,2),l) for l in lev]
B=[cut(flag(1,0,2),l) for l in lev]
M=[[len(a)+len(b)-rank(a+b) for b in B] for a in A]
assert M==[[1,1,2],[1,2,3],[2,3,5]]
assert sum((F(u,8)-F((i+1)*(j+1),16) for i,row in enumerate(M) for j,u in enumerate(row)),F(0))==F(1,4)
print("Equal four-bit tables, primitive parity cut rank ledger and 3/2 vs 5/4 witness verified.")
