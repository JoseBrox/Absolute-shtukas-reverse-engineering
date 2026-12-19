"""Exact fixed/transported support tests on the marked literal atlas."""
from itertools import permutations, product
from math import gcd

ID=tuple(range(4)); V=list(permutations(ID)); W0=(5,6,9,10)
W6=(3,5,6,9,10,12); E=({6,9},{3,12},{5,10})
def bit(w,i): return (w>>(3-i))&1
def word(p,w): return sum(bit(w,j)<<(3-p[j]) for j in ID)
W={p:tuple(word(p,w) for w in W0) for p in V}
def cpl(p,q): return tuple(p[i] for i in q)
mask0={w for w in W6 if bit(w,0)}; mask3={w for w in W6 if bit(w,3)}
assert mask0=={9,10,12} and mask3=={3,5,9} and mask0&mask3=={9}

def ports(p):
    for j,S in enumerate(E):
        idx=[i for i,w in enumerate(W[p]) if w in S]
        if idx:
            assert idx in ([0,3],[1,2])
            yield (j,5 if idx==[0,3] else 4),(W[p][idx[0]],W[p][idx[1]])
P={p:dict(ports(p)) for p in V}
actual={frozenset(P[p]) for p in V}
assert actual=={frozenset(((j,4),(k,5))) for j in range(3) for k in range(3) if j!=k}
for lam in product((-1,0,1),repeat=4):
    if lam==(-1,)*4:
        continue
    S={w for w in W6 if all(e==-1 or bit(w,j)==e for j,e in enumerate(lam))}
    assert all(len(S&F)<=1 for F in E)

def components(C,adj):
    label={}
    for v in C:
        if v in label:
            continue
        Q=[v]; label[v]=v
        for p in Q:
            for F in adj:
                if p in F:
                    for q in F:
                        if q not in label:
                            label[q]=v; Q.append(q)
    return label
def masks(k,n):
    out=[n]*7
    for j in range(7):
        a=tuple(int(i==j) for i in range(7))
        for _ in range(k):
            a=((6*a[-1])%n,)+a[:-1]
        for i,b in enumerate(a):
            out[i]=gcd(out[i],b)
    return out
def mk(P,N,s,n):
    h={}
    for (j,m),words in P.items():
        w,z=words
        x=N.get((j,m,w),(s-N.get((j,m,z),s))%n)
        h[w],h[z]=x,(s-x)%n
        assert all(h[v]==N[j,m,v] for v in words if (j,m,v) in N)
    return h
def tot(j,m,N,n): return sum(N[j,m,w] for w in E[j])%n

for Z in range(64):
    S={w for i,w in enumerate(W6) if Z>>i&1}
    full={j for j in range(3) if E[j]<=S}; c=len(full)
    nodes=set(product(full,(4,5)))
    C=components(nodes,{F for F in actual if F<=nodes})
    assert len(set(C.values()))==[0,2,2,1][c]
    for n in (4,9):
        B={k:6%n if C[k]==C[min(C)] else 0 for k in C}
        N={(j,m,w): int(j in full and w==max(E[j]))*B.get((j,m),0)
           for j,m in product(range(3),(4,5)) for w in E[j]&S}
        for p in V:
            tt={tot(j,m,N,n) for j,m in P[p] if j in full}
            assert len(tt)<=1
            mk(P[p],N,next(iter(tt),0),n)
        assert (len(set(tot(j,m,N,n) for j,m in nodes))>1)==(c in (1,2))

def drop(H,keep): return {tuple(x if i in keep else 0 for i,x in enumerate(v)) for v in H}
def strict(H,keep): return {v for v in H if all(not x or i in keep for i,x in enumerate(v))}
Z=(0,)*4
for n in (2,3,4,9,5):
    D={m:masks(m,n) for m in (4,5,7)}
    for j in range(7):
        A,L,B=(range(0,n,D[m][j]) for m in (4,5,7))
        H={(l,a,(b-a)%n,(b-l)%n) for a,l,b in product(A,L,B)}
        for p in V:
            for C0,C3 in ((mask0,mask3),({word(p,w) for w in mask0},{word(p,w) for w in mask3})):
                K0={i for i,w in enumerate(W[p]) if w in C0}
                K3={i for i,w in enumerate(W[p]) if w in C3}
                J=K0&K3
                if J:
                    i=next(iter(J))
                    lifted={tuple(b if k==i else 0 for k in range(4)) for b in B}
                    wide={tuple(b if k==i else 0 for k in range(4)) for b in (L if i in (0,3) else A)}
                else:
                    lifted=wide={Z}
                assert drop(drop(H,K0),K3)==drop(drop(H,K3),K0)==wide
                assert strict(strict(H,K0),K3)==strict(strict(H,K3),K0)=={Z}
                assert drop(strict(H,K0),K3)==drop(strict(H,K3),K0)==lifted
                assert strict(drop(H,K0),K3)==strict(drop(H,K3),K0)==wide

M0=(0,1,2,3); N0=(0,2,1,3); K0=(0,3,1,2)
M1=(0,1,3,2); N1=(0,2,3,1); Nrev=(1,3,0,2)
assert (cpl((0,1,3,2),N0),cpl((0,3,2,1),K0),cpl((0,2,1,3),M1))==(K0,M1,N1)
assert W[N0][0]==W[K0][0]==3 and W[M1][0]==W[N1][0]==6 and W[K0][1]==W[M1][1]==5
for n in (2,3,4,9,5):
    z=6%n
    v1={(0,4,6):0,(0,4,9):z,(0,5,6):0,(0,5,9):0,(1,5,12):0,(2,4,10):0}
    assert (mk(P[N0],v1,z,n)[3]-mk(P[K0],v1,0,n)[3])%n==z
    v2={(1,5,3):0,(1,5,12):z,(2,4,5):0,(2,4,10):0,(0,5,9):0}
    assert (mk(P[N1],v2,z,n)[6]-mk(P[M1],v2,0,n)[6])%n==z
assert W[M0][2]==9 and W[Nrev][2]==6 and word(Nrev,9)==6
assert (set(W[Nrev])&mask0&mask3)=={9}
print('24 actual states; all 64 mask unions; 80 nonempty bit prescriptions; 1680 finite ordered-cut cases and named pivots.')
