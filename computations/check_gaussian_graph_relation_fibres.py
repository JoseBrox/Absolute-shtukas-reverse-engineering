"""Exact observations on the fixed Gaussian graph circuit."""
from collections import defaultdict
from itertools import product
from math import factorial

u=(3,2,0); v=(0,0,6); g=(3,2,-6)
def d(w,a): return sum(x*y for x,y in zip(w,a))
def label(a): return (2*a[0]+a[2],3*a[1]+a[2])
def cap(w,D): return {a for a in product(*(range(1+D//x) for x in w)) if d(w,a)<=D}
def fibers(S):
    out=defaultdict(list)
    for a in sorted(S):
        out[label(a)].append(a)
    return dict(out)

W=list(product(range(1,4),repeat=3))
for w in W:
    M=max(d(w,u),d(w,v))
    for b in range(26):
        f=fibers(cap(w,b))
        assert all(tuple(y-x for x,y in zip(a,z))==g for q in f.values() for a,z in zip(q,q[1:]))
        assert sum(len(q)-1 for q in f.values())==len(cap(w,b-M))
        if b<2*M:
            assert max(map(len,f.values()))<=2
    assert fibers(cap(w,2*M))[(12,12)]==[(0,0,12),(3,2,6),(6,4,0)]
for w,z in product(W,repeat=2):
    if d(w,u)<d(w,v) and d(z,v)<d(z,u):
        A,B=cap(w,d(w,u)),cap(z,d(z,v))
        assert (set(fibers(A)) & set(fibers(B)))-set(fibers(A&B))=={(6,6)}

S={a for a in cap((1,1,1),12) if a[2]==0 or a[0]==a[1]==0}
for m in [p**h for p in (2,3,5,7,11,13,17,19,23,29,31,37) for h in range(1,8) if p**h<=150]:
    C={a for a in S if tuple(x%m for x in label(a))==(12%m,12%m)}
    assert (C=={(0,0,12),(6,4,0)})==(m>12)
for p,h in product((2,3),range(1,7)):
    m=p**h; t=p**(h-1); fake=(t,0,0) if p==2 else (0,t,0)
    assert label(fake)!=(0,0) and all(j%m==0 for j in label(fake))
    assert min(abs(k) for k in range(-m,m+1) if all((k*a-b)%m==0 for a,b in zip(g,fake)))==t

zero=(0,0); one=(1,0)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def sc(c,a):return c*a[0],c*a[1]
def gp(a,n):
    r=one
    for _ in range(n):
        r=mul(r,a)
    return r
def pm(A,B):
    C=[zero]*(len(A)+len(B)-1)
    for j,a in enumerate(A):
        for k,b in enumerate(B):
            C[j+k]=add(C[j+k],mul(a,b))
    return C
def pp(A,n):
    C=[one]
    for _ in range(n):
        C=pm(C,A)
    return C
for M in (*range(1,16),32):
    F=factorial(M); n=M+1
    E=lambda z:[sc(F//factorial(j),gp(z,j)) for j in range(M+1)]
    A=[sc(F,x) for x in pm(pp(E((2,0)),3),pp(E((0,3)),2))]
    B=pp(E((1,1)),6)
    A += [zero]*(len(B)-len(A))
    P=[add(a,sc(-1,b)) for a,b in zip(A,B)]
    assert all(x==zero for x in P[:n]) and P[n]!=zero
    lead=add(sc(6,gp((1,1),n)),add(sc(-3,gp((2,0),n)),sc(-2,gp((0,3),n))))
    assert sc(factorial(n),P[n])==sc(F**6,lead)
    if M==1:
        assert [x[1] for x in P]==[0,0,6,32,48,24,8]
    if M in (1,32):
        for q in (1,2,3,10,100):
            value=zero
            for x in P:
                value=add(sc(q,value),x)
            assert value!=zero
print('Weighted and mixed supports, label and face losses, and exact Taylor controls passed.')
