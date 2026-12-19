"""Exact setwise incidence and chart-parallel intersection controls."""
from collections import defaultdict
from itertools import permutations, product
from math import gcd,lcm

ID=tuple(range(4)); V=list(permutations(ID)); root=(5,6,9,10)
M=('01|23','02|13','03|12'); E=((6,9),(3,12),(5,10))
def compose(p,q): return tuple(p[i] for i in q)
def w(p,a): return sum(((a>>(3-j))&1)<<(3-p[j]) for j in ID)
W={p:tuple(w(p,a) for a in root) for p in V}
def matching(p): return M.index('|'.join(sorted(''.join(map(str,sorted(q))) for q in (p[:2],p[2:]))))
def mark(p,j):
    k=tuple(i for i,a in enumerate(W[p]) if a in E[j])
    assert k in ((0,3),(1,2))
    return (5 if k==(0,3) else 4,k,W[p][k[0]]==E[j][0])
port={}
for p in V:
    j=matching(p)
    for k in ((j-1)%3,j):
        m,_,pos=mark(p,k); port[p,m]=(k,pos)
assert len(port)==48
edges=[]
for p in V:
    j=matching(p)
    for a in V:
        q=compose(a,p)
        if matching(q)!=(j+1)%3 or {w(a,b) for b in E[j]}!=set(E[j]):
            continue
        m,k,pos=mark(p,j); n,l,qos=mark(q,j); rev=w(a,E[j][0])!=E[j][0]
        assert (m,k)==(n,l) and (pos!=qos)==rev
        assert tuple(w(a,W[p][i]) for i in k)==tuple(W[q][i] for i in k)
        p0,p1=(W[p].index(b) for b in E[j]); q0,q1=(W[q].index(b) for b in E[j])
        assert (p0,p1)==((q1,q0) if rev else (q0,q1))
        assert not rev or (p0%2,p0//2)==(1-q0%2,1-q0//2)
        edges.append((p,q,m,j,rev,pos))
assert len(edges)==96 and sum(e[4] for e in edges)==48
T=defaultdict(list)
for p,q,m,j,r,o in edges:
    T[j,m].append((p,q,r,o))
assert len(T)==6
for B in T.values():
    a={p for p,_,_,_ in B}; b={q for _,q,_,_ in B}
    assert len(a)==len(b)==4 and {(p,q) for p,q,_,_ in B}==set(product(a,b))
    assert {o:sum(not r and t==o for _,_,r,t in B) for o in (False,True)}=={False:4,True:4}
def forest(E):
    labels={}
    def fid(v):
        while v in labels:
            v=labels[v]
        return v
    extra=[]
    for i,(p,q,*_) in enumerate(E):
        a,b=fid(p),fid(q)
        if a==b:
            extra.append(i)
        else:
            labels[a]=b
    return extra
def extra(B):
    k=4 if len(B[0])==6 else 2
    old=[e for e in B if not e[k]]; new=[e for e in B if e[k]]
    ans=forest(old+new)
    assert [i for i in ans if i<len(old)]==forest(old)
    return sum(i<len(old) for i in ans),sum(i>=len(old) for i in ans)
assert extra(edges)==(25,48) and all(extra(B)==(2,7) for B in T.values())
assert any(e[:5]==(ID,(1,3,0,2),4,0,True) for e in edges)

def U(x,n): return ((6*x[-1])%n,)+x[:-1]
def masks(m,n):
    d=[n]*7
    for j in range(7):
        a=tuple(int(i==j) for i in range(7))
        for _ in range(m):
            a=U(a,n)
        for i,x in enumerate(a):
            d[i]=gcd(d[i],x)
    return d
def h(p,s,l,B,n):
    s=s if port[p,4][1] else (B-s)%n
    l=l if port[p,5][1] else (B-l)%n
    return dict(zip(W[p],(l,s,(B-s)%n,(B-l)%n)))
def column(v,k,z,n):
    src=h(v,z if k==4 else 0,z if k==5 else 0,z if k==7 else 0,n)
    for p,q,m,j,_,_ in edges:
        sig=int(p==v)-int(q==v)
        a,b=(src.get(w0,0)*sig%n for w0 in E[j])
        assert (a,(a+b)%n)==((sig*z if k==m else 0)%n,(sig*z if k==7 else 0)%n)
for p,d in product((2,3,5,7),range(1,5)):
    n=p**d; D={m:masks(m,n) for m in (4,5,7)}
    for j in range(7):
        for v,m in product(V,D):
            column(v,m,D[m][j]%n,n)
        A,L,B=(D[k][j] for k in (4,5,7))
        z=[x for x in range(0,n,L) if (2*x)%B==0]
        k=[x for x in range(0,n,A) if (2*x)%n==0]
        assert z==list(range(0,n,gcd(B,3*L))) and k==list(range(0,n,lcm(A,n//gcd(2,n))))
    logs=lambda z:next(k for k in range(d+1) if p**k==z)
    A,L,B=(sum(logs(n//x) for x in D[k]) for k in (4,5,7))
    assert 3*A+3*L+B==49*d-(34 if p<4 else 0)
    assert 27*A+27*L+73*B==889*d-(754 if p<4 else 0)
    J=sum(logs(n//gcd(b,3*l)) for l,b in zip(D[5],D[7]))
    K=sum(logs(n//lcm(a,n//gcd(2,n))) for a in D[4])
    assert J+K==((5 if d==1 else 7*d+2) if p==2 else 7*(d-1) if p==3 else 7*d)
print('96 marked arrows (48 reverse); six K4,4; 8064 physical columns and 112 intersection masks.')
