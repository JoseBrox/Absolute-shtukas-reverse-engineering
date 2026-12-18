#!/usr/bin/env python3
"""Exact six-graph marked ports, two-block mod-3 boundary, and signed escape."""
from itertools import combinations, permutations, product

from sympy import Matrix, ZZ, eye, kronecker_product as kron, zeros
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form

n = 16
i, j, k, l = 8, 4, 2, 1
sites = (i, j, k, l)
colors = [a^b for a,b in combinations(sites,2)]
V=eye(n)
L=eye(4)
rays=(L[:,1],L[:,2],-L[:,1]-L[:,2])
local=[Matrix.hstack(L[:,0],rays[u],rays[v],L[:,3]) for u,v,w in permutations(range(3))]
swap=zeros(n)
for w in range(n): swap[((w&3)<<2)|(w>>2),w]=1
G=[(swap if s else V)*kron(X,Y) for X,Y,s in product(local,local,range(2))]
assert len({tuple(A) for A in G})==72

S=L.copy()
S[1,2]=S[2,2]=-1
TA=L.copy()
TA[1,1]=-1
TA[1,2]=1
SA=kron(S,L)
SB=kron(L,S)
central=L.copy()
central[1,1]=central[2,2]=-1
assert TA*S == central

def read(f):
    return Matrix.vstack(*(V[w,:]+V[w^f,:] for w in range(n) if w<w^f))

def SNF(X):
    A=smith_normal_form(X,domain=ZZ)
    return tuple(abs(int(A[t,t])) for t in range(min(A.shape)) if A[t,t])

f=j^k
Rx=read(f)
R=Matrix.vstack(*(read(f) for f in colors))
P=(Rx*SA)[[0,1],:]
assert P == Rx[[0,1],:] - V[[10,11],:]
assert SNF(R)==(1,)*14+(2,2)
assert SNF(Matrix.vstack(R,P))==(1,)*16

# Actual four antisigned connected orbit inputs, while the two earlier reads stay old.
g,h=i^j,i^k
B=zeros(n,4)
for t in range(4):
    for w,s in [(t,1),(t^g,-1),(t^h,-1),(t^g^h,1)]:
        B[w,t]=s
assert read(g)*B==read(h)*B==zeros(8,4)
assert Rx[:4,:]*B==2*eye(4)
assert (Rx*SA)[:4,:]*B==3*eye(4)
assert (Rx*SA)[4:,:]*B==zeros(4,4)
assert SNF(Rx*B)==(2,)*4 and SNF(Rx*SA*B)==(3,)*4
assert SNF(Matrix.vstack(Rx,Rx*SA)*B)==(1,)*4
assert SNF(R*B)==(1,1,2,2)
assert SNF(Matrix.vstack(R,P)*B)==(1,)*4

# Two mod-3 conserved parity READ rows, with arbitrary actual color and pure transform.
Par=[Matrix([[int(w.bit_count()%2==s) for w in range(n)]]) for s in (0,1)]
parity_tests=0
for f0,A in product(colors,G):
    Rf=read(f0)
    reps=[w for w in range(n) if w<w^f0]
    for s,v in enumerate(Par):
        q=sum((Rf[t,:] for t,w in enumerate(reps) if w.bit_count()%2==s),zeros(1,n))
        assert q==v
        assert all(int(x)%3==0 for x in q*A-v)
        parity_tests+=1
H=Matrix.vstack(Rx,Rx*swap*SB)
assert SNF(H)==(1,)*14+(3,3)
assert SNF(Matrix.vstack(H,P))==(1,)*16
ws=[w for w in range(n) if w<w^f]
quotient=Matrix.hstack(*(V[:,w]-V[:,w^f] for w in ws))
Qx=Rx*swap*SB*quotient
E=[r for r,w in enumerate(ws) if w.bit_count()%2==0]
O=[r for r,w in enumerate(ws) if w.bit_count()%2==1]
assert Qx[E,O]==Qx[O,E]==zeros(4)
assert Qx[E,E].det()==Qx[O,O].det()==-3
assert abs(Matrix.vstack(Qx[[E[r] for r in (0,1,3)],E],(P*quotient)[0,E]).det())==1
assert abs(Matrix.vstack(Qx[[O[r] for r in (0,2,3)],O],(P*quotient)[1,O]).det())==1

# Exact graph-generated separate port bases, checked against actual orbit rows.
U=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
a,b,c=U[:3]
lam=(1,1)
la2=(-2,1)
def mid(u):
    return Matrix([[0,*u,0]])
ex=Matrix([[1,0,0,0]])
def E8(u,v):
    return kron(mid(u),mid(v))
def E9(u,v):
    return kron(ex,ex)+E8(u,v)
def Odd(u,v):
    return kron(mid(u),ex)+kron(ex,mid(v))
orbit={tuple(row) for A in G for f0 in colors for row in (read(f0)*A).tolist()}
pick8=Matrix.vstack(*(E8(x,y) for x,y in [(lam,a),(lam,b),(la2,a),(a,lam)]))
pick9=Matrix.vstack(*(E9(x,y) for x,y in [(a,a),(a,b),(a,c),(b,a),(b,b)]))
pickO=Matrix.vstack(*(Odd(x,y) for x,y in [(a,a),(a,b),(a,c),(b,a)]))
assert all(tuple(row) in orbit for z in (pick8,pick9,pickO) for row in z.tolist())
assert SNF(pick8)==(1,1,1,3)
assert SNF(pick9)==(1,)*5
assert SNF(pickO)==(1,)*4
for A in G:
    for q in (pick8,pick9,pickO):
        assert hermite_normal_form(Matrix.vstack(q,q*A).T)==hermite_normal_form(q.T)
assert SNF(Matrix.vstack(R,pick8,pickO))==SNF(Matrix.vstack(R,pick9,pickO))==(1,)*16

# The signed escape uses a genuine chart transition, not a seventy-third pure element.
cycle=Matrix.hstack(L[:,0],rays[1],rays[2],L[:,3])
assert cycle**3==L
ga=central*cycle
assert (ga-L)[1:3,1:3] == (cycle**2)[1:3,1:3] and abs((ga-L)[1:3,1:3].det())==1
assert tuple(kron(ga,L)) not in {tuple(A) for A in G}
for f0 in (i^k,i^l,j^k,j^l):
    Bx=read(f0)
    assert SNF(Matrix.vstack(Bx,Bx*kron(ga,L)))==(1,)*16

# The actual folded detector support stays a primitive observed submodule after all 72 transforms.
support=Matrix.hstack(*(V[:,w] for w in (5,6,9,10)))
qsec=Matrix.hstack(V[:,5]+V[:,6],V[:,9]+V[:,10])
assert SNF(Rx*support)==(1,)*4
for A in G:
    assert SNF(Rx*A*qsec)==(1,)*2
print(f"{parity_tests} exact mod-3 conserved read tests; actual mixed 2/3 ports, rank-8/rank-9 orbit bases, four signed escapes, and 72 folded support tests passed")
