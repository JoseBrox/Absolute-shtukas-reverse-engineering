"""Actual lower-clock mixed records with singleton sources deleted."""
from itertools import combinations, product
from math import gcd
from pathlib import Path
from runpy import run_path

D=run_path(str(Path(__file__).with_name("check_multi_grade_selective_window.py")))
tags,ids,lowprobe,lowrec,lowinside,stage,rec=(
    D[k] for k in ('tags','ids','lowprobe','lowrec','lowinside','stage','rec'))
tri=((0,1),(1,2),(0,2))
square=((0,1),(1,2),(2,3),(0,3))
anc=tri+((0,3),)

def ports(e):
    i,j=e
    return ((i,j,0),(i,j,1),(j,i,0),(j,i,1))

for s,n,b in product(ids,ids,(0,1)):
    if s==n:
        continue
    P=lowprobe(s,n,b)
    for d in tags:
        rec0=(True,frozenset(),None)
        if d[0]==s:
            rec0=(True,frozenset({(n,0)}),None) if b==0 else (True,frozenset(),(n,1))
        assert lowrec(d,P)==rec0

bits=[{s} for s in ids]+[set(e) for e in combinations(ids,2)]
def actual_union(E,C):
    out={tuple(sorted(w)) for w in bits if any(set(e)<=w for e in E)
         or any(w=={s} for s in C)}
    assert out==set(E)|{(s,) for s in C}
    return out

def image(E,C,m):
    return {tuple((x[i]+x[j])%m for i,j in E) for x in product(range(m),repeat=4)
            if all(x[i]==0 for i in C)}

def coord_ideals(I,E,m):
    return [{a for a in range(m) if tuple(a if i==j else 0 for j in range(len(E))) in I}
            for i in range(len(E))]

def subedges(E):
    for k in range(len(E)+1):
        yield from combinations(E,k)

for mod in (2,3,4,5,8,9):
    for E,C in ((tri,()),(square,()),(anc,(3,))):
        actual_union(E,C)
        for J in subedges(E):
            I=image(J,C,mod)
            if J!=E and not (E==anc and J==tri):
                assert len(I)==mod**len(J)
            if J==tri:
                assert len(I)==mod**3//gcd(2,mod)
                assert all(sum(y)%gcd(2,mod)==0 for y in I)
                assert all(v==set(range(0,mod,gcd(2,mod)))
                           for v in coord_ideals(I,J,mod))
        J=image(E,C,mod)
        ideals=coord_ideals(J,E,mod)
        if E==square:
            assert len(J)==mod**3
            assert all((u-v+w-z)%mod==0 for u,v,w,z in J)
            assert ideals==[{0}]*4
        if E==anc:
            assert len(J)==mod**3
            assert all((u-v+w-2*z)%mod==0 for u,v,w,z in J)
            assert ideals[:3]==[{0}]*3
            assert ideals[3]=={a for a in range(mod) if 2*a%mod==0}

def check_witness(E,C,m,e0,a):
    e=E[e0]
    p,Q,*_=ports(e)
    d0=next(d for d in tags if d[0]==p[0])
    d1=next(d for d in tags if d[0]==Q[0] and d!=d0)
    t0,t1=(p[1],p[2]),(Q[1],Q[2])
    diff={(d0,t0):a,(d1,t1):-a}
    v={(d0,t0):a}
    pair={z:v.get(z,0)-diff.get(z,0) for z in set(v)|set(diff)}
    assert lowinside(pair,lowprobe(*p),m)
    for J in E:
        for q in ports(J):
            if q!=p:
                assert lowinside(v,lowprobe(*q),m)
    assert sum(diff.values())%m==0
    Y=tuple(a if j==e0 else 0 for j in range(len(E)))
    return Y in image(E,C,m)

for m in (2,3,4,6,9):
    for i in range(3):
        assert check_witness(tri,(),m,i,1)==(m%2==1)
    for i in range(4):
        assert not check_witness(square,(),m,i,1)
    for i in range(3):
        assert not check_witness(anc,(3,),m,i,1)
    for a in range(m):
        assert check_witness(anc,(3,),m,3,a)==(2*a%m==0)

g=(0,1,3,2)
moved=tuple(tuple(sorted(g[i] for i in e)) for e in tri)
for i,n,b in (t for e in tri for t in ports(e)):
    F=lowprobe(i,n,b)
    M,E,k,eps=F
    EE=tuple(sorted(g[j] for j in E))
    ph=tuple(eps[E.index(g[j])] for j in EE)
    MM=frozenset(frozenset(g[q] for q in e) for e in M)
    FF=(MM,EE,g[k],ph)
    for d in tags:
        x,Z,L=lowrec(d,F)
        def move(z):
            return (-1,-1) if z==(-1,-1) else (g[z[0]],z[1])
        dd=tuple(g[j] for j in d)
        assert lowrec(dd,FF)==(x,frozenset(map(move,Z)),None if L is None else move(L))
assert len(image(moved,(),4))==4**3//2
J=tuple(e for e in tri if e in moved)
assert J==((0,1),) and len(image(J,(),4))*4**(3-len(J))==4**3

M0=frozenset((frozenset((1,2)),frozenset((0,3))))
F=(M0,(1,2),3,(1,-1))
G=stage(1,2,1,1,0)
def free(F,s,t,b):
    d=next(d for d in tags if d[0]==s)
    x,Z,L=rec(d,F)
    return (t,b) not in Z and (t,b)!=L
for K in (F,G):
    for i,j in tri:
        assert any(free(K,s,t,b) for s,t in ((i,j),(j,i)) for b in (0,1))
for b in (0,1):
    assert (1,b) in rec(next(d for d in tags if d[0]==0),F)[1]
    assert (0,b) in rec(next(d for d in tags if d[0]==1),G)[1]
print("Source-deleted triangle, square and attachment: actual arity, ideals, transported and upper witnesses verified.")
