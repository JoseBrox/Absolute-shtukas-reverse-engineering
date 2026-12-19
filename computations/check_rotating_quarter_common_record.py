#!/usr/bin/env python3
"""Actual CP395 rotating carried quarter score, source and endpoint checks."""
from functools import cache
from itertools import combinations, product
from pathlib import Path
from runpy import run_path

C=run_path(str(Path(__file__).with_name("check_multiphase_mixed_intersection.py")))
D=C['D']
for z in ('ids','reps','mn','act','dmap','inc','ledger','original_pin','S','p','q','a'):
    globals()[z]=D[z]
one,graph,brute,words_mask=(C[z] for z in ('one','graph','brute','words_mask'))
tags=D['tags']
sign=cache(D['sign'])

@cache
def grade(P,Q,A,k):
    return P*p+Q*q+A*a+k

def placed(d,M,E,k,phase):
    s,n,pi=d[0],mn(M,d[0]),reps[M]
    i,j=E
    assert k not in E
    signs=dict(zip(E,phase))
    g={}
    sel=None
    B0=sum(1 if u==s else -1 for u in E)
    carry0=1 if k==s else -1
    for z,b in [S]+[(v,b) for v in ids if v!=s for b in (0,1)]:
        row=original_pin(d,pi,z,b)
        w,K,_=act(row,pi)
        assert w==tuple(1 if u in {s,z} else -1 for u in ids)
        assert K[0]==('src' if z<0 else 'tgt' if z==n else 'co')
        if z!=n and z>=0: assert K[:3]==('co',z,-1)
        D0=dmap(ledger[row[0]][row[1]][1],pi)
        I=signs[i]*D0[inc.index((i,j))]+signs[j]*D0[inc.index((j,i))]
        B=w[i]+w[j]-B0
        A=(2 if z<0 else -1) if n in E and K[0] in ('src','tgt') else 0
        g[z,b]=grade(B+2*I,4*B,A,w[k]-carry0)
        if z<0 and n in E:
            rho,outs,minor,sel=K[2:]
            assert rho==-1 and minor==0
    low=None
    if n in E and signs[next(v for v in E if v!=n)]==sel[(s,*outs).index(next(v for v in E if v!=n))]:
        low=(n,int(sign(g[n,0]-g[n,1])>0))
    return g,low

def at(g,l,t):
    T={z for z in g if sign(g[z]-t)>=0}
    has=S in T
    return has,T-{S},l if has and l not in T else None

def phase(E,s,outer,moved):
    return tuple(outer if i==s else moved for i in E)

def arm(n): return {(n,0),(n,1)}

def can_use(F,n):
    x,T,l=F
    return not x or (arm(n)-{l})<=T and (l is None or l in arm(n) or l in T)

def pin(d,n,k,side):
    s=d[0]
    E=tuple(sorted((s,n)))
    gp,lp=placed(d,one(d,n),E,k,phase(E,s,1,1 if side else -1))
    gm,lm=placed(d,one(d,n),E,k,phase(E,s,-1,1 if side else -1))
    assert lp==(n,side) and lm is None
    return at(gp,lp,0),at(gm,lm,0)

all_records=0
for d in tags:
    s=d[0]
    nlist=d[1:]
    F=[]
    W=[]
    for i,n in enumerate(nlist):
        k=nlist[(i+1)%3]
        E=tuple(sorted((s,n)))
        for b in (0,1):
            ph=phase(E,s,1,1 if b else -1)
            g,l=placed(d,one(d,n),E,k,ph)
            hi=(n,1-b)
            assert l==(n,b)
            assert at(g,l,g[hi])==(False,{hi},None)
            assert at(g,l,g[S])==(True,{hi}|arm(k),l)
            F.append(at(g,l,g[S]))
            W.append(arm(n))
            pin1,pin0=pin(d,n,k,b)
            assert pin1==(True,set(g)-{S,l},l) and pin0==(True,set(g)-{S,l},None)
        for k in set(nlist)-{n}:
            E=tuple(sorted((s,n)))
            gp,lp=placed(d,one(d,n),E,k,(1,1))
            gm,lm=placed(d,one(d,n),E,k,(-1,-1))
            Fp,Fm=at(gp,lp,gp[S]),at(gm,lm,gm[S])
            assert Fp[2] is not None and Fp[2] in Fm[1]
            assert {j for j in nlist if can_use(Fp,j)}=={n}
            assert {j for j in nlist if can_use(Fm,j)}=={k}
    rows=[S]+[(n,b) for n in nlist for b in (0,1)]
    assert graph(F,W,rows,False)==6 and graph(F,W,rows,True)==0
    for i,j in combinations(range(3),2):
        A,B=F[2*i],F[2*j]
        assert A[2] not in B[1]|{B[2]} or B[2] not in A[1]|{A[2]}
    for M in reps:
        n=mn(M,s)
        for E in combinations(ids,2):
            for k in set(ids)-set(E):
                for ph in product((-1,1),repeat=2):
                    g,l=placed(d,M,E,k,ph)
                    rail=n if n not in E or l is not None else (k if s in E else next(i for i in E if i!=n))
                    for t in set(g.values()):
                        assert can_use(at(g,l,t),rail)
                    if n in E:
                        # Both status versions exclude exactly the same chosen native low at baseline.
                        low=min((n,0),(n,1),key=lambda j:g[j].subs(D['mid']))
                        assert at(g,l,0)==(True,set(g)-{S,low},l)
                    all_records+=1

d=(2,0,1,3)
rows=[S]+[(n,b) for n in d[1:] for b in (0,1)]
F=[]
W=[]
for n,k in zip(d[1:],(*d[2:],d[1])):
    E=tuple(sorted((d[0],n)))
    for b in (0,1):
        g,l=placed(d,one(d,n),E,k,phase(E,d[0],1,1 if b else -1))
        F.append(at(g,l,g[S]))
        W.append(arm(n))
for m in (2,3,4):
    assert brute(F,W,rows,m)==(m**6,1)

def same_chart(d,n,k):
    s=d[0]
    M=one(d,n)
    E=tuple(sorted((s,n)))
    F=[]
    for b in (0,1):
        g,l=placed(d,M,E,k,phase(E,s,1,1 if b else -1))
        F.append(at(g,l,g[S]))
    g,l=placed(d,M,tuple(sorted((s,k))),n,(1,1))
    assert l is None
    F.append(at(g,l,2))
    return F
F=same_chart(d,0,1)
E0=words_mask(2,(1,0,0,0),rows)
E1=words_mask(2,(0,1,0,0),rows)
assert [graph(F,[E0]*3,rows,b) for b in (False,True)]==[2,0]
pi=(1,0,2,3)
d1=tuple(pi[i] for i in d)
Fp=same_chart(d1,1,0)
def move(z): return S if z==S else (pi[z[0]],z[1])
assert Fp==[(x,{move(j) for j in T},None if l is None else move(l)) for x,T,l in F]
assert E1=={move(z) for z in E0}
assert [graph(Fp,[E1]*3,rows,b) for b in (False,True)]==[2,0]
assert [graph(Fp,[E0]*3,rows,b) for b in (False,True)]==[0,0]

for n in d[1:]:
    for b in (0,1):
        t=(n,b)
        Ft,Gt=pin(d,n,next(j for j in d[1:] if j!=n),b)
        assert Ft==(True,set(rows)-{S,t},t)
        assert Gt==(True,set(rows)-{S,t},None)
        for u in set(rows)-{S,t}:
            Fu,_=pin(d,u[0],next(j for j in d[1:] if j!=u[0]),u[1])
            assert [graph((Ft,Fu,Gt),[{u}]*3,rows,b) for b in (False,True)]==[1,0]
print(f"{all_records} actual rotating quarter profiles, cyclic rank-six and true transport controls passed.")

# Independent real quarter-and-spectator rotation in the source-retaining example.
d=(0,1,2,3)
sigma=(0,3,1,2)
assert (sigma[0],sigma[1],sigma[2],sigma[3])==(0,3,1,2)
gp,lp=placed(d,one(d,3),(0,3),1,(1,-1))
gm,lm=placed(d,one(d,3),(0,3),1,(-1,-1))
assert lp==(3,0) and lm is None
F,G=at(gp,lp,0),at(gm,lm,0)
rows=[S]+[(i,b) for i in d[1:] for b in (0,1)]
U0=set(rows)-arm(3)
U1=set(rows)-arm(2)
assert [graph([F,G],[U0]*2,rows,b) for b in (False,True)]==[5,4]
pair=[graph([F,G],[U1]*2,rows,b) for b in (False,True)]; assert pair==[3,3],(F,G,rows,U1,pair)

# Two fixed spectators: retaining only pair intersections permits a hidden quotient.
d=(1,0,2,3)
g0,l0=placed(d,one(d,0),(0,1),2,(1,1))
gt,lt=placed(d,one(d,2),(2,3),0,(-1,1))
gz,lz=placed(d,one(d,2),(2,3),0,(-1,-1))
F0,Ft,Gt=at(g0,l0,0),at(gt,lt,0),at(gz,lz,0)
assert F0[2]==(0,1) and Ft[2] is not None and Ft[2][0]==2 and Gt[2] is None
rows=[S]+[(i,b) for i in d[1:] for b in (0,1)]
U=arm(0)
assert graph([F0,Ft,Gt],[U]*3,rows,True)==1
# Keep all coordinates except arm 2; only the first near-low equation
# involving a visible or still-recorded target survives the quotient.
loose=[(x,T|arm(2),None if l in arm(2) else l) for x,T,l in [F0,Ft,Gt]]
assert graph(loose,[U]*3,rows,True)==2

# Distinct genuine stages, all pairs in the same restricted architecture.
def freeze_stage(f):
    a,T,h=f
    return a,frozenset(T),h
Fset={(False,frozenset(),None)}
for M in reps:
    for E,k in (((0,1),2),((2,3),0)):
        for phase0 in product((-1,1),repeat=2):
            gg,ll=placed(d,M,E,k,phase0)
            Fset.update(freeze_stage(at(gg,ll,t)) for t in set(gg.values()))
def expand_hidden(f):
    a,T,h=f
    return a,T|arm(2),None if h in arm(2) else h
# On one two-coordinate visible arm, ranks alone are not equality:
# compare the entire projected solution set in a residue field.
pair_checks=0
for f,g in product(Fset,repeat=2):
    gf=graph([f,g],[U]*2,rows,True)
    gh=graph([expand_hidden(f),expand_hidden(g)],[U]*2,rows,True)
    assert gf==gh  # inclusion is automatic when relaxing constraints
    pair_checks+=1
print(f'{pair_checks} exact restricted-quarter pairs and the strict triple gap checked.')
