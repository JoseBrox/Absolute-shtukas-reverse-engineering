"""Exact quadratic-ring and marked-winding checks, not numerical gap estimates."""
from math import factorial
from collections import defaultdict

def add(x,y):
    return x[0]+y[0],x[1]+y[1]

def mul(x,y):
    return x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0]

def sc(k,x):
    return k*x[0],k*x[1]

def gm(A,B):
    C=defaultdict(int)
    for x,a in A.items():
        for y,b in B.items():
            C[add(x,y)]+=a*b
    return {x:a for x,a in C.items() if a}

def pm(A,B):
    C=[(0,0)]*(len(A)+len(B)-1)
    for i,x in enumerate(A):
        for j,y in enumerate(B):
            C[i+j]=add(C[i+j],mul(x,y))
    return C

def val(A,x):
    y=(0,0)
    for a in reversed(A):
        y=add(mul(y,x),a)
    return y

G=gm({(0,0):1,(1,1):-2},{(0,0):1,(1,-1):-2})
F=gm(G,{sc(-1,x):a for x,a in G.items()})
assert len(F)==9 and F[(0,0)]==sum(x*x for x in G.values())==25
for den,lam,want,cases in [(1,1,32,((9,2),(25,0))), (3,9,209952,((7,4),(49,18),(9,0)))]:
    nodes={sc(lam//den,x):a for x,a in F.items()}
    roots=[x for x in nodes if x!=(0,0)]
    P=[(1,0)]
    for x in roots:
        P=pm(P,[sc(-1,x),(1,0)])
    assert P[0]==(want,0)
    for ell,expected in cases:
        h=[(0,0)]*(ell-1)+[(1,0)]
        for _ in range(ell):
            h=pm(h,P)
        V={x:(0,0) for x in nodes}
        d=h
        for k in range(len(h)):
            if k>=ell-1:
                numer=lam**k
                denom=factorial(ell-1)
                for x in nodes:
                    y=sc(numer,val(d,x))
                    assert all(a%denom==0 for a in y)
                    V[x]=add(V[x],tuple(a//denom for a in y))
            else:
                assert all(val(d,x)==(0,0) for x in nodes)
            d=[sc(j,a) for j,a in enumerate(d) if j]
        J=(0,0)
        for x,a in nodes.items():
            J=add(J,sc(a,V[x]))
        assert J[1]==0
        assert J[0]%ell==expected==25*lam**(ell-1)*want**ell%ell

def affine_row(m,r):
    return sum(r),sum(a*b for a,b in zip(m,r))
assert affine_row((0,1,2),(1,-2,1))==(0,0)
assert affine_row((0,1,5),(1,-2,1))==(0,3)
for r in ((-5,-1,6,0),(-1,-5,0,6),(-1,-1,1,1)):
    assert affine_row((0,6,1,5),r)==(0,0)
assert sum((x+5*y)%6==0 for x in range(6) for y in range(6))==6
print("Verified exact Hermite congruences, bad moduli, winding, and a nonsaturated basis.")

def gmq(A,B):
    C=defaultdict(lambda:(0,0))
    for x,a in A.items():
        for y,b in B.items():
            C[add(x,y)]=add(C[add(x,y)],mul(a,b))
    return {x:a for x,a in C.items() if a!=(0,0)}
def coeff_conj(A): return {k:(a,-b) for k,(a,b) in A.items()}
def label_conj(A): return {(a,-b):c for (a,b),c in A.items()}
def rev(A): return {sc(-1,k):c for k,c in A.items()}

F={(0,0):(1,0),(0,1):(0,1),(1,1):(1,1)}
N0=gmq(F,coeff_conj(F))
assert all(b==0 for a,b in N0.values())
N={k:a for k,(a,b) in N0.items()}
assert N=={(0,0):1,(1,1):2,(0,2):-2,(1,2):-4,(2,2):-1}
A=gm(N,label_conj(N)); B=gm(A,rev(A))
assert (len(A),len(B),B[(0,0)])==(17,65,1108)
assert B[(0,0)]==sum(x*x for x in A.values())

F={(0,0):1,(1,0):1,(0,1):1}
A=gm(F,label_conj(F)); B=gm(A,rev(A))
assert (len(A),len(B),B[(0,0)])==(7,21,13)
G=[(1,0)]
for x in B:
    if x!=(0,0): G=pm(G,[sc(-1,x),(1,0)])
assert G[0]==(12544,0) and all(b==0 for a,b in G)
for ell,expected in [(7,0),(9,4),(25,12)]:
    h=[(0,0)]*(ell-1)+[(1,0)]
    for _ in range(ell): h=pm(h,G)
    W={x:(0,0) for x in B}; d=h; fac=factorial(ell-1)
    for _ in range(len(h)):
        for x in B:
            y=val(d,x)
            assert all(a%fac==0 for a in y)
            W[x]=add(W[x],tuple(a//fac for a in y))
        d=[sc(j,a) for j,a in enumerate(d) if j]
    J=(0,0)
    for x,c in B.items(): J=add(J,sc(c,W[x]))
    assert J[1]==0 and J[0]%ell==expected==13*12544**ell%ell

def grouped_prime_phase(terms,q):
    # For q prime, integral phase polynomials are zero modulo Phi_q
    # exactly when the coefficients of residues 0,...,q-1 all agree.
    table=defaultdict(lambda:[0]*q)
    for freq,winding,c in terms: table[freq][winding%q]+=c
    return {freq:tuple(v[i]-v[-1] for i in range(q-1))
            for freq,v in table.items() if len(set(v))>1}
assert not grouped_prime_phase([((0,2),j,1) for j in range(3)],3)
assert grouped_prime_phase([((0,2),0,1),((0,2),1,1)],3)=={(0,2):(1,1)}
freq=add((0,1),(2,1))
assert freq==sc(2,(1,1))
for w in (2,9):
    assert not grouped_prime_phase([(freq,w,1),(freq,2,-1)],7)
assert grouped_prime_phase([(freq,3,1),(freq,2,-1)],7)
print("Exact fixed-label, exponent, torsion, and affine-frequency checks passed.")
