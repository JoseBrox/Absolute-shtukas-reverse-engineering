#!/usr/bin/env python3
"""Check finite tap translations and character controls for AP27CQ."""
from itertools import product, permutations

def parity(a): return a.bit_count() & 1
def bit_at(w,n,i,j): return parity(((w >> (2*i)) & 3) & j)
def tap(w,n,ordered_frame,m):
    return tuple(bit_at(w,n,i,j) for i in range(n) for j in ordered_frame[:m])
def xor(a,b): return tuple(t^s for t,s in zip(a,b))
def rank(A):
    a=[[x%3 for x in row] for row in A]; k=0
    for j in range(len(a[0])):
        pi=next((i for i in range(k,len(a)) if a[i][j]),None)
        if pi is None: continue
        a[k],a[pi]=a[pi],a[k]; u=pow(a[k][j],-1,3)
        a[k]=[u*x%3 for x in a[k]]
        for i in range(k+1,len(a)):
            t=a[i][j]; a[i]=[(x-t*y)%3 for x,y in zip(a[i],a[k])]
        k+=1
    return k
def mm(A,B): return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def tor(A): return [list(row) for row in zip(*A)]

N=0; chars=0
for n in (1,2,3):
    d=4**n
    for frame,m,w,i in product(permutations((1,2,3),2), (0,1,2), range(d), range(2*n)):
        g=1<<i
        assert tap(w^g,n,frame,m)==xor(tap(w,n,frame,m),tap(g,n,frame,m))
        N+=1
    W=[[(-1 if parity(k&w) else 1) for w in range(d)] for k in range(d)]
    assert mm(W,tor(W))==[[d*(i==j) for j in range(d)] for i in range(d)]
    assert rank(W)==d
    chars+=d
assert all(not ((a+b)==(b+c)==(a+c)==1) for a,b,c in product(range(2),repeat=3))
for r in (1,2,3):
    m=2*r
    I=[[int(i==j) for j in range(m)] for i in range(m)]
    E=[[int(i==j and i%2==0)-int(i%2==0 and i+1==j) for j in range(m)] for i in range(m)]
    F=[[int(i==j and i%2==1) for j in range(m)] for i in range(m)]
    U=[[[int(i%2==k and i//2==j) for j in range(r)] for i in range(m)] for k in range(2)]
    U.append([[U[0][i][j]+U[1][i][j] for j in range(r)] for i in range(m)])
    assert all(rank([a+b for a,b in zip(u,v)])==m for u,v in permutations(U,2))
    assert mm(E,E)==E and mm(F,F)==F
    assert not any(sum(map(abs,row)) for row in mm(F,E))
    assert rank(mm(E,F))==r
print(f"{N} exact original tap translations; {chars} integral Walsh rows remain a basis mod 3.")
print("Single-character zero-triple obstruction and sharp repeated-character crossing at ranks 1, 2, 3: PASS.")
