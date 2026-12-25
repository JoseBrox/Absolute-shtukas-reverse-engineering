from math import gcd
from random import Random

# Literal six W coefficient columns. The finite carrier below is an
# independent algebra control for the two frames, not a physical W model.
COLS=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
n=7
zero=(0,)*n
unit=[tuple(int(i==j) for i in range(n)) for j in range(n)]
def add(*xs):return tuple(map(sum,zip(*xs)))
def scale(k,x):return tuple(k*a for a in x)
def mod(x,m):return tuple(a%m for a in x)
def sub(x,y):return add(x,scale(-1,y))
def filt(x,inds):return tuple(a if i in inds else 0 for i,a in enumerate(x))
def pi(b,x):return filt(x,range(b))
def rho(f,x):return sub(pi(f,x),scale(sum(x[f:]),unit[1]))
def tt(i):return add(unit[i],unit[1])
def synth(A,B,C,D,E,F):
    return add(A,B,C,E),add(scale(2,A),C,D),add(C,scale(3,E),F)
def gens(end):
    a,b,c,d,e,f=end
    domains=[unit[:a],unit[b:],unit[:c],unit[d:],unit[:e],[tt(j) for j in range(f,n)]]
    return [tuple(t for s in col for t in scale(s,vec)) for col,dom in zip(COLS,domains) for vec in dom]
def flatten(y):return sum(y,())
def imlen(G,p,h):
    m=p**h
    rows=[list(mod(q,m)) for q in G]
    length=0
    for i in range(min(len(rows),3*n)):
        pv=None
        for r in range(i,len(rows)):
            for c in range(i,3*n):
                x=rows[r][c]
                if not x:continue
                k=0
                while x%p==0:x//=p;k+=1
                if pv is None or k<pv[0]:pv=(k,r,c)
                if k==0:break
            if pv and pv[0]==0:break
        if pv is None:break
        k,r,c=pv
        rows[i],rows[r]=rows[r],rows[i]
        for q in rows:q[i],q[c]=q[c],q[i]
        t=p**k
        u=rows[i][i]//t
        for j in range(i+1,len(rows)):
            x=rows[j][i]//t
            if x:
                for l in range(i,3*n):
                    rows[j][l]=(u*rows[j][l]-x*rows[i][l])%m
                assert rows[j][i]==0
        length+=h-k
    return length
def solve(y,end,m):
    a,b,c,d,e,f=end
    assert max(a,b)<min(c,d) and max(c,d)<min(e,f)
    y1,y2,y3=y
    Y,W=pi(d,y2),rho(f,y3)
    if sub(Y,pi(c,Y))!=zero or mod(sub(W,pi(e,W)),m)!=zero:return None
    h=lambda x:sub(pi(b,x),pi(a,x)) if a<b else zero
    P0=pi(b,add(W,scale(2,Y),scale(-3,y1)))
    need=mod(scale(-1,h(P0)),m)
    T=[tt(i) for i in range(f,e)]
    k=zero
    if need!=zero:
        # In this controlled pair of frames the crossing has at most
        # one receiver coordinate, e1. This is not assumed in the proof.
        if not T or h(T[0])!=unit[1] or need!=scale(need[1],unit[1]):return None
        u=next((v for v in range(m) if 3*v%m==need[1]),None)
        if u is None:return None
        k=scale(u,T[0])
    I=set(range(b,a));J=set(range(d,c));K=set(range(b,min(e,f)))
    assert I<=K and J<=K and not I&J
    S=sub(sub(W,Y),pi(b,sub(W,Y)))
    SI,SJ=filt(S,I),filt(S,J)
    S0=sub(sub(S,SI),SJ)
    v=tuple(next((q for q in range(m) if 3*q%m==z%m),None) for z in S0)
    if None in v:return None
    AA=add(P0,scale(3,pi(b,k)),SI)
    CC=add(Y,scale(-2,AA),SJ)
    Eb=add(pi(b,add(W,Y,scale(-2,y1))),scale(2,pi(b,k)))
    EE=add(k,Eb,SI,v)
    BB=add(y1,scale(-1,AA),scale(-1,CC),scale(-1,EE))
    DD=add(y2,scale(-2,AA),scale(-1,CC))
    FF=add(y3,scale(-1,CC),scale(-3,EE))
    ss=tuple(mod(z,m) for z in (AA,BB,CC,DD,EE,FF))
    assert mod(sub(ss[0],pi(a,ss[0])),m)==zero and pi(b,ss[1])==zero
    assert mod(sub(ss[2],pi(c,ss[2])),m)==zero and pi(d,ss[3])==zero
    assert mod(sub(ss[4],pi(e,ss[4])),m)==zero and mod(rho(f,ss[5]),m)==zero
    assert tuple(mod(x,m) for x in synth(*ss))==tuple(mod(x,m) for x in y)
    return ss

cases=[(1,2,3,4,5,6),(1,2,4,3,6,5),(2,1,4,3,6,5),
       (2,1,3,4,5,6),(1,3,4,4,6,5),(1,1,4,4,5,5)]
rng=Random(1397)
trials=reconstructed=kc=0
for ends in cases:
    a,b,c,d,e,f=ends;G=gens(ends)
    I,J,T=max(a-b,0),max(c-d,0),max(e-f,0)
    K0=min(e,f)-b-I-J
    rH=int(a<=1<b and T>0)
    for p in (2,3,5,7):
        for h in (1,2):
            m=p**h
            length=imlen(G,p,h)
            v=int(p==3)
            assert len(G)*h-length==(T-rH)*h+rH*v+(I+J)*h+K0*v
            kc+=1
            for i in range(24):
                if i%2:
                    flat=mod(add(*(scale(rng.randrange(m),q) for q in G)),m)
                else:
                    flat=tuple(rng.randrange(m) for _ in range(3*n))
                y=tuple(flat[i:i+n] for i in range(0,3*n,n))
                admission=imlen(G+[flat],p,h)==length
                lift=solve(y,ends,m)
                assert (lift is not None)==admission
                reconstructed+=admission
                trials+=1
for h in (1,2,3):
    m=3**h
    y=(unit[1],unit[4],tt(6))
    assert bool(solve(y,cases[0],m))==(h==1)
    assert bool(solve(y,cases[1],m)) and bool(solve(y,cases[2],m))
    partial=(unit[2],unit[4],tt(6))
    assert bool(solve(partial,cases[4],m))==(h==1)
print(f"{trials} exact direct modular-image comparisons; {reconstructed} full literal reconstructions")
print(f"{kc} homogeneous kernel-length controls, all four original test primes")
print("Fixed full-row phase fixture: positive first-3 only; intermediate partly restored; far negative admits")
