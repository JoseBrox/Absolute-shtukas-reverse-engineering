"""Finite master audit of actual module images in the one-token sector."""
from itertools import combinations
from math import gcd
V=tuple(range(4))
sub=[list(combinations(V,k)) for k in range(1,5)]


def basis(I,p,h,fresh):
    N=p**h; k=len(I); other=[j for j in V if j not in I]
    def e(j):return [int(i==j) for i in V]
    if not fresh:
        if k==1:return [[int(x in (*I,j)) for x in V] for j in other]
        if k==2:return [[int(x in I) for x in V],[e(other[0])[x]-e(other[1])[x] for x in V]]
        if k==3:return [[1 if x in I else -1 for x in V]]
        return []
    if k==4:
        u=N//gcd(N,4);j=N//gcd(N,2)
        return [[u,u,u,-u],[0,j,0,-j],[0,0,j,-j]]
    rows=[]; d=other[-1]
    a=[int(x in I) for x in V];a[d]=2-k;rows.append(a)
    for x in other[:-1]:
        a=e(x);a[d]=-1;rows.append(a)
    for x in I[1:]:
        a=e(x);a=[b*N//gcd(N,2) for b in a];a[d]=-N//gcd(N,2);rows.append(a)
    return rows


def img(rows,p,h):
    if not rows:
        return 0
    q=p**h
    rows=[[x%q for x in col] for col in rows]
    n,m=len(rows),len(rows[0])
    def vp(x):
        k=0
        while k<h and x%p==0:
            k+=1
            x//=p
        return k
    out=0
    for s in range(min(n,m)):
        k,i,j=min((vp(rows[i][j]),i,j) for i in range(s,n) for j in range(s,m))
        if k==h:
            break
        rows[s],rows[i]=rows[i],rows[s]
        for row in rows:
            row[s],row[j]=row[j],row[s]
        pk=p**k
        u=pow(rows[s][s]//pk,-1,q)
        rows[s]=[u*x%q for x in rows[s]]
        for i in range(s+1,n):
            t=rows[i][s]//pk
            rows[i]=[(a-t*b)%q for a,b in zip(rows[i],rows[s])]
        out+=h-k
    return out


def check(p,h,fresh):
    B={I:basis(I,p,h,fresh) for S in sub for I in S}
    chain_size=[sum(img(B[I],p,h) for I in S) for S in sub]
    im=[img([g for I in sub[0] for g in B[I]],p,h)]
    for k in range(1,4):
        rows=[]
        for I in sub[k]:
            for g in B[I]:
                a=[[0]*4 for _ in sub[k-1]]
                for i in range(len(I)):
                    K=I[:i]+I[i+1:]
                    a[sub[k-1].index(K)]=[(-1)**i*x for x in g]
                rows.append(sum(a,[]))
        im.append(img(rows,p,h))
    im.append(0)
    return[chain_size[i]-im[i]-im[i+1] for i in range(4)]

for p in (2,3,5,7):
 for h in range(1,6):
    assert check(p,h,False)==([1,1,1,0] if p==2 else [0]*4)
    assert check(p,h,True)==([0,1,0,0] if p==2 and h>1 else [0]*4)
print('40 independent physical/recomputed augmented homology checks.')

# Sign repair on the actual oriented site charts.
from itertools import permutations
def sign(seq):
    return (-1)**sum(a>b for i,a in enumerate(seq) for b in seq[i+1:])

def boundary(chain, faces):
    out={I:[0]*4 for I in faces}
    for I,v in chain.items():
        for j in range(len(I)):
            for k,x in enumerate(v):
                out[I[:j]+I[j+1:]][k]+=(-1)**j*x
    return out

pairs=sub[1]
K={}
for i,j in pairs:
    k,l=[v for v in V if v not in (i,j)]
    K[i,j]=[sign((i,j,k,l))*(int(a==k)-int(a==l)) for a in V]
eta={tuple(i for i in V if i!=m):[(-1)**m*(1 if i!=m else -1) for i in V]
     for m in V}
assert not any(x for v in boundary(K,sub[0]).values() for x in v)
assert boundary(eta,pairs)=={I:[-2*x for x in v] for I,v in K.items()}
for p in permutations(V):
    for I,v in K.items():
        J=tuple(p[i] for i in I)
        w=[0]*4
        for i in V:
            w[p[i]]=sign(J)*v[i]
        assert w==[sign(p)*x for x in K[tuple(sorted(J))]]
print("Integral cycle and signed repair checked for all 24 site permutations.")
