#!/usr/bin/env python3
"""Exact finite algebra for AP28S. These are not a physical Gaussian realization."""
import hashlib
import itertools
from collections import Counter
import json
import math
import sys
from fractions import Fraction as F

PINS = {
    "w": (23524, "23500ac643ad78f3c61a31a877abf1d0883812a22057a87634ac421b3f22a8b1"),
    "a": (28523, "01966c98e9d0ca3c69cb9c0e685e92dd90e4f00a3356dede5c0a3ef8a35931ce"),
    "n": (21001, "55c6ab5e648e0165fd0ad427c638642d57db93f37f6e05d26b58a1f5ec47b19c"),
    "x": (30877, "b8a87c803714fdca5fd6cd2e0aa1681dd0d0543ddb274bbcc42eb1e3d48ec915"),
    "v": (16225, "e849bacdad3a6511a4dd3f25b1c6e02c8f19ed1eacaf92565f453892e1d92f87"),
    "h": (16632, "2e842d2565c04fe78bbd36e1189faf8e63e26b27bdc569e61d62fa02dd1a5d92"),
    "q": (17843, "9b03f7be45098230efbc06e752b75e3d82fb5a445734b30a1e26245a9233dffe"),
}
src = {k:v.encode() for k,v in json.load(sys.stdin).items()}
assert {k:(len(v),hashlib.sha256(v).hexdigest()) for k,v in src.items()} == PINS

def atan_bounds(x):
    lo=sum(((-1)**j*x**(2*j+1)/(2*j+1) for j in range(12)), F(0))
    return lo,lo+x**25/25
al,au=atan_bounds(F(1,5)); bl,bu=atan_bounds(F(1,239))
pi_l,pi_u=16*al-4*bu,16*au-4*bl
c_l,c_u=F(3989,10000),F(399,1000)
assert 2*pi_u*c_l*c_l<1<2*pi_l*c_u*c_u
assert 2*pi_u<(F(63,25))**2 and 2/pi_l<F(4,5)**2
z=F(2,5)
phi04upper=F(1,2)+c_u*(z-z**3/6+z**5/40)
assert phi04upper<F(2,3)-F(128,48000)
u=(F(7,2)**2-F(31,10)**2)/2
assert u==F(33,25) and F(7,20)*(1+u+u*u/2)>1
assert F(3,4)*F(34,10)-F(1,4)*F(47,10)==F(11,8)
assert F(11,8)>F(307,250)
assert F(34,10)-max(-F(3)-F(5,6),-F(3)-F(2,5)+F(9,100))>6
up=(F(1,3)+F(1,16)*(F(1,3)+F(1,20)))/F(17,30)
assert up<1
assert F(2,5)*129*3<155 and F(3,2)*155<233
assert F(233,6*16*192000000)+F(1,20)<F(1,8)

V=((1,0),(0,1),(1,1),(1,7))
for a in (0,1):
    assert V[1][a]==F(V[3][a]-V[0][a],7)
    assert V[2][a]==F(6*V[0][a]+V[3][a],7)
for t in (F(-1,4),F(0),F(1,9),F(4,11),F(1)):
    fr=(F(1),F(0),F(0)); fq=(F(1),F(2),F(-1,3))
    dot=lambda a,b:sum(x*y for x,y in zip(a,b))
    alpha,beta,chi=dot(fr,fr),dot(fq,fq),dot(fr,fq)
    x=tuple((1-t)*a+t*b for a,b in zip(fr,fq))
    y=tuple(-t*b for b in fq)
    g=[tuple(a*z+b*w for z,w in zip(x,y)) for a,b in V]
    assert g[0][0]==1
    assert [dot(a,a) for a in g]==[
        (1-t)**2*alpha+t*t*beta+2*t*(1-t)*chi, t*t*beta,
        (1-t)**2*alpha,
        (1-t)**2*alpha+36*t*t*beta-12*t*(1-t)*chi
    ]

def inv00(A):
    B=[[F(v) for v in l]+[F(i==0)] for i,l in enumerate(A)]
    for k in range(len(B)):
        j=next(j for j in range(k,len(B)) if B[j][k])
        B[j],B[k]=B[k],B[j]
        b=B[k][k]; B[k]=[x/b for x in B[k]]
        for j in range(len(B)):
            if j!=k:
                b=B[j][k]
                B[j]=[x-b*y for x,y in zip(B[j],B[k])]
    return B[0][-1]

def poly(word):
    p=[1]
    for j in word:
        a,b=V[j]
        u=[0]*(len(p)+1)
        for k,z in enumerate(p):
            u[k]+=a*z
            u[k+1]+=b*z
        p=u
    return p

def tensor(word):
    a=[1]
    for j in word:
        a=[x*y for x in a for y in V[j]]
    return a

def counts(word):
    return tuple(word.count(k) for k in range(4))

def multinomial(a):
    return math.factorial(sum(a))//math.prod(math.factorial(k) for k in a)

grams=types=0
for m,delta in itertools.product((1,2,3),(F(0),F(1,6),F(1,3))):
    N=m+2
    # Finite score/type arithmetic controls, not a purported native stage
    # numerical Gram: exact positivity of the original high 1/4 bases is checked.
    lo=((F(4),F(-9,2),F(-7,2),F(7,2)),
        (F(41,10),F(-9,2),F(-18,5),F(7,2)))
    totals=F(6,5)*N+delta
    accepted=Counter()
    G=[[0]*(2**N) for _ in range(2**N)]
    for w in itertools.product(range(4),repeat=N):
        if sum(lo[i>=m][j] for i,j in enumerate(w))>=totals:
            accepted[counts(w[:m]),counts(w[m:])]+=1
            r=tensor(w)
            for i,a in enumerate(r):
                if a:
                    for j,b in enumerate(r):
                        G[i][j]+=a*b
    H=[[0]*(3*(m+1)) for _ in range(3*(m+1))]
    totalweight=F(0)
    weights=(F(3,5),F(1,8),F(2,7),F(4,11))
    for (a,b),c in accepted.items():
        assert c==multinomial(a)*multinomial(b)
        pa=poly([i for i in range(4) for _ in range(a[i])])
        pb=poly([i for i in range(4) for _ in range(b[i])])
        ref=[u*v for u in pa for v in pb]
        for i,u in enumerate(ref):
            for j,v in enumerate(ref):
                H[i][j]+=c*u*v
        totalweight+=c*math.prod(weights[j]**(a[j]+b[j]) for j in range(4))
        types+=1
    brute=sum(math.prod(weights[j] for j in w) for w in itertools.product(range(4),repeat=N)
              if sum(lo[i>=m][j] for i,j in enumerate(w))>=totals)
    assert brute==totalweight
    assert inv00(G)==inv00(H)
    grams+=1

# Exact receiver row-sum and source column-sum controls on small finite strings.
edits=0
for N,k in ((4,1),(5,1),(6,2)):
    L=(N+3)//4
    cols=Counter()
    rows=Counter()
    for w in itertools.product(range(4),repeat=N):
        low=[i for i,t in enumerate(w) if t in (1,2)]
        if len(low)<L:
            cols[w]+=1; rows[w]+=1
            continue
        for J in itertools.combinations(low,k):
            for repl in itertools.product((0,3),repeat=k):
                out=list(w); v=F(1,math.comb(len(low),k))
                for i,t in zip(J,repl):
                    v*=F(6 if w[i]==2 and t==0 else 1,7)
                    out[i]=t
                cols[w]+=v; rows[tuple(out)]+=v
    assert max(cols.values())<=1
    assert max(rows.values())<=1+F(math.comb(N,k),math.comb(L,k))
    edits+=1

print("7 exact original and accepted source pins")
print("Directed Gaussian, positive mixed trim and genuine left-score guards: exact")
print(f"{grams} exact symmetric Gram compressions and {types} occupancy mass controls")
print(f"{edits} exact absolute row/column signed-edit controls")
print("Finite algebra only; no unrestricted full least-ratio or crop equality inferred")
