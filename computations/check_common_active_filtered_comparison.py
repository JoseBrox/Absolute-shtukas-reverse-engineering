"""Actual shared-source grades, arithmetic and literal comparisons."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd
import sympy as sp

E=sp.eye(7)
s=E[:,0]
high=[E[:,i] for i in (1,2,3)]
low=[E[:,i] for i in (4,5,6)]
src=[s+u for u in low]
K=[low[i].T-s.T for i in range(3)]
A=sp.Matrix.vstack(*K)*sp.Matrix.hstack(*src)
assert A==sp.eye(3)-sp.ones(3)
assert A.det()==-2 and A.T*A==sp.eye(3)+sp.ones(3)
for i,j in combinations(range(3),2):
    k=3-i-j
    B=sp.Matrix.hstack(*high,src[i],src[j],low[k],s+low[i]+low[j])
    assert abs(B.det())==1
    assert list(K[i]*B)==[0,0,0,0,-1,0,0]
    assert list(K[j]*B)==[0,0,0,-1,0,0,0]
    assert (K[k]*(src[i]-src[j]))[0]==0

def read(a,l):
    return tuple(x-a for x in l)
def sq(v):
    return sum(x*x for x in v)
for q in (2,3,4,5,8,9,16,27):
    R=range(q)
    g=gcd(2,q)
    marks={tuple(x%q for x in read(sum(l),l)) for l in product(R,repeat=3)}
    assert marks=={y for y in product(R,repeat=3) if sum(y)%g==0}
    assert [l for l in product(R,repeat=3) if all(x%q==0 for x in read(sum(l),l))]==[
        (c,c,c) for c in R if 2*c%q==0]
    for i,j in combinations(range(3),2):
        assert len({(y[i],y[j]) for y in marks})==q*q
for y in product(range(-4,5),repeat=3):
    Y=sum(y)
    a0,a1=Q(-Y,2),Q(-Y,4)
    l0,l1=tuple(x+a0 for x in y),tuple(x+a1 for x in y)
    assert read(a0,l0)==read(a1,l1)==y and sum(l0)==a0
    assert a0*a0+sq(l0)==sq(y)
    q1=a1*a1+sq(l1)
    assert q1==sq(y)-Q(Y*Y,4)
    if y[0]==y[1]==y[2]:
        assert 4*q1==sq(y)
    assert (a0.denominator==1)==(Y%2==0) and (a1.denominator==1)==(Y%4==0)
    av=a1.numerator//a1.denominator
    e1=min(a*a+sq([x+a for x in y]) for a in range(av-2,av+4))
    delta=min(abs(a1-av),abs(a1-(av+1)))
    assert e1-q1==4*delta*delta
for i,j in combinations(range(3),2):
    assert src[i].multiply_elementwise(src[j])==s
    a=low[i]-low[j]
    assert a.multiply_elementwise(a)==low[i]+low[j]
for i in range(3):
    j,k=[v for v in range(3) if v!=i]
    assert (low[i]-low[j]).multiply_elementwise(low[i]-low[k])==low[i]
for mask in product((-1,0,1),repeat=4):
    def retained(S):
        return all(v<0 or int(j in S)==v for j,v in enumerate(mask))
    for j in range(4):
        T={i for i in range(4) if j!=i and retained({i,j})}
        if not retained({j}):
            assert len(T)<=1
print("Four-grade algebra, eight finite joint-mark rings, 729 metric controls and all literal mask types verified.")

# Replay the actual old ledger and extend its pinned allocations to 168 rows.
from runpy import run_path
from pathlib import Path
from itertools import permutations
p390=run_path(str(Path(__file__).with_name('check_active_descriptor_transport_atlas.py')))
# The standalone CP390 loop binds an endpoint under the name w at EOF.
def word(*plus):
    return tuple(1 if i in plus else -1 for i in range(4))
p390['packed'].__globals__['w']=word
B,ids,tags,D8,mate,mat,mw,co,act,exists,packed,own_old,Mats,ip=(
    p390[k] for k in ('B','ids','tags','D8','mate','mat','mw','co','act',
                       'exists','packed','own_old','Mats','ip'))
reps={M:next(p for p in tags if mw(mat((0,1,2,3)),p)==M) for M in Mats}
def mn(M,s):
    return next(next(i for i in E if i!=s) for E in M if s in E)
def rel(d,p):
    return tuple(p[x] for x in d)
def src168(d):
    return packed(d)[0]
def targ168(d,n,b):
    s,m,j,k=d
    if n==mate[s]:
        return packed(d)[b+1] if n==m else own_old(d,b)
    t=list(permutations((n,mate[s],mate[n]))).index((m,j,k))
    return co((s,n),n,2*t+b)
R={(d,n,b):targ168(d,n,b) for d in tags for n in ids if n!=d[0] for b in (0,1)}
assert len(set(R.values()))==144 and len(set(R.values())|{src168(d) for d in tags})==168
for (d,n,b),q in R.items():
    assert exists(q)
    for p in D8:
        assert act(q,p)==R[rel(d,p),p[n],b]
for d in tags:
    for p in D8:
        assert act(src168(d),p)==src168(rel(d,p))
for M,p in reps.items():
    pins=[]
    for d in tags:
        e=rel(d,ip(p))
        s=d[0]
        pins.append((act(src168(e),p),src168(d)))
        for n in ids:
            if n==s:
                continue
            for b in (0,1):
                pre=act(targ168(e,ip(p)[n],b),p)
                pins.append((pre,R[d,n,b]))
                if n!=mn(M,s):
                    assert pre[1][:3]==('co',n,-1)
    assert len(pins)==len(set(x for x,y in pins))==len(set(y for x,y in pins))==168
    assert all(x[0]==y[0] and exists(act(x,ip(p))) and exists(y) for x,y in pins)
qH=B['s']*B['aH']+B['t']*B['bH']
assert 2*B['aL']-8*qH>0 and 2*B['pL']+3*B['aL']-8*qH>0
assert 2*B['pH']+3*B['aH']<8*B['pL'] and B['aL']+2*B['pL']>0
E=[sp.eye(7).col(i) for i in range(7)]
U=sp.Matrix.hstack(*[x for i in range(3) for x in (E[2*i+1],E[0]+E[2*i+1]+E[2*i+2])])
assert U[1:,:].det()==1
for (d,n,b),r in R.items():
    s=d[0]
    assert sum(src168(d)[0][i] for i in ids if i!=s)==-3
    assert sum(r[0][i] for i in ids if i!=s)==-1
C=sp.zeros(6,5)
for i in range(3):
    C[2*i,i]=1
C[0,3]=-1; C[1,3]=1; C[2,3]=1; C[3,3]=-1
C[0,4]=-1; C[1,4]=1; C[4,4]=1; C[5,4]=-1
assert U*C==sp.Matrix.hstack(E[1],E[3],E[5],E[2]-E[4],E[2]-E[6])
print("Actual 168 named physical rows, old and transported pinning, and four score levels checked.")

# Rank-22 endpoint-resolved section and a physical mixed-stage collision.
es=list(combinations(ids,2))
ms=sorted((tuple(sorted(tuple(sorted(e)) for e in M)) for M in Mats))
ms=[frozenset(frozenset(e) for e in M) for M in ms]
raw=[(d,-1,-1) for d in tags]+list(R)
assert len(raw)==168
def rindex(d,n,b):
    return raw.index((d,n,b))
I22=sp.eye(22)
W=sp.zeros(22,168)
for k,(d,n,b) in enumerate(raw):
    s=d[0]
    if b==-1:
        W[6+s,k]=1
    elif b==0:
        W[es.index(tuple(sorted((s,n)))),k]=1
    else:
        M=next(M for M in ms if frozenset((s,n)) in M)
        W[10+4*ms.index(M)+s,k]=1
L12=sp.diag(*(2 if j>=6 else 1 for j in range(22)))
assert W*W.T*L12==12*I22
for p in tags:
    cols=[rindex(rel(d,p),p[n] if n>=0 else n,b) for d,n,b in raw]
    assert len(set(cols))==168
    ncols=[]
    for E0 in es:
        ncols.append(es.index(tuple(sorted(p[i] for i in E0))))
    ncols.extend(6+p[s] for s in ids)
    ncols.extend(10+4*ms.index(mw(M,p))+p[s] for M in ms for s in ids)
    assert W[:,cols]==W[[ncols.index(j) for j in range(22)],:]
    assert L12.diagonal() == sp.Matrix([[L12[j,j] for j in ncols]])
# Pick the spanning-tree target words 01, 02, 03.
D=sp.Matrix.hstack(*(sp.eye(4)[:,0]-sp.eye(4)[:,i] for i in (1,2,3)))
assert abs(D[1:,:].det())==1
edge=(0,1)
N=next(M for M in ms if frozenset(edge) in M)
M=next(M for M in ms if M!=N)
a=sp.eye(4)[:,0]-sp.eye(4)[:,1]
record=sp.zeros(22,1)
record[6:10,0]=a
record[10+4*ms.index(M):14+4*ms.index(M),0]=a
change=sp.zeros(22,1)
change[10+4*ms.index(N):14+4*ms.index(N),0]=a
assert record[6:10,0]!=record[10+4*ms.index(N):14+4*ms.index(N),0]
new=record+change
assert new[6:10,0]==new[10+4*ms.index(N):14+4*ms.index(N),0]
assert change[6:10,0]==sp.zeros(4,1) and sum(a)==0
print("Exact S4 scale-twelve endpoint lift and rank-19 mixed-stage countercontrol checked.")

# Unscaled rank-120 integral section: only high-target order orbits are merged.
def canonical(row):
    d,n,b=row
    if b!=0:
        return row
    return ((d[0],n)+tuple(i for i in d[1:] if i!=n),n,b)

assert len({canonical(row) for row in raw})==120
for row in raw:
    d,n,b=row
    c=canonical(row)
    assert c in raw and canonical(c)==c
    assert (c[0][0],c[1],c[2])==(d[0],n,b)
    # The physical target word and its unique matching have not changed.
    for p in tags:
        def move(row):
            a,n,b=row
            return (rel(a,p),p[n] if n>=0 else n,b)
        assert canonical(move(row))==move(c)

# Actual block sizes and local subgroup averaging for the source/low lanes.
from fractions import Fraction
from itertools import permutations
S3=list(permutations(range(3)))
def compose(a,b):
    return tuple(a[b[i]] for i in range(len(a)))
for p,group,expected in [(2,[(0,1,2),(1,2,0),(2,0,1)],2),
                         (3,[(0,1,2),(1,0,2)],3),
                         (5,S3,1)]:
    A=sp.Matrix(6,6,lambda i,j: Fraction(int(S3[i] in
                 [compose(S3[j],h) for h in group]),len(group)))
    assert A*A==A and A.rank()==expected
    assert all(sum(A[i,j] for i in range(6))==1 for j in range(6))
    for g in S3:
        P=sp.Matrix(6,6,lambda i,j:int(S3[i]==compose(g,S3[j])))
        assert P*A==A*P
    assert 16*expected+6*(4 if p==2 else 1)=={2:56,3:54,5:22}[p]
print("Exact rank-120 canonical high section and local averaging ranks checked.")
