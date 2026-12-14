# CP-A60: exact restricted last-coordinate ray readout and low-base obstruction.
# Reuses the actual A57 marked octic table and A58 W[3] witness.
import sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(root/'CP-A58'),str(root/'CP-A57')]
from relations import rho, bp, eps, P1, Pinv, mm, det, AV, steps
from itertools import product
from collections import Counter
import numpy as np
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form
from math import lcm

I=(1,0,0,1)
E=np.eye(5,dtype=np.int64)
Hmods=np.array([16,32,64,256,32])
p3=P1[3]
def row(g):return p3@(rho(g,256)-E)%256

# The exact actual commutator test of A299.
for n,m,expected in [(2,128,64),(4,256,128)]:
    z=row((1,0,2*n,1))
    assert np.all(z*np.array([4,16,16,16,8])%m==0)
    assert int(z[2]*8%m)==expected
    print('COMM',n,'row256',z.tolist(),'modulus',m,'value',expected)

W4=np.array([1,8,8,8,4],dtype=np.int64)
for g in [(1,0,2,1),(-1,0,0,1),(5,0,0,1),(1,0,0,5),(1,2,0,1)]:
    assert np.all(rho(g,256)*W4[None,:]%W4[:,None]==0)
for g in [(33,0,0,1),(1,32,0,1),(1,0,32,1),(1,0,0,33)]:
    assert np.all(row(g)*W4%256==0)

WR=[]
for i,s in enumerate(steps):
    k=np.zeros(6,dtype=np.int64);k[i]=s;WR.append(bp(I,k))
WR=np.array(WR)
assert WR.tolist()==[[8,0,0,0,24],[0,0,16,0,8],[8,0,16,0,0],[4,0,24,0,0],[8,0,16,0,8],[4,0,8,0,16]]
assert np.all(WR%W4==0) and np.all(WR@p3%16==0)
print('WR',WR.tolist())

H=[g for g in product(range(1,32,2),range(0,32,2),range(0,32,16),range(1,32,4)) if g[0]*(g[1]+g[3])%8==1]
idx={g:i for i,g in enumerate(H)}
V=np.array([bp(g,eps(g)) for g in H])
R=np.array([row(g) for g in H])
assert len(H)==1024 and np.all(V%W4==0)
assert np.all(R@WR.T%256==0) and np.all(R*32%256==0)
C=R@V.T%256
assert np.all(C%64==0)
J=[g for g in H if g[0]%8 in (1,7) and g[3]%8==1]
jj=[idx[g] for g in J]
assert len(J)==256 and np.all(C[np.ix_(jj,jj)]==0) and np.all(V[jj]@p3%16==0)
G16=list(product(range(1,16,2),range(0,16,2),range(0,16,2),range(1,16,4)))
J16=[g for g in G16 if g[2]==0 and g[0]%8 in (1,7) and g[3]%8==1 and (g[1]-g[0]+1)%8==0]
assert len(J16)==16 and {tuple(x%16 for x in g) for g in J}==set(J16)
print('H32',len(H),'J32',len(J),'J16',len(J16),'field degree',len(G16)//len(J16))
print('defect table',dict(sorted(Counter((C//64).ravel().tolist()).items())),'J pair checks',len(J)**2,'p3 lower values',sorted(set((V[jj]@p3%32).tolist())))

# Full finite H group and central-extension relation diagnostics.
# This is a bounded test on these finite subgroups, not a global no-go.
gs0=[(1,0,16,1),(31,30,0,1),(5,20,0,1),(1,4,0,5),(1,8,0,1)]
char={I:0};q=[I]
for g in q:
    for j,h in enumerate(gs0):
        w=mm(g,h,32);v=char[g]^(1<<j)
        if w not in char:char[w]=v;q.append(w)
        else:assert char[w]==v
assert len(q)==len(H) and len(set(char.values()))==32
def central_order(K,m):
    S={I};gs=[]
    for h in sorted(K):
        if h in S:continue
        gs.append(h);q=list(S)
        for g in q:
            for a in gs:
                w=mm(g,a,m)
                if w not in S:S.add(w);q.append(w)
        assert S<=K
    assert S==K
    r=len(gs);e=np.eye(r,dtype=np.int64);q=[I];data={I:(np.zeros(r,dtype=np.int64),0)};rels=set()
    for g in q:
        v,z=data[g];i=idx[tuple(x%32 for x in g)]
        for j,h in enumerate(gs):
            w=mm(g,h,m);v1=v+e[j];z1=(z+int(C[i,idx[tuple(x%32 for x in h)]])//64)%4
            if w not in data:data[w]=(v1,z1);q.append(w)
            else:
                v0,z0=data[w];rels.add(tuple(v1-v0)+(int((z1-z0)%4),))
    assert len(q)==len(K)
    rels.add((0,)*r+(4,))
    Q=hermite_normal_form(Matrix(list(rels)).T)
    x=Q.inv()*Matrix([0]*r+[1])
    return lcm(*(int(y.q) for y in x))
assert central_order(set(H),32)==1
orders={}
for mask in range(1,32):
    K={g for g in H if (char[g]&mask).bit_count()%2==0}
    assert len(K)==512
    orders[mask]=central_order(K,32)
assert all(orders[m]==(2 if m in (4,8,12) else 1) for m in orders)
print('H32 index-two central orders',orders)
assert central_order(set(J),32)==4
for mask in (4,8,12):
    K={g for g in product(range(1,64,2),range(0,64,2),range(0,64,16),range(1,64,4)) if g[0]*(g[1]+g[3])%8==1 and (char[tuple(x%32 for x in g)]&mask).bit_count()%2==0}
    assert len(K)==8192
    o=central_order(K,64);assert o==2
    print('H64 index-two mask',mask,'size',len(K),'central order',o)

# Actual coset-cycle checks on the four complete Artin words from A294.
cos={};rs=[]
for g in G16:
    if g in cos:continue
    i=len(rs);rs.append(g)
    for h in J16:cos[mm(h,g,16)]=i
assert len(rs)==128 and len(cos)==2048
def inv(g):
    a,b,c,d=g;z=pow(det(g),-1,16);return tuple(x*z%16 for x in (d,-b,-c,a))
def power(g,k):
    if k<0:g=inv(g);k=-k
    x=I
    for _ in range(k):x=mm(x,g,16)
    return x
for p,word in [(5,(-1,-4)),(7,(1,1)),(17,(1,0)),(43,(-1,-60))]:
    for sw in (1,3):
        B=(0,1,1,-1) if p in (5,43) else I
        B=mm(B,(1,0,0,sw),16)
        F=mm(mm(inv(B),(p,0,0,1),16),B,16)
        T=mm(mm(inv(B),(1,2,0,1),16),B,16)
        F,T=[tuple(-a%16 for a in g) if g[3]%4==3 else g for g in (F,T)]
        g=mm(power(F,word[0]),power(T,word[1]),16)
        perm=[cos[mm(r,g,16)] for r in rs];seen=set();ct=Counter()
        for i in range(len(rs)):
            if i in seen:continue
            j=i;k=0
            while j not in seen:seen.add(j);k+=1;j=perm[j]
            ct[k]+=1
        assert ct==({2:64} if p in (5,43) else {1:16,2:56} if p==7 else {1:128})
        print('ARTIN',p,sw,g,sorted(ct.items()))
print('all CP-A60 exact finite tests passed')
