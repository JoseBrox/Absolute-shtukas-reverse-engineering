"""Replay the old fixed U_01^(++)*B_2 on the exact CP391 pins."""
from itertools import product
from pathlib import Path
from runpy import run_path
import sympy as sp

A = run_path(str(Path(__file__).with_name("check_common_active_filtered_comparison.py")))
B = A['p390']['B']
ledger, inc, dmap = (B[k] for k in ('ledger','inc','dmap'))
tags, ids, reps, act, exists, ip, rel, src168, targ168, mn = (
    A[k] for k in ('tags','ids','reps','act','exists','ip','rel','src168','targ168','mn'))
p,q,a,f=sp.symbols('p q a f')
lam=p+4*q
edge={0,1}
S=(-1,-1)

def original_pin(d, pi, j, b):
    """Old original-matching row before true site transport."""
    e=rel(d,ip(pi))
    return src168(e) if (j,b)==S else targ168(e,ip(pi)[j],b)

def physical_profile(d, M, phase=1):
    """Scores and status from transported old word, incidence, and packet tags."""
    s,n,pi=d[0],mn(M,d[0]),reps[M]
    labels=[S]+[(j,b) for j in ids if j!=s for b in (0,1)]
    native={}
    out={}
    for j,b in labels:
        z=original_pin(d,pi,j,b)
        assert exists(z)
        word,key,i=z
        w,k,t=act(z,pi)
        assert (w,t)==(tuple(1 if v==s or v==j else -1 for v in ids),i)
        if (j,b)==S:
            assert k[0]=='src' and set(k[1])=={s,n}
            native[S]=(k[2:],i)
        elif j==n:
            assert k[:2]==('tgt',n) and k[-1]==(-1 if b==0 else 1)
            native[j,b]=(k[2:-1],i)
        else:
            assert k[:3]==('co',j,-1)
        D=dmap(ledger[word][key][1],pi)
        Dfix=D[inc.index((0,1))]+D[inc.index((1,0))]
        amplitude=(2 if (j,b)==S else -1)*a if k[0] in ('src','tgt') and n in edge else 0
        out[j,b]=sp.expand(f+lam*(w[0]+w[1])+w[2]+2*p*phase*Dfix+amplitude)
        if (j,b)!=S:
            target=targ168(d,j,b)
            assert exists(target) and w==target[0]
    assert native[S]==native[n,0]==native[n,1]
    packet,_=native[S]
    rho, outs, minority, selector=packet
    assert rho==-1 and minority==0 and set(outs)==set(ids)-{s,n}
    if n in edge:
        outer=1-n
        assert (s,*outs)[minority]==s
        status=int(selector[(s,*outs).index(outer)]==phase)
        assert status==int(phase==1)
        low=(n,1 if s in edge else 0) if status else None
    else:
        status=0
        low=None
    return out,low,status

for d in tags:
    s=d[0]
    for M in reps:
        n=mn(M,s)
        grades,low,status=physical_profile(d,M)
        for (j,b),actual in grades.items():
            w=[1 if k==s or k==j else -1 for k in ids]
            if j<0:
                dfix=0
                eraw=2*a*int(n in edge)
            elif j==n:
                dfix=(2 if b==0 else -2)*(1 if s in edge else -1)*int(n in edge)
                eraw=-a*int(n in edge)
            else:
                dfix=-int(j in edge)
                eraw=0
            assert sp.expand(actual-(f+lam*(w[0]+w[1])+w[2]+2*p*dfix+eraw))==0
        assert (low is None)==(n not in edge)
        minus, low_minus, st_minus=physical_profile(d,M,-1)
        assert low_minus is None and st_minus==0
        for (j,b),actual in minus.items():
            w=[1 if k==s or k==j else -1 for k in ids]
            if j<0:
                dfix=0
                eraw=2*a*int(n in edge)
            elif j==n:
                dfix=(2 if b==0 else -2)*(1 if s in edge else -1)*int(n in edge)
                eraw=-a*int(n in edge)
            else:
                dfix=-int(j in edge)
                eraw=0
            assert sp.expand(actual-(f+lam*(w[0]+w[1])+w[2]-2*p*dfix+eraw))==0


pL,pH,aL,aH,bL,bH=(B[k] for k in ('pL','pH','aL','aH','bL','bH'))
qL=B['s']*aL+B['t']*bL
qH=B['s']*aH+B['t']*bH
assert 6*pL+8*qL-aH>2>2*aH and 2*aL>8*qH>=8*qL>0
assert -2*pL+8*qH-aL<0
assert 6*pL+8*qL-3*aH>0 and -4*pL-aL< -2*pH
assert 2*pL+3*aL-8*qH>0

# Exact rational fixture for the cut orders certified above.
P,Q,A0=(pL+pH)/2,(qL+qH)/2,(aL+aH)/2
values={p:P,q:Q,a:A0,f:0}
def selected(d,n,t):
    M=next(M for M in reps if mn(M,d[0])==n)
    g,low,status=physical_profile(d,M)
    return {j for j,v in g.items() if v.subs(values)>=t},low

d=(0,1,2,3)
for n in (1,2,3):
    K,g=selected(d,n,-1+2*A0)
    assert K==({S,(1,0),(2,0),(2,1)} if n==1 else {(2,0),(2,1)})
    assert g==((1,1) if n==1 else None)
    K,g=selected(d,n,-1+8*Q)
    assert K==({S,(1,0),(2,0),(2,1)} if n==1 else {(1,0),(1,1),(2,0),(2,1)})
d=(2,0,1,3)
for n in (0,1,3):
    K,g=selected(d,n,1-2*(P+4*Q)+2*A0 if n!=3 else 1-2*P)
    assert {x for x in K if x[0]!=3}==({S,(n,1)} if n!=3 else set(product((0,1),repeat=2)))
    assert g==((n,0) if n!=3 else None)

def e(k,n):
    return tuple(int(i==k) for i in range(n))

def add(x,y):
    return tuple(a+b for a,b in zip(x,y))

def span(xs,m):
    r={tuple(0 for _ in xs[0])}
    for x in xs:
        r={tuple((a+j*b)%m for a,b in zip(y,x)) for y in r for j in range(m)}
    return r

for m in (2,3,4,5,6,9):
    # Seven rows s,H1,L1,H2,L2,H3,L3 at cutoff f-1+8q, source site 0.
    z,h,l,u,v,_,_=tuple(e(i,7) for i in range(7))
    X=span([h,u,v,add(z,l)],m)
    Y=span([h,u,v,l],m)
    assert X&Y==span([h,u,v],m)
    def pr(A,I):
        return {tuple(x[i] for i in I) for x in A}
    def restrict(A,I):
        return pr({x for x in A if not any(x[j] for j in range(len(x)) if j not in I)},I)
    assert pr(X,(1,2))==pr(Y,(1,2))
    assert len(restrict(Y,(1,2)))==m*len(restrict(X,(1,2)))
    assert pr(X,(3,4))==pr(Y,(3,4))==restrict(X,(3,4))==restrict(Y,(3,4))
    # Five rows s,H0,L0,H1,L1 after B3^- at source site 2, mixed clocks.
    z,h0,l0,h1,l1=tuple(e(i,5) for i in range(5))
    g0,g1=add(z,h0),add(z,h1)
    X0=span([l0,g0],m)
    X1=span([l1,g1],m)
    W=span([h0,l0,h1,l1],m)
    both=W&span([l0,l1,g0,g1],m)
    q01=tuple(a-b for a,b in zip(h0,h1))
    assert W&X0==span([l0],m) and W&X1==span([l1],m)
    assert both==span([l0,l1,q01],m)
    # Returned pair equations and third compensation output on the fixed cut.
    assert {(x,y,z) for x,y,z in product(range(m),repeat=3) if y==x==z}=={
        (x,x,x) for x in range(m)}
    assert {(x,y,z) for x,y,z in product(range(m),repeat=3) if y==x==z and -x%m==0}=={
        (0,0,0)}
print("Actual 168-row pins: 72 chart packets, signed fixed-quarter grades and finite cut witnesses verified.")
