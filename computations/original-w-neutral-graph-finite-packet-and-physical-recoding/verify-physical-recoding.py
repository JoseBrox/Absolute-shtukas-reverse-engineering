from fractions import Fraction as Q
from itertools import product

letters=tuple(product((0,1),repeat=2))
g=lambda a:(a[0],a[0]^a[1])
labels=lambda a:(a[0],a[1],a[0]^a[1])
for w in letters:
    x,y,z=labels(w)
    assert g(g(w))==w and labels(g(w))==(x,z,y)
for a,b in product(letters,repeat=2):
    # The all-ones PHYSICAL partition reports the whole pair or nothing.
    # This is not a test of Hamming weight of a raw binary word.
    assert (a==b)==(g(a)==g(b))
    assert (a[0]==b[0])==(g(a)[0]==g(b)[0])
gperm=tuple(letters.index(g(w)) for w in letters)

# Fixed score separation, on the guarded original EG cube and scale.
sigma=Q(1)
eps=sigma/48000000
r=eps/4
Delta=eps*1000
guards=0
for a,t,dr,er in product((Q(42,100),Q(43,100),Q(44,100)),
                         (Q(95,100),Q(96,100),Q(98,100)),(64,128),(16,32)):
    t0=t-Delta/2
    delta=r/dr
    eta=delta/er
    v=t0-r/2
    ilo,ihi=t0-r/8,t0+r/8
    jlo,jhi=a-3*r/2+eta,a-r/2-3*delta/2
    assert t0-a>Q(1,2) and jlo<jhi<v<ilo<ihi
    for theta in (-eta/8,0,eta/8):
        tau=-r+theta
        assert t0+tau<ilo<ihi<t0-tau
        guards+=1

def basis(i):
    return tuple(int(k==i) for k in range(4))

def span(gens,m):
    out={(0,0,0,0)}
    for g0 in gens:
        out={tuple((a+j*b)%m for a,b in zip(w,g0))
                      for w in out for j in range(m)}
    return out

def length(A,p):
    d=len(A); n=0
    while d>1:
        assert d%p==0
        d//=p; n+=1
    return n

def masks(i):
    return {j for j in range(4) if (i>>j)&1}

def cp(P,m):
    return span((basis(i) for i in P),m)

def runproj(w,S):
    return tuple(x if i in S else 0 for i,x in enumerate(w))

checks=0
repair=0
for p,h in ((2,1),(2,2),(2,3),(3,1),(3,2),(5,1),(7,1)):
    m=p**h
    full=cp(set(range(4)),m)
    for k in range(16):
        P=masks(k)
        P1={gperm[i] for i in P}
        Q0=set(range(4))-P1
        b=len(P-P1)
        Pm=cp(P,m); P1m=cp(P1,m); Qm=cp(Q0,m)
        assert length({runproj(x,P) for x in Qm},p)==h*b
        assert length(Pm,p)+length(P1m,p)-2*length(Pm&P1m,p)==2*h*b
        checks+=1
        for s in (1,2):
            # Candidate repaired noncoordinate submodules and read, for the
            # length inequality only; these are not asserted as true W marks.
            Pst=span([basis(i) for i in P&P1]+[(1,s,0,0)],m)
            T0=Qm
            Ts=span([basis(i) for i in Q0 if i!=0]+[(1,0,s,0)],m)
            def J(w):
                y=list(runproj(w,P))
                y[2]=(y[2]+s*w[0])%m
                return tuple(y)
            ej=length({tuple((a-bb)%m for a,bb in zip(J(x),runproj(x,P))) for x in full},p)
            e0=length(Pst,p)+length(Pm,p)-2*length(Pst&Pm,p)
            e1=length(Pst,p)+length(P1m,p)-2*length(Pst&P1m,p)
            et=length(Ts,p)-length(Ts&T0,p)
            actual=length({J(x) for x in Ts},p)
            assert 2*h*b<=e0+e1
            assert actual<=h*b+et+ej<=Q(e0+e1,2)+et+ej
            repair+=1

def tr(a):return tuple(zip(*a))
def mm(a,b):return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in tr(b)) for r in a)
def add(a,b):return tuple(tuple(x+y for x,y in zip(r,t)) for r,t in zip(a,b))
def sm(a,c):return tuple(tuple(x*c for x in r) for r in a)
def det(a):return a[0][0]*a[1][1]-a[0][1]*a[1][0]
def rk3(a):return 2 if det(a)%3 else int(any(x%3 for r in a for x in r))
Id=((1,0),(0,1))
Z=((0,0),(0,0))
wedge=0
for i,j,k,l,v in product(range(-2,3),range(-1,2),range(-1,2),range(-1,2),range(-1,2)):
    U=((1,i),(0,-1))
    V=((-1,v),(0,1))
    A=((i,j),(k,l))
    C=add(mm(A,V),sm(mm(U,A),-1))
    D=mm(C,V)
    assert mm(U,U)==mm(V,V)==Id and add(mm(U,C),mm(C,V))==Z
    assert D==add(A,sm(mm(mm(U,A),V),-1))
    assert rk3(C)==rk3(D)
    for ratio in (Q(1,2),Q(1),Q(3,2)):
        G=add(Id,sm(mm(tr(D),D),ratio**2))
        literal=add(mm(tr(V),V),sm(mm(tr(C),C),ratio**2))
        assert mm(mm(tr(V),G),V)==literal
        assert det(literal)==det(G)>=(1+ratio**2)**rk3(D)
        wedge+=1

print(f"4 literal two-bit changes; 16 physical partition checks; {guards} fixed-score margins")
print(f"{checks} all-depth coordinate mismatch controls; {repair} finite named-repair checks")
print(f"{wedge} exact recoding wedge and calibrated-minor controls; no native finite EG model or Gram evaluated")
