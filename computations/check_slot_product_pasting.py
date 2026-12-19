"""Exact monic generators, all 64 mask unions and product paste defects."""
from itertools import permutations, product, combinations_with_replacement
from math import gcd

def mul(a,b):
    e,v=a; d,w=b
    return e+d,tuple(x*y for x,y in zip(v,w))
def slots(i,vals,N):
    v=[0]*(2*N); v[2*i:2*i+2]=vals
    return tuple(v)
def ideals(k,n):
    return [gcd(n,6**max(0,(k-j+6)//7)) for j in range(7)]
def show(g,j,n):
    k,v=g
    return tuple(6**((k+((j-k)%7))//7)*x%n for x in v)
def sizes(gens,j,p,h):
    n=p**h; A=[list(show(g,j,n)) for g in gens]
    def val(x):
        if not x:
            return h
        i=0
        while x%p==0:
            x//=p; i+=1
        return i
    out=0
    while A and A[0]:
        v,r,c=min((val(x),i,l) for i,col in enumerate(A) for l,x in enumerate(col))
        if v==h:
            break
        d=p**v; u=pow(A[r][c]//d,-1,n)
        pivot=[u*x%n for x in A.pop(r)]
        A=[[(x-(col[c]//d)*y)%n for l,(x,y) in enumerate(zip(col,pivot)) if l!=c] for col in A]
        out+=h-v
    return out

V=list(permutations(range(4))); root=(5,6,9,10)
E=({6,9},{3,12},{5,10}); W6=(3,5,6,9,10,12)
def w(p,a): return sum(((a>>(3-j))&1)<<(3-p[j]) for j in range(4))
actual=set()
for p in V:
    W=[w(p,z) for z in root]; P=[]
    for j,S in enumerate(E):
        k=tuple(i for i,z in enumerate(W) if z in S)
        if k:
            assert k in ((0,3),(1,2))
            P.append((j,5 if k==(0,3) else 4))
    actual.add(frozenset(P))
assert actual=={frozenset(((j,4),(k,5))) for j in range(3) for k in range(3) if j!=k}
def ncomp(C):
    seen=set(); count=0
    for v in C:
        if v in seen:
            continue
        count+=1; Q=[v]; seen.add(v)
        for t in Q:
            for F in actual:
                if t in F and F<=C:
                    for z in F:
                        if z not in seen:
                            Q.append(z); seen.add(z)
    return count

for p,h in product((2,3,5,7),range(1,5)):
    n=p**h; I={k:ideals(k,n) for k in range(25)}
    J={m:[gcd(n,gcd(2*x,y)) for x,y in zip(I[2*m],I[m+7])] for m in (4,5)}
    if p==2:
        assert J[4]==I[11] and J[5]==I[12]
    if p==3:
        assert J[4]==I[8] and J[5]==I[10]
    if p>3:
        assert J[4]==J[5]==[1]*7
    log=lambda x:next(e for e in range(h+1) if p**e==n//x)
    for M in ((4,5),(4,4,4,5,5,5)):
        N=len(M); sign=[(m,slots(i,(1,-1),N)) for i,m in enumerate(M)]
        b=(7,(0,1)*N); g0=sign+[b]
        G=g0+[mul(s,s) for s in sign]+[mul(s,b) for s in sign]
        for j in range(7):
            assert sizes(G,j,p,h)==sum(log(I[m][j]) for m in M)+log(I[7][j])+sum(log(J[m][j]) for m in M[:-1])
            for u,v in product(G,repeat=2):
                k,z=mul(u,v)
                if k%7!=j:
                    continue
                a=[(6**(k//7)*x)%n for x in z]
                totals=[(a[2*i]+a[2*i+1])%n for i in range(N)]
                assert all(a[2*i]%I[m][j]==0 and totals[i]%J[m][j]==0 for i,m in enumerate(M))
        for d in (2,3,4):
            gens=[]
            for items in combinations_with_replacement(g0,d):
                v=items[0]
                for a in items[1:]:
                    v=mul(v,a)
                gens.append(v)
            for j in range(7):
                assert sizes(gens,j,p,h)==sum(log(I[d*m][j])+log(I[(d-1)*m+7][j]) for m in M)
    for j in range(7):
        a,b,c0=log(I[7][j]),log(J[4][j]),log(J[5][j])
        for z in range(64):
            S={w for i,w in enumerate(W6) if z>>i&1}
            c=sum(F<=S for F in E)
            cp=ncomp({(i,m) for i,F in enumerate(E) if F<=S for m in (4,5)})
            local=cp*a+(2*c-cp)*b
            global0=a+c*b+(c-1)*c0 if c else 0
            assert local-global0==(0,a-b,a-c0,2*(b-c0))[c]
    if p in (2,3):
        k=11 if p==2 else 8; j=k%7; x=6**(k//7)%n
        assert (x!=0)==(h>=2) and x%J[4][j]==0 and (x%J[5][j]!=0)==(h>=2)
    if p==2:
        assert 3%I[4][4]==0 and 3%I[5][4]!=0 and 6%I[7][4]==0
print('24 actual states; exact algebra spans; degrees 2–4; 7168 finite mask controls and sharp long layers.')
