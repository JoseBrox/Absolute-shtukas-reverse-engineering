#!/usr/bin/env python3
"""Actual CP394 mixed-stage source seams and latent-endpoint patching."""
from itertools import product
from pathlib import Path
from runpy import run_path

D=run_path(str(Path(__file__).with_name("check_multiphase_active_atlas.py")))
tags,ids,reps,mn,quarter,qmark,sign,all_stages,check_rail,S,p=(D[k] for k in (
    'tags','ids','reps','mn','quarter','qmark','sign','all_stages','check_rail','S','p'))

def one(d,n):
    return next(M for M in reps if mn(M,d[0])==n)

def at(g,low,t):
    A={z for z in g if sign(g[z]-t)>=0}
    T=A-{S}
    return S in A,T,low if S in A and low not in A else None

def exact_rank(edges):
    labs=set().union(*(set(e) for e in edges))
    classes=[{z} for z in labs]
    for u,v in edges:
        U=next(c for c in classes if u in c)
        V=next(c for c in classes if v in c)
        if U!=V:
            classes.remove(U)
            classes.remove(V)
            classes.append(U|V)
    return len(labs)-len(classes)

pairs=0
for d in tags:
    s=d[0]
    E={0,1}
    J={1-s,2} if s in E else E
    assert len(J)==2 and s not in J
    active=[]
    inactive=[]
    for M in reps:
        n=mn(M,s)
        for e in product((-1,1),repeat=2):
            g,l=quarter(d,M,e,1)
            if n not in E:
                assert at(g,l,g[S])==(True,set(g)-{S},None)
                rail=next(j for j in d if j in J)
            else:
                rail=n if l is not None else (2 if s in E else 1-n)
            assert rail in J
            for T,G in all_stages(g,l,set(g)):
                check_rail(T,G,rail)
        if n not in E:
            inactive.append(n)
            continue
        active.append(n)
        gp,lp=quarter(d,M,(1,1),1)
        gm,lm=quarter(d,M,(-1,-1),1)
        assert lm is None and lp is not None and sign(gp[S]-gm[S])==0
        plus,minus=at(gp,lp,gp[S]),at(gm,lm,gm[S])
        assert plus[0] and minus[0] and plus[2]==lp and lp in minus[1]
        assert (n,1-lp[1]) not in minus[1]
        assert not (plus[0] and plus[2] is None) and plus[0]
        pairs+=1
    n=active[0]
    pinned=[(n,j) for j in inactive]
    if len(active)==2:
        pinned.append(tuple(active))
    assert exact_rank(pinned)==2
    assert exact_rank([tuple(J)])==1

def words_mask(s,M,rows):
    return {z for z in rows if all(not b or (j in {s,z[0]})==(b==1) for j,b in enumerate(M))}

def graph(flags,masks,rows,common):
    Z='zero'
    sources=[('source',i) for i in range(len(flags))]
    pa={a:a for a in [Z,*sources,*rows]}
    def ix(a):
        if pa[a]!=a: pa[a]=ix(pa[a])
        return pa[a]
    def join(a,b): pa[ix(a)]=ix(b)
    U=set().union(*masks)
    for i,((source,T,pin),W) in enumerate(zip(flags,masks)):
        x=sources[i]
        if not source: join(x,Z)
        read=set(rows) if common else W
        if S in read: join(x,S)
        for z in read-{S}:
            if z==pin: join(z,x)
            elif z not in T: join(z,Z)
    roots={ix(z) for z in U}-{ix(Z)}
    return len(roots)

def brute(flags,masks,rows,m):
    def admits(h,F):
        source,T,pin=F
        x=h[S]
        if x and not source: return False
        return all(h[z]==(x if z==pin else 0) for z in rows if z!=S and z not in T)
    def obs(h,W):
        return tuple(h[z] for z in rows if z in W)
    pool=[dict(zip(rows,z)) for z in product(range(m),repeat=len(rows))]
    compatible=[{obs(h,W) for h in pool if admits(h,F)} for F,W in zip(flags,masks)]
    U=set().union(*masks)
    local={obs(h,U) for h in pool if all(obs(h,W) in X for W,X in zip(masks,compatible))}
    global_={obs(h,U) for h in pool if all(admits(h,F) for F in flags)}
    assert global_<=local
    return len(local),len(global_)

d=(2,0,1,3)
M0,M1=one(d,0),one(d,1)
g,l=quarter(d,M0,(1,1),1)
F=at(g,l,g[S])
rows=list(g)
g,l=quarter(d,M0,(-1,-1),1)
Y=at(g,l,g[0,0])
g,l=qmark(d,M0)
QB=at(g,l,g[S])
g,l=qmark(d,M1)
QC=at(g,l,-2*p)
g,l=quarter(d,M0,(1,1),1)
C0=at(g,l,-2*p+1)
g,l=quarter(d,M1,(1,1),1)
C1=at(g,l,-2*p+1)
E0=words_mask(2,(1,0,0,0),rows)
E1=words_mask(2,(0,1,0,0),rows)
assert E0=={(0,0),(0,1)} and E1=={(1,0),(1,1)}
witnesses=[
    ([F,Y],[E0,E0],(1,0)),
    ([C0,C1],[E0,E1],(4,3)),
    ([QB,F,QC],[E0,E0,E0],(2,0)),
]
for flags, masks, ranks in witnesses:
    assert tuple(graph(flags,masks,rows,k) for k in (False,True))==ranks
    for m in (2,3,4):
        assert brute(flags,masks,rows,m)==tuple(m**i for i in ranks)
print(f"Actual ± source seams on {pairs} active packets; three endpoint witnesses over Z/2,Z/3,Z/4 pass.")

shapes=[set(W) for W in {frozenset(words_mask(2,b,rows))
                       for b in product((-1,0,1),repeat=4)}]
assert len(shapes)==12
tests=0
for flags in ([F,Y],[QB,F],[C0,C1],[QB,F,QC]):
    mx=0
    for W in shapes:
        Ws=[W]*len(flags)
        r,g=(graph(flags,Ws,rows,k) for k in (False,True))
        assert brute(flags,Ws,rows,2)==(2**r,2**g)
        mx=max(mx,r-g)
        tests+=1
    assert mx<=(1 if len(flags)==2 else 2)
for W0,W1 in product(shapes,repeat=2):
    Fs,Ws=[C0,C1],[W0,W1]
    r,g=(graph(Fs,Ws,rows,k) for k in (False,True))
    assert brute(Fs,Ws,rows,2)==(2**r,2**g)
    tests+=1

# Genuine supplier/site transport for the rank-two example, not a frozen mask.
pi=(1,0,2,3)
d1=tuple(pi[i] for i in d)
M1p,M0p=one(d1,1),one(d1,0)
g,l=qmark(d1,M1p)
QBp=at(g,l,g[S])
g,l=quarter(d1,M1p,(1,1),1)
Fp=at(g,l,g[S])
g,l=qmark(d1,M0p)
QCp=at(g,l,-2*p)
def moved(z):
    return S if z==S else (pi[z[0]],z[1])
def move_record(F):
    x,T,z=F
    return x,{moved(j) for j in T},None if z is None else moved(z)
assert list(map(move_record,[QB,F,QC]))==[QBp,Fp,QCp]
assert {moved(j) for j in E0}==E1
assert graph([QBp,Fp,QCp],[E1]*3,rows,False)==2
assert graph([QBp,Fp,QCp],[E0]*3,rows,False)==0
print(f"{tests} exact mask shape controls and the true transported versus frozen positive-site mask passed.")
