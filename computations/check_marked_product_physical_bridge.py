#!/usr/bin/env python3
"""Actual word/weight bridge between the CP396 pins and CP374 slot marks."""
from itertools import product
from math import gcd
from pathlib import Path
from runpy import run_path

P=run_path(str(Path(__file__).with_name("check_literal_bit_pasting.py")))
A=run_path(str(Path(__file__).with_name("check_tag_mixed_global_grade_record.py")))
tags,S,probe,at=(A[k] for k in ('tags','S','probe','at'))
ID=tuple(range(4))
kw={0:1,1:2,2:1,3:2}
wild={w for w in P['W6'] if P['bit'](w,0) or P['bit'](w,3)}
a,b,c,d,e,f=P['W6']
assert wild=={a,b,d,e,f}
sent={s:probe(s,n,0,1) for s,n in kw.items()}
dead={s:probe(s,n,0,-1) for s,n in kw.items()}
for d0 in tags:
    r=d0[0]
    for s,n in kw.items():
        H,ell=at(d0,*sent[s])
        Z,z=at(d0,*dead[s])
        expected={(j,k) for j in ID if j!=r for k in (0,1)}
        expect=expected-{(n,0)} if r==s else expected
        assert H==Z==expect and z is None and ell==((n,0) if r==s else None)
def word2(i,j): return (1<<(3-i))+(1<<(3-j))
for w,k in product(wild,(0,1)):
    src=[s for s,j in product(ID,ID)
         if s!=j and word2(s,j)==w and (k==1 or kw[s]!=j)]
    assert src

old=P['P']
states=('0312','0132','0231')
p0,p1,p2=(tuple(map(int,t)) for t in states)
assert set(old[p0][1,5])=={a,f}
assert set(old[p1][0,5])==set(old[p2][0,5])=={c,d}
assert P['W'][p1][0]==P['W'][p2][0]==c
g=(0,1,3,2)
assert P['word'](g,c)==b and P['word'](g,d)==e
assert P['word'](g,a)==a and P['word'](g,f)==f
carried={P['word'](g,w) for w in wild}
assert carried==set(P['W6'])-{b} and b in wild
for p0 in (p0,p1,p2):
    q=P['cpl'](g,p0)
    assert P['W'][q]==tuple(P['word'](g,w) for w in P['W'][p0])
    for (j,h),ww in old[p0].items():
        WW=tuple(P['word'](g,w) for w in ww)
        k=next(j for j,U in enumerate(P['E']) if U==set(WW))
        assert old[q][k,h]==WW

def U(m,k):
    q,r=divmod(k,7)
    return tuple(pow(6,q,m) if i==r else 0 for i in range(7))
def add(m,x,y): return tuple((u+v)%m for u,v in zip(x,y))
def sc(m,k,x): return tuple(k*u%m for u in x)
def shift(m,k,x):
    for _ in range(k):
        x=((6*x[-1])%m,)+x[:-1]
    return x
def plus(I,J): return tuple(gcd(i,j) for i,j in zip(I,J))
def mod(x,I): return tuple(a%b for a,b in zip(x,I))
def power(m,k): return tuple(P['masks'](k,m))

def prod_div(A,B):
    from math import prod
    assert all(a%b==0 for a,b in zip(A,B))
    return prod(a//b for a,b in zip(A,B))

def check(p,h):
    m=p**h
    zero=(0,)*7
    I4,I5,I7=map(lambda k:power(m,k),(4,5,7))
    J4=plus(tuple(gcd(m,2*i) for i in power(m,8)),power(m,11))
    J5=plus(tuple(gcd(m,2*i) for i in power(m,10)),power(m,12))
    assert all(i%j==0 for i,j in zip(J4,I7))
    UJ4=(gcd(m,6*J4[-1]),)+J4[:-1]
    R=plus(UJ4,J5)
    for i in range(7):
        z=sc(m,I7[i],U(m,i))
        b=z
        for k in range(1,4):
            b=add(m,b,sc(m,(-1)**k,shift(m,k,z)))
        assert mod(add(m,add(m,b,shift(m,1,b)),sc(m,-1,z)),J4)==zero
    j=add(m,U(m,11),sc(m,2,U(m,8)))
    assert mod(j,J4)==mod(j,I5)==zero
    assert (mod(j,J5)!=zero)==(p in (2,3) and h>=2)
    if p==2:
        assert R==J5 and mod(j,J5)==mod(U(m,11),J5)
    if p==3:
        assert R==power(m,9) and mod(j,J5)==mod(sc(m,2,U(m,8)),J5)
    if p in (2,3) and h>=2:
        n=11 if p==2 else 8
        z=shift(m,5,U(m,n-5))
        assert mod(z,J4)==zero and mod(z,R)!=zero
        assert U(m,8)!=zero
        r=U(m,7)
        assert mod(sc(m,-1,add(m,r,shift(m,1,r))),UJ4)!=zero
    if p==3 and h>=2:
        delta_a,delta_b=U(m,4),sc(m,-1,U(m,4))
        assert add(m,delta_a,delta_b)==zero
        short,long=shift(m,4,delta_a),shift(m,5,delta_b)
        assert mod(short,J4)==mod(long,J4)==zero and mod(long,J5)!=zero
        assert long==sc(m,-1,shift(m,1,short))
        assert (prod_div(J5,R),prod_div(J5,J4))==(3,9)
    if p==2 and h>=2: assert (prod_div(J5,R),prod_div(J5,J4))==(1,2)
    for i,u in product(range(7),range(min(m,4))):
        r=sc(m,u,U(m,i))
        x=shift(m,4,r)
        assert shift(m,5,r)==shift(m,1,x)

for p in (2,3,5,7):
    for h in range(1,6):
        check(p,h)

# Physical valuation exponents of the old, relative and saturated monic rails.
def powers_under(cut,scale,saturated,k):
    basis=range(cut) if saturated else range(0,cut,scale)
    return {scale*k+j+7*h for j in basis for h in range(cut//7+1)
            if scale*k+j+7*h<cut}
def layers(p,scale,sat):
    N=64
    power=lambda k:powers_under(N,scale,sat,k)
    v=7 if p==2 else 0
    J4={e+v for e in power(8) if e+v<N}|power(11)
    J5={e+v for e in power(10) if e+v<N}|power(12)
    return J4-J5,{e+scale for e in J4 if e+scale<N}-J5,J5
for p,scale,sat,K,wK in (
    (2,1,True,{11},set()),(3,1,True,{8,9},{9}),
    (2,2,False,{22,23,25},{25}),(2,2,True,{22,23},set()),
    (3,3,False,{24,27,31,34,38,41},{27,34,41}),
    (3,3,True,{24,25,26,27,28,29},{27,28,29}),
):
    K0,wK0,J5=layers(p,scale,sat)
    assert (K0,wK0)==(K,wK)
    assert 10*scale+(7 if p==2 else 0) in J5
    if p==3 or scale>1:
        assert 8*scale+(7 if p==2 else 0) in K
assert 11 in layers(2,1,True)[0] and 12 in layers(2,1,True)[2]
print("Actual five-word pins, transported old slot/reciprocal tags, raw G/F lift conditions and monic tag layers verified.")
