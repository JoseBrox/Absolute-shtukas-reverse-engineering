#!/usr/bin/env python3
"""Actual CP393 word-preserving lifts of the four carried phases and Q."""
from itertools import product, combinations
from pathlib import Path
from runpy import run_path
import sympy as sp

C=run_path(str(Path(__file__).with_name("check_fixed_quarter_mark_three_matching.py")))
for k in ('B','tags','ids','reps','mn','act','dmap','inc','ledger','original_pin',
          'edge','S','p','q','a','lam','pL','pH','qL','qH','aL','aH'):
    globals()[k]=C[k]
P=(pL+pH)/2
Q=(qL+qH)/2
a0=(aL+aH)/2
mid={p:P,q:Q,a:a0}
box={p:(pL,pH),q:(qL,qH),a:(aL,aH)}

def sign(g):
    g=sp.expand(g)
    v=g.subs(mid)
    if not g:
        return 0
    assert v
    d=1 if v>0 else -1
    t=d*g
    worst=t.subs({z:0 for z in box})
    for z,b in box.items():
        co=t.coeff(z)
        assert not co.free_symbols
        worst+=co*b[0 if co>=0 else 1]
    assert worst>0,(g,worst)
    return d

def quarter(d,M,phase,carry):
    s,n,pi=d[0],mn(M,d[0]),reps[M]
    g={}
    low=None
    for j,b in [S]+[(j,b) for j in ids if j!=s for b in (0,1)]:
        row=original_pin(d,pi,j,b)
        w,k,_=act(row,pi)
        D=dmap(ledger[row[0]][row[1]][1],pi)
        h=phase[0]*D[inc.index((0,1))]+phase[1]*D[inc.index((1,0))]
        e=(2 if (j,b)==S else -1)*a if k[0] in ('src','tgt') and n in edge else 0
        # All-plus signed fill is constant per phase and irrelevant here.
        g[j,b]=sp.expand(lam*(w[0]+w[1])+carry*w[2]+2*p*h+e)
        if (j,b)==S and n in edge:
            rho,outs,minor,sel=k[2:]
            assert rho==-1 and minor==0
            status=int(phase[1-n]==sel[(s,*outs).index(1-n)])
            if status:
                H_is_high=phase[n]==(1 if s in edge else -1)
                low=(n,1 if H_is_high else 0)
    return g,low

def qmark(d,M):
    s,n=d[0],mn(M,d[0])
    g={S:-2*lam+2*a}
    for j in ids:
        if j==s: continue
        for b in (0,1):
            g[j,b]=-a+4*p*(1 if b==0 else -1) if j==n else -2*p
    return g,(n,1)

def all_stages(g,low,visible):
    order=list(g.values())
    for z,t in combinations(order,2):
        sign(z-t)
    for t in set(order):
        take={j for j in g if sign(g[j]-t)>=0}
        T=(take&visible)-{S}
        G=None
        if S in (take&visible):
            if low is None or low in take:
                G=False
            elif low in visible:
                G=low
        yield T,G

def check_rail(T,G,rail):
    # Subtract both selected target coefficients from the source rail;
    # then keep the actual source graph's coefficient, if present.
    if G is None:
        return
    need={}
    if rail is not None:
        need[(rail,0)]=-1
        need[(rail,1)]=-1
    if G is not False:
        need[G]=need.get(G,0)+1
    assert all(not c or z in T for z,c in need.items()),(T,G,rail,need)

checked=0
for d in tags:
    s=d[0]
    for M in reps:
        n=mn(M,s)
        g,low=qmark(d,M)
        for T,G in all_stages(g,low,set(g)):
            check_rail(T,G,n)
            checked+=1
        for phase in product((-1,1),repeat=2):
            g,low=quarter(d,M,phase,1)
            if low is not None or n not in edge:
                rail=n
            else:
                rail=2 if s in edge else 1-n
            for T,G in all_stages(g,low,set(g)):
                check_rail(T,G,rail)
                checked+=1
            g,low=quarter(d,M,phase,0)
            bare_rail=n if low is not None or n not in edge else None
            for T,G in all_stages(g,low,set(g)):
                check_rail(T,G,bare_rail)
                checked+=1
        if s in edge and n in edge:
            phase=tuple(-1 if k==s else 1 for k in (0,1))
            g,low=quarter(d,M,phase,0)
            assert low is None
            at_source={z for z in g if sign(g[z]-g[S])>=0}
            assert at_source=={S,(n,0)}

# On the five-row cut at s=2 there is no need for the invisible arm 23.
for d in (d for d in tags if d[0]==2):
    for M in reps:
        n=mn(M,2)
        for phase in [None,*product((-1,1),repeat=2)]:
            if phase is None: g,low=qmark(d,M)
            else: g,low=quarter(d,M,phase,1)
            if n==3:
                rail=next(i for i in d if i in edge)
            elif low is not None:
                rail=n
            else:
                rail=1-n
            visible={j for j in g if j[0]!=3}
            for T,G in all_stages(g,low,visible):
                check_rail(T,G,rail)
                checked+=1

# Target axes and the source rails form integral bases.
for m in (2,3,4):
    W=sp.eye(3*m)
    for i in range(m):
        W[2*i,2*m+i]=W[2*i+1,2*m+i]=1
    assert W.det()==1
# Quotient the seven-row module by all three old highs.
U=sp.Matrix([[-1,*[int(j==i) for j in range(3)]] for i in range(3)])
V=sp.ones(1,3).col_join(sp.eye(3))
assert U[:,1:].det()==1
assert U*V==sp.eye(3)-sp.ones(3)
assert U*sp.Matrix([1,0,0,0])==sp.Matrix([-1,-1,-1])
print(f"Actual four quarter phases and Q: {checked} certified chart-stage rail tests; integral basis and lower-bound pivots checked.")
