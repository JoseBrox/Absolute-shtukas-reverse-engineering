#!/usr/bin/env python3
"""Exact signed graph observers on the common products and active receiver."""
from itertools import product, combinations
from sympy import Matrix, ZZ, eye, zeros, kronecker_product
from sympy.matrices.normalforms import smith_normal_form

T0=Matrix([[-1,1],[0,1]])
T1=Matrix([[1,0],[1,-1]])
T=[eye(2),T0,T1,T0*T1,T1*T0,T0*T1*T0]
G=[kronecker_product(t,t) for t in T]
r=Matrix([[0,1,0,1]])
s=Matrix([2,1,1,2])
rs=Matrix([[0,0,1,1]])
def smith(A):
    if not A.rows or not A.cols: return ()
    return tuple(abs(int(a)) for a in smith_normal_form(A,domain=ZZ).diagonal() if a)
fixed=Matrix.vstack(*(g-eye(4) for g in G))
assert smith(fixed)==(1,1,1) and fixed*s==zeros(fixed.rows,1)
assert r*s==rs*s==Matrix([3])
assert smith(Matrix.vstack(*(r*g for g in G)))==(1,1,3,3)
M=Matrix.vstack(r,r*G[1],r*G[2],rs*G[3])
assert abs(M.det())==3 and smith(M)==(1,1,1,3)
assert r*G[2].T==Matrix([[0,-1,0,0]]) and (r*G[2].T*s)[0]==-1
assert smith(Matrix.vstack(M,r*G[2].T))==(1,1,1,1)
rays=[Matrix([1,0]),Matrix([0,1]),Matrix([1,1])]
for i,j in product(range(3),repeat=2):
    if i==j: continue
    E=Matrix.hstack(rays[i],rays[j]); P=E*Matrix([[1,0],[0,0]])*E.inv()
    M0=kronecker_product(P,eye(2))
    assert smith(M*kronecker_product(rays[i],eye(2)))==(1,1)
    assert any(int(x)%3 for x in M*M0*s)
    assert all(int(x)%3==0 for x in M*s)
    # A true quotient along the other ray has genuine residual blind input.
    quo=kronecker_product(E.inv()[0,:],eye(2))
    assert any(int(x)%3 for x in quo*s)

# 16 words with arbitrary signed coefficients and changed lane indices on
# CP276-type singly-middle to doubly-extreme target supports. Nonzero
# gauge entries are units in this exact sample; proofs use the actual O
# unit statuses. Two lanes suffice to test nontrivial scatter of the rows.
N=2
V=16*N
I=eye(V)
def middle(i): return i in (1,2)
def ind(a,b,n): return ((a<<2)|b)*N+n
def AM(w): return middle((w//N)>>2)
def BM(w): return middle((w//N)&3)
S=I.copy()
for wt in (0,3):
    for mid in (1,2):
        S[ind(3,wt,mid%2),ind(mid,wt,0)]+=(-1)**mid
        idx=int(wt==0)
        S[ind(wt,3,mid%2),ind(wt,mid,idx)]+=(-1)**mid
# Remove one coinciding target in this small synthesized example, retaining
# one actual unit target per column and disjoint supports as in the ledger.
for i in range(V):
    if sum(S[i,j]!=0 for j in range(V) if j!=i)>1:
        row=[j for j in range(V) if j!=i and S[i,j]!=0]
        for j in row[1:]:S[i,j]=0
Si=S.inv()
E=Matrix.diag(*(int(not AM(w)) for w in range(V)))
P=S*E*Si
assert P*P==P
# Use genuine local extremes-fixed signed actions, extending 2x2 middles.
I4=eye(4)
Ta=I4.copy(); Ta[1:3,1:3]=T0
Tb=I4.copy(); Tb[1:3,1:3]=T1
for t,f in [(Ta,I4),(Tb,I4),(I4,Ta),(I4,Tb)]:
    G0=S*kronecker_product(t,f,eye(N))*Si
    assert P*G0==G0*P

def matches(f):
    return [(w*N+j,(w^f)*N+j) for w in range(16) if w<w^f for j in range(N)]
def graph(E):
    return Matrix([[int(w in pair) for w in range(V)] for pair in E])
cuts=[]
# coordinate cuts scalar on paired middle subcells, as for the common
# product; also include arbitrary gauge-diagonal coarse controls.
import random
rng=random.Random(631)
for i in range(35):
    mask=set()
    for a,b,n in product((0,1,3),(0,1,3),range(N)):
        if rng.randrange(3-i%2)==0:
            mask |= {ind(t,u,n) for t,u in product((1,2) if a==1 else (a,), (1,2) if b==1 else (b,))}
    cuts.append(mask)
for i in range(14):
    cuts.append({j for j in range(V) if rng.randrange(2)})
cuts.extend([set(),set(range(V))])
lc=0
for f in (5,6,9,10):
    edges=matches(f)
    R=graph(edges)
    assert abs(Matrix.vstack(R,R*P).det())==1
    assert abs(Matrix.vstack(R,R*P.T).det())==1
    for C in cuts:
        D=[i for i,(a,b) in enumerate(edges) if AM(a)==BM(a)]
        N0=[i for i in D if not any(w in C for w in edges[i])]
        d2=sum(all(w in C for w in edges[i]) for i in D)
        A=R*S
        s0=sum(all(w in C for w in pair) and
               all(A[i,pair[0]]==A[i,pair[1]] for i in N0)
               for j,pair in enumerate(edges) if j not in D)
        assert smith(A[:,sorted(C)])==(1,)*(len(C)-d2-s0)
        lc+=1
print(lc,"exact gauge-cut Smith/rank cases; 8 primitive two-sector observers; active private exact 3 and both polar repairs")
