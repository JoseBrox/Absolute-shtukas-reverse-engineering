import runpy
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from functools import lru_cache
from collections import defaultdict
import sympy as S
base=runpy.run_path(Path(__file__).with_name("check_literal_flat_spectator_star.py"))
p=base["p"]; phys=dict(base["phys"]); norms=dict(base["norms"]); labels=dict(base["labels"])
table,canon,reduce,cov=[base[k] for k in ("table","canon","reduce","cov")]
oldclasses=base["classes"]; outer=list(product((1,-1),repeat=3)); ends=("y","z","w"); index={e:i for i,e in enumerate(ends)}
Pmeta={}
for i,e in enumerate(ends):
    j,k=[r+1 for r in range(3) if r!=i]
    pp=[a[j]*a[k] for a in base["atoms"]]
    tag="P_"+e; phys[tag]=pp;norms[tag]=1;Pmeta[tag]=(e,None)
    for b in [f"U{e}{i}:" for i in (1,2,3,4)]+[f"C{e}{sig}:" for sig in (-1,1)]:
        tag=b+"par"; phys[tag]=list(zip(phys[b],pp)); norms[tag]=norms[b]+1;Pmeta[tag]=(e,b)
def oldmark(m):
    return Pmeta[m][1] if m in Pmeta else m
@lru_cache(None)
def oldcov(a,b):
    return reduce(sum(cov(min(q,f),max(q,f)) for q in labels[a] for f in labels[b])) if a is not None and b is not None else 0
@lru_cache(None)
def vals(m,sg,z):
    if m is None: return ((0,0),)*8
    out=[]
    for a in outer:
        d= [0]*3
        if len(set(a))==2:
            j=next(i for i,b in enumerate(a) if a.count(b)==1)
            d=[z-sg/3+sg*int(i==j) for i in range(3)]
        v0=vp=0
        for q in labels[m]:
            if q in ends: v0+=a[index[q]]
            if q.startswith("U"):
                i=index[q[1]]; sig=1 if int(q[-1])<=2 else -1
                vp+=a[i]+2*sig*d[i]
            if q.startswith("C"):
                i=index[q[1]]; sig=int(q[2:]); v0+=Q(a[i],2)+sig*d[i]
        out.append((v0,vp))
    return tuple(out)
cases=list(product((Q(1),Q(-1)),(Q(1,15),Q(-1,15))))
@lru_cache(None)
def basis(m,sg,z):
    v0=vals(oldmark(m),sg,z)
    if m not in Pmeta:
        A=[((i,),v) for i,v in enumerate(v0)]
    else:
        e,_=Pmeta[m]; i=index[e]; j,k=[r for r in range(3) if r!=i]
        A=[]
        for bi in (-1,1):
            ii=lambda s,t:next(q for q,a in enumerate(outer) if (a[i],a[j],a[k])==(bi,s,t))
            pp,pm,mp,mm=ii(1,1),ii(1,-1),ii(-1,1),ii(-1,-1)
            assert v0[pm]==v0[mp]
            for ids,dig in (((pp,),1),((pm,mp),1),((pm,),-1),((mm,),-1)):
                a,b=v0[ids[0]]
                A.append((ids,(a+dig,b)))
    ph=(Q(4056,10000),Q(4057,10000))
    A.sort(key=lambda q:q[1][0]+q[1][1]*sum(ph)/2,reverse=True)
    for ai,bi in zip(A,A[1:]):
        a,b=ai[1];c,d=bi[1]
        assert all(a-c+l*(b-d)>=0 for l in ph),(m,ai,bi)
    return A
@lru_cache(None)
def rank(col):
    ds=list(range(8))
    def root(i):
        while ds[i]!=i:i=ds[i]
        return i
    for c in col:
        if len(c)==2: ds[root(c[0])]=root(c[1])
    return 8-len({root(i) for i in range(8)})+len({root(c[0]) for c in col if len(c)==1})
@lru_cache(None)
def pairings(A,B):
    def inter(i,j):
        return i+j-rank(A[:i]+B[:j])
    return [(i,j) for i,j in product(range(8),repeat=2)
            if inter(i+1,j+1)-inter(i+1,j)-inter(i,j+1)+inter(i,j)]
@lru_cache(None)
def corr(a,b):
    C=[Q(0)]*3
    def add(x,y,sig):
        u,v=x;w,z=y
        C[0]+=sig*u*w;C[1]+=sig*(u*z+v*w);C[2]+=sig*v*z
    for s,h in cases:
        A=basis(a,s,h);B=basis(b,s,h)
        for i,j in pairings(tuple(r[0] for r in A),tuple(r[0] for r in B)):add(A[i][1],B[j][1],1)
        for x,y in zip(vals(oldmark(a),s,h),vals(oldmark(b),s,h)):add(x,y,-1)
    return sum(q*p**i for i,q in enumerate(C))/32
cs=dict(oldclasses)
rows=defaultdict(list)
for K,(v,ab) in oldclasses.items(): rows[K].append((v,ab))
bad=defaultdict(list); fails=[]; comp=ind=0
for i,a in enumerate(phys):
    for b in list(phys)[i:]:
        if a not in Pmeta and b not in Pmeta:continue
        R=table(phys[a],phys[b]);K=canon(R)
        v=reduce(oldcov(oldmark(a),oldmark(b))+corr(a,b))
        rows[K].append((v,(a,b)))
        if K in cs and v!=cs[K][0]:
            bad[K].append((a,b,v,cs[K]))
        else:cs[K]=v,(a,b)
        if all(sum(x!=0 for x in col)==1 for col in zip(*R)):
            if v!=norms[a]: fails.append((a,b,v,norms[a]))
            comp+=1
        if a!=b and all(sum(x!=0 for x in row)==1 for row in R):
            if v!=norms[b]:fails.append((a,b,v,norms[b]))
            comp+=1
        if all(R[j][k]*16==sum(R[j])*sum(z[k] for z in R) for j in range(len(R)) for k in range(len(R[0]))):
            if v!=0:fails.append((a,b,v,0))
            ind+=1
assert (len(phys),len(cs),len(bad),comp,ind,len(fails))==(108,189,2,165,234,0)
print("EXT",len(phys),len(cs),len(bad),comp,ind,"comparability fails",len(fails))
for d in bad.values(): print("bad class",len(d),d[:3])

from itertools import combinations
extra=[m for m,(e,b) in Pmeta.items() if b is not None]
bit={m:1<<i for i,m in enumerate(extra)}
constraints=set()
for K,incomp in bad.items():
    for (v,A),(z,B) in combinations(rows[K],2):
        if v==z: continue
        mask=0
        for q in A+B: mask|=bit.get(q,0)
        assert mask
        constraints.add(mask)
constraints0={m for m in constraints if not any(n!=m and n&m==n for n in constraints)}
print("CONSTRAINTS MIN",len(constraints0),{r:sum(x.bit_count()==r for x in constraints0) for r in range(1,5)})
one=[m for m,x in bit.items() if x in constraints0]
print("NO SINGLE",one)
active=[m for m in extra if m not in one]
print("ACTIVE",active)
best=[]; maxk=0
for j in range(1<<len(active)):
    if j.bit_count()<maxk: continue
    sel=[m for i,m in enumerate(active) if j>>i&1]
    mask=sum(bit[m] for m in sel)
    if any(m&mask==m for m in constraints0):continue
    n=j.bit_count()
    if n>maxk: maxk=n;best=[]
    best.append(sel)
print("MAX",90+maxk,len(best),best[:10])
for K in bad:
    print("TYPE",len(rows[K]), sorted({str(v) for v,ab in rows[K]}))

assert len(constraints0)==30 and len(one)==6 and maxk==4 and len(best)==9
assert all(q.startswith("C") for q in one)
candidate=set(best[0])
assert candidate=={"Uy"+str(j)+":par" for j in (1,2,3,4)}
good={a for a in phys if a in labels or (a in Pmeta and Pmeta[a][1] is None) or a in candidate}
assert len(good)==94
for K,R in rows.items():
    assert len({v for v,(a,b) in R if a in good and b in good})<=1

def check(A,B,value):
    table0=table(phys[A],phys[B])
    calc=reduce(oldcov(oldmark(A),oldmark(B))+corr(A,B))
    assert reduce(calc-value)==0,(A,B,calc,value)
    return table0

R=check("Cy1:par","Cz1:par",Q(3,2))
Z=check("Cw1:z","Cw1:par",Q(3,2))
assert canon(R)==canon(Z)
print("repaired C/C compound",R,Z)
R=check("Uy1:z","Cw1:par",2*p)
Z=check("Uy1:z","Cz1:par",p+Q(1,2))
assert canon(R)==canon(Z)
print("residual U/C compound",R,Z)

# Verify all moments of the redesigned old residual ledger exactly. Every
# shelf uses each (sg,z) 200 times at each of its words. Exceptional D
# occupies only the two target batches at independent-zero extreme words.
rows_mom=[vals("C"+e+"1:",sg,z) for e in ends for sg,z in cases]
def residual(i,j,sg,z):
    a=outer[j]
    if len(set(a))==1: return 0
    k=next(k for k,q in enumerate(a) if a.count(q)==1)
    return z-sg/3+sg*int(i==k)
for i in range(3):
    assert all(sum(residual(i,j,sg,z) for sg,z in cases)==0 for j in range(8))
for i,k in product(range(3),repeat=2):
    gram=sum(residual(i,j,sg,z)*residual(k,j,sg,z) for j in range(8) for sg,z in cases)/32
    assert gram+Q(2,25)==Q(int(i==k),4)
