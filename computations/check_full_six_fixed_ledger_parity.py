from itertools import product,combinations
from pathlib import Path
from fractions import Fraction as Q
from collections import defaultdict
import runpy
import sympy as S
from math import isqrt
src=runpy.run_path(Path(__file__).with_name("check_two_orientations_literal_all_six.py"))
I,arcs,atoms,marks=[src[k] for k in ("I","arcs","atoms","marks")]
n,s,t,p,a,b=[src[k] for k in ("n","s","t","p","a","b")]
z=src["q0"]
Fill=S.Symbol('f')
pL,pH=src['box'][p]; aL,aH=src['box'][a]; bL,bH=src['box'][b]
lo2=2*pL-4*pH*pH-12*(s*aH*aH+t*bH*bH)+32*(s*aL+t*bL)**2
hi2=2*pH-4*pL*pL-12*(s*aL*aL+t*bL*bL)+32*(s*aH+t*bH)**2
M=10**8
flo=Q(isqrt(lo2.numerator*M*M//lo2.denominator),M)
fhi=Q(1+isqrt(hi2.numerator*M*M//hi2.denominator),M)
assert 0<flo and flo*flo<=lo2<hi2<fhi*fhi
R={u:[] for u in atoms}; zero=(0,)*12
def put(w,d,E,num):
    if num:R[w].append((d,E,int(num)))
empty=(0,)*4
for i,(lo,hi) in enumerate(arcs):
    for m in range(4):
        if m==i:continue
        d=tuple(2*(1-2*int(j==m)) if k==i else 0 for k,j in I)
        for mag,num in ((a,s*n/3),(b,t*n/3)):
            put(lo,zero,tuple(2*mag*int(k==i) for k in range(4)),num)
            E=tuple(-mag*int(k==i) for k in range(4))
            put(hi,d,E,num);put(hi,tuple(-u for u in d),E,num)
def allocate(d,num):
    rem=int(num)//2
    for w in atoms:
        use=min(rem,(n//16-sum(r[2] for r in R[w]))//2)
        put(w,d,empty,use);put(w,tuple(-u for u in d),empty,use);rem-=use
    assert rem==0
for i in range(4): allocate(tuple(int(i==h) for h,k in I),8*(s+t)*n/3)
for j in range(12):allocate(tuple(int(i==j) for i in range(12)),n*(Q(1,4)-Q(32,3)*(s+t)))
for w in atoms:put(w,zero,empty,n//16-sum(r[2] for r in R[w]))
assert all(sum(r[2] for r in R[w])==n//16 for w in atoms)
def values(m):
    physical,co,norm=marks[m]
    out={}
    for w in atoms:
        dd=defaultdict(int)
        for D,E,nr in R[w]:
            base=sum(q*a for q,a in zip(co,w))
            if m[0]=="C":base+=m[3]*D[I.index((m[1],m[2]))]
            if m[0]=="U":
                _,i,j,si,sj,_=m
                base+=2*p*(si*D[I.index((i,j))]+sj*D[I.index((j,i))])+E[i]+E[j]+4*z*(w[i]+w[j])
            if m[0]=='U':
                dd[S.expand(base+Fill)]+=nr
                dd[S.expand(base-Fill)]+=nr
            else:
                dd[S.expand(base)]+=nr
        out[w]=dd
    return out
def upper(m,j,k):
    V=values(m); G=defaultdict(lambda:[0]*4)
    for w,val in V.items():
        idx={(1,1):0,(1,-1):1,(-1,1):2,(-1,-1):3}[w[j],w[k]]
        for a0,nr in val.items():G[a0][idx]+=nr
    at={p:src['q'](src['p0']),**{x:src['q'](v) for x,v in zip((a,b),src['z0'])},Fill:src['q']((flo+fhi)/2)}
    order=sorted(G,reverse=True,key=lambda f:f.subs(at))
    # All score differences affine, so extrema occur at rational corners;
    # ties at midpoint need also be structural ties.
    corners=[dict(zip((p,a,b,Fill),r)) for r in product(*(src['box'][q] for q in (p,a,b)),(flo,fhi))]
    for f,g in zip(order,order[1:]):
        assert all(Q((f-g).subs({x:src['q'](y) for x,y in corner.items()}))>=0 for corner in corners)
    u=0; v=0; T=0; witness=None
    for i,g in enumerate(order):
        v+=G[g][1];u+=G[g][2]
        if i<len(order)-1:
            if v!=u and witness is None:witness=(g,order[i+1],v,u)
            T+=abs(v-u)*(g-order[i+1])
    D=S.expand((sum((nc[0]-nc[3])*g for g,nc in G.items())-T)/(n*(2 if m[0]=='U' else 1)))
    return D,witness,tuple(Q(D.subs({x:src['q'](y) for x,y in corner.items()})) for corner in corners)
for j,k in combinations(range(4),2):
    witnesses=[]
    for i,(lo,hi) in enumerate(arcs):
        if i in (j,k) or hi[j]==hi[k]:continue
        h=next(l for l in range(4) if l not in (i,j,k))
        m=('C',i,h,1,())
        val,w,_=upper(m,j,k);assert val<0
        witnesses.append((m,val,w))
    print("fixed pair",j,k,witnesses)
# The last parity (0,3): its endpoint shears preserve any such graph,
# so this upper bound legitimately applies to its raw singleton.
for m in [('U',0,i,sg,1,()) for i in (1,2) for sg in (1,-1)]:
    x,w,q=upper(m,0,3);print("LAST",m,str(x),float(max(q)),w)

for j,k in combinations(range(4),2):
    if (j,k)==(0,3):continue
    movers=[i for i,(lo,hi) in enumerate(arcs) if i not in (j,k) and hi[j]!=hi[k]]
    assert movers
x,_,bound=upper(('U',0,1,1,1,()),0,3)
print("including fill scalar rigorous upper",x,float(max(bound)))

assert S.expand(x+12192*a/390625+2667*b/390625-117*Fill/2500+117*p/1250)==0
assert max(bound)<-Q(2494,100000)
