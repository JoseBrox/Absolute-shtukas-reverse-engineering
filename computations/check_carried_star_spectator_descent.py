"""Finite CP308 spectator cuts and four-star transfer."""
from itertools import combinations, product
from math import gcd

V=tuple(range(4))
a,b,c,d=V
zero=(0,0,0)
X=(a,b)
Y=(a,c)
U=(a,b,c)
Z=(b,c)
old=(0,1)
swap=(0,2,1,3)
carried=tuple(swap[i] for i in old)
assert carried==(0,2)
assert tuple(sorted((2,1,0,3)[i] for i in old))==Z


# coefficients of the old c, fill f, and scalar 1
def bare(A,site):
    return (0 if site in A else -2,1,0)
def with_joint(A,site):
    return (0,1,-2) if site in A else (-2,1,0)
def add(a,b):
    return tuple(x+y for x,y in zip(a,b))
def neg(a):
    return tuple(-x for x in a)
def difference(a,b):
    return add(a,neg(b))

for A,mask in ((old,X),(carried,Y),(Z,Z)):
    assert all(difference(bare(A,i),(-1,1,0)) ==
               ((1,0,0) if i in mask else (-1,0,0)) for i in V)
    assert all(difference(with_joint(A,i),(-1,1,-1)) ==
               ((1,0,-1) if i in mask else (-1,0,1)) for i in V)
    B=tuple(i for i in V if i not in A)
    assert all(add(bare(A,i),bare(B,i))==(-2,2,0) for i in V)
assert 3750-2*936==1878

p,q,r=(1,1,0),(1,0,1),(0,1,1)
u,v=(1,0,-1),(1,-1,0)
dr=difference(u,v)
assert dr==(0,1,-1)

def face(M,I,n):
    return {x for x in product(range(n),repeat=3)
            if all(not x[i] for i in U if i not in M)
            and all((sum(x)-2*(x[i] if i in U else 0))%n == 0 for i in I)}
def aug(M,n):
    return {x for x in product(range(n),repeat=3)
            if all(not x[i] for i in U if i not in M)
            and sum(x)%gcd(2,n)==0}
def addmod(x,y,n):
    return tuple((a+b)%n for a,b in zip(x,y))
def scaled(x,t,n):
    return tuple(t*a%n for a in x)
def span_sum(A,B,n):
    return {addmod(x,y,n) for x in A for y in B}

checked=0
for n in (2,4,8,16,3,9,5,6,12):
    J={t for t in range(n) if 2*t%n==0}
    assert span_sum(aug(X,n),aug(Y,n),n)==aug(U,n)
    assert aug(X,n)&aug(Y,n)=={scaled((1,0,0),2*t,n) for t in range(n)}
    for m in range(1,5):
        for I in combinations(V,m):
            L,M=face(X,I,n),face(Y,I,n)
            F=face(U,I,n)
            E=span_sum(L,M,n)
            assert L & M == {zero}
            assert span_sum(E,face(Z,I,n),n)==F
            if I in ((b,c),(a,d)):
                w=r if I==(b,c) else dr
                assert E=={addmod(scaled(p,i,n),scaled(q,j,n),n) for i in J for j in J}
                assert span_sum(E,{scaled(w,t,n) for t in range(n)},n)==F
                assert {t for t in range(n) if scaled(w,t,n) in E}==J
            else:
                assert F==E
            checked+=1
    graph_pieces=((b,neg(p),u),(c,neg(v),q))
    anti_pieces=((a,neg(p),q),(d,neg(v),u))
    for pieces,I,w in ((graph_pieces,(b,c),r),(anti_pieces,(a,d),dr)):
        aug_x,aug_y=zero,zero
        for anchor,x,y in pieces:
            assert scaled(x,1,n) in face(X,(anchor,),n)
            assert scaled(y,1,n) in face(Y,(anchor,),n)
            assert add(x,y)==(w if anchor==I[1] else neg(w))
            aug_x,aug_y=add(aug_x,x),add(aug_y,y)
        assert (aug_x,aug_y)==((-2,0,0),(2,0,0))
    reps=range(n//gcd(n,2))
    assert {2*t%n for t in reps}=={2*t%n for t in range(n)}
    assert {(s,t) for s,t in product(reps,repeat=2) if 2*(s+t)%n==0} == {
        (s,(-s)%len(reps)) for s in reps}
print(f"Actual spectator thresholds, {checked} finite face quotients, and signed connecting columns.")

# Reconstruct the genuine mirrored CP276 ledger (CP283).
from runpy import run_path
from itertools import permutations
from pathlib import Path
import sympy as sp

base=run_path(str(Path(__file__).with_name("check_full_six_disjoint_folded_rechart.py")))
ledger,words=base["ledger"],base["words"]
group,mate,inc=base["group"],base["mate"],base["inc"]
D8,wm,km=base["D8"],base["wmap"],base["kmap"]
assert all(ledger[w][("zero",)][0]>=6 for w in words)
rows=[]
for i in range(4):
    A=group[i]
    j=mate[i]
    src=tuple(1 if k==j else -1 for k in range(4))
    tgt=tuple(1 if k in A else -1 for k in range(4))
    for order in permutations(k for k in range(4) if k not in A):
        tag=(-1,order,0,(1,1,1))
        sk=("src",A,*tag)
        high=("tgt",i,*tag,-1)
        low=("tgt",i,*tag,1)
        assert ledger[src][sk][0]==ledger[tgt][high][0]==ledger[tgt][low][0]==16
        assert ledger[tgt][high][1][inc.index((i,j))]==2
        assert ledger[tgt][low][1][inc.index((i,j))]==-2
        rows.append((src,sk,tgt,high,low,j))
assert len(rows)==len({(r[2],r[3]) for r in rows})==len({(r[2],r[4]) for r in rows})==8
qhi=base["s"]*base["aH"]+base["t"]*base["bH"]
assert 0<base["pL"] and base["pH"]+4*qhi<1
assert 0<2*base["pL"]+3*base["aL"]-8*qhi
assert 2*base["pH"]+3*base["aH"]<8*base["pL"]
N=sp.zeros(24)
for i in range(8):
    N[8+i,i]=N[16+i,i]=1
G=sp.eye(24)+N
assert N*N==sp.zeros(24) and G.det()==1
assert G[16:24,0:8]==sp.eye(8) and G[0:8,0:8]==sp.eye(8)
D=sp.Matrix(8,4,lambda i,j:int(rows[i][-1]==j))
C=D.T
assert C*D==2*sp.eye(4)
for pi in D8:
    move=[rows.index((wm(s,pi),km(sk,pi),wm(t,pi),km(h,pi),km(l,pi),pi[j]))
          for s,sk,t,h,l,j in rows]
    P=sp.Matrix(8,8,lambda i,j:int(move[j]==i))
    W=sp.Matrix(4,4,lambda i,j:int(pi[j]==i))
    Q=sp.diag(P,P,P)
    assert Q*G==G*Q and P*D==D*W and C*P==W*C
for j in range(4):
    A=group[j]
    i,k=[i for i in range(4) if i not in A]
    pi=list(range(4))
    pi[i],pi[k]=pi[k],pi[i]
    pi=tuple(pi)
    rr=[r for r in rows if r[-1]==j]
    assert (wm(rr[0][0],pi),km(rr[0][1],pi))==rr[1][0:2]
print("CP283 active sources, endpoint pivots and exact D8 tag actions checked.")
