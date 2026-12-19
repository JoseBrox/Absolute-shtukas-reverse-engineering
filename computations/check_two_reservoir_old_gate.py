#!/usr/bin/env python3
"""Base-only old-240 certificates: no phased-candidate or independent-pair constraints."""
from pathlib import Path
import runpy
from collections import Counter
from itertools import product
from fractions import Fraction as Q
L=runpy.run_path(Path(__file__).with_name('check_seventh_active_overlap_cone.py'))
J,W=L['J'],L['W']
canon,sig,rel=(J[k]for k in ('canon','signature','relations'))
orbit=L['orbit2']
old=J['old']
base=L['Y']+L['Z']+L['T']+L['A4']+L['A5']+L['A6']+L['R7']
oldpart=set([P for _,P,_ in old]+J['base']+J['R']+base)
def nkey(P):return ''.join('%x'%n for n in P)
def cell(w):
    a,B=w[:2],w[2:]
    return (0 if a==(1,1) else 1 if a[0]==1 else 2)*2+(B!=(1,1))
def canon_pair(P,V):
    a,b=sz(P),sz(V)
    if a<b:return a,b,sig(P,V)
    if a>b:return b,a,sig(V,P)
    return a,b,min(sig(P,V),sig(V,P))
def pt(a):return Q(a),Q(a)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[1],-a[0]
def sub(a,b):return add(a,neg(b))
def mul(a,b):
    v=[s*t for s,t in product(a,b)];return min(v),max(v)
def strict(a):return a[0]>0 or a[1]<0
def div(a,b):
    assert strict(b)
    return mul(a,(1/b[1],1/b[0]))
def ln(x):
    z=(x-1)/(x+1);N=13
    v=2*sum(z**(2*i+1)/(2*i+1) for i in range(N))
    return v,v+2*z**(2*N+1)/((2*N+1)*(1-z*z))
def lg(n):
    k=n.bit_length()-1
    return add(pt(k),div(ln(Q(n,2**k)),ln(Q(2))))
LL={n:lg(n)for n in range(1,17)}
p=sub(pt(1),mul(pt(Q(3,8)),LL[3]))
def es(m):
    h=pt(4)
    for n in m:h=sub(h,mul(pt(Q(n,16)),LL[n]))
    return h
def sz(P):return tuple(sorted(Counter(P).values()))
def gen(only_one=False):
    for A in product(range(2 if only_one else 3),repeat=6):
        yield canon(i if not A[cell(w)] else -A[cell(w)] for i,w in enumerate(W))
    if only_one:return
    # Nontrivial reservoir transposition: only chi from the A swap survives.
    for parts in (2,3):
        for phi in range(2 if parts==3 else 1):
            yield canon(-1-(int(w[1]==1)^(phi and w[2:]==(1,1)))
                        if cell(w)>=4 and (parts>>(cell(w)-4))&1 else i
                        for i,w in enumerate(W))
O=[]
for i,(name,V,(a,b,c,d)) in enumerate(old):
    O.append((i,name,V,sz(V),(Q(a),Q(b),Q(c),Q(d)),es(sz(V))))
def calc(v):return add(pt(v[0]),mul(pt(v[1]),p))
def gate(P):
    marg=sz(P); h=es(marg); seen={}; px=None
    # Old rows are compared to only the single proposed base orientation.
    R=P; j=0
    for i,name,V,m,l,hv in O:
        Y=sig(R,V); s=(m,Y if marg!=m else min(Y,sig(V,R)))
        cand=[]
        if s in seen:
            u,ii,jj=seen[s];t=tuple(a-b for a,b in zip(l,u))
            if any(t):cand.append((t,pt(0),('alias',ii,jj,i,j)))
        else:seen[s]=(l,i,j)
        f,g,_=rel(R,V)
        if f:cand.append((l,h,('refined',i,j)))
        if g:cand.append((l,hv,('refines',i,j)))
        for (A,B,C,D),rhs,w in cand:
            a=calc((A-B,C-D)); b=sub(mul(calc((B,D)),mul(h,pt(Q(1,2)))),rhs)
            if A==B and C==D:
                if strict(b):return False,
            elif strict(a):
                z=div(neg(b),a)
                if px is None:px=z
                else:
                    px=(max(px[0],z[0]),min(px[1],z[1]))
                    if px[0]>px[1]:return False,
    return True,px
def check(only_one):
    cases=Counter(); passkeys={}
    univ=sorted(set(gen(only_one)))
    for P in univ:
        if P in oldpart or len(set(P))==1:cases['old/constant']+=1; continue
        if len(set(orbit(nkey(P))))!=6:cases['not six']+=1; continue
        ok,*w=gate(P);cases['survives' if ok else 'fails']+=1
        if ok:passkeys[nkey(P)]=w[0]
    return len(univ),cases,passkeys
CAND=('0000012340005000','0111122231114111','0111123401110111',
      '0111123450006000','0123044450006000','0123400054446444',
      '0123444450006000','0123444456667666')
if __name__=='__main__':
    # One-reservoir cutoff (separate exhaustiveness).
    n,c,k=check(True)
    assert (n,c,set(k))==(62,{'old/constant':4,'not six':13,'fails':44,'survives':1},{CAND[0]})
    n,c,k=check(False)
    assert (n,c,set(k))==(305,{'old/constant':13,'not six':27,'fails':257,'survives':8},set(CAND))
    print("single reservoir exact old 240: 62 physical candidates; 44 exclusions; one surviving new orbit")
    print("two reservoirs exact old 240: 305 physical candidates; 257 exclusions; eight surviving new orbits")
