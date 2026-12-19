"""Exact three-digit ghost identities and old/changed monic receiver clocks."""
from itertools import product
from math import comb
import sympy as sp

a,b,c,x,y,z=sp.symbols("a b c x y z")
letters=a,b,c,x,y,z
def expand(f): return sp.Poly(f,*letters,domain=sp.QQ)
def degree_min(f):
    return min(sum(g) for g,t in f.terms() if t)
def pol(f): return f.as_expr()
def ghost(u,v,w,p): return u**(p*p)+p*v**p+p*p*w
for p in (2,3):
    W=lambda u,v:sum((comb(p,j)//p)*u**j*v**(p-j) for j in range(1,p))
    s0=a+x; s1=b+y-W(a,x)
    C=expand((s0**(p*p)-a**(p*p)-x**(p*p)+p*(s1**p-b**p-y**p))/(p*p))
    assert all(t.q==1 for t in C.coeffs())
    assert degree_min(C-expand(W(b,y)))>=2*p-1
    assert expand(ghost(s0,s1,c+z-pol(C),p)-ghost(a,b,c,p)-ghost(x,y,z,p)).is_zero
    if p==2:
        assert C==expand(b*y-(b+y)*a*x+a*x*(a+x)**2)
    m0=a*x; m1=a**p*y+x**p*b+p*b*y
    H=expand(b**p*y**p+((a**p*y)**p+(x**p*b)**p-m1**p)/p)
    assert all(t.q==1 for t in H.coeffs()) and degree_min(H)>=2*p
    m2=p*p*c*z+a**(p*p)*z+x**(p*p)*c+p*b**p*z+p*y**p*c+pol(H)
    assert degree_min(expand(m2-p*p*c*z))>=3
    assert expand(ghost(m0,m1,m2,p)-ghost(a,b,c,p)*ghost(x,y,z,p)).is_zero

CAP=100
def tick(X,k): return {x+k for x in X if x+k<CAP}
def plus(X,Y): return {x+y for x,y in product(X,Y) if x+y<CAP}
def I(clock,k,kind):
    if kind in ("old","sat"): return set(range(clock*k,CAP))
    return {clock*(k+i)+7*j for i in range(CAP//clock) for j in range(CAP//7+1)
            if clock*(k+i)+7*j<CAP}
def J(p,s,k,kind):
    return tick(I(s,2*k,kind),7 if p==2 else 0)|I(s,k+7,kind)

addy={
    "old": ({11:(26,26)}, {11:8}),
    "emb": ({22:(37,37),23:(31,38),25:(33,40)}, {22:15,23:9,25:11}),
    "sat": ({22:(37,37),23:(38,38)}, {22:15,23:16}),
}
for p,kind in product((2,3),("old","emb","sat")):
    s=1 if kind=="old" else p
    j4,j5=J(p,s,4,kind),J(p,s,5,kind)
    K=j4-j5
    P=tick(j4,14)&K
    assert P==({38,41} if p==3 and kind=="emb" else set())
    assert (tick(j4,14+s)&K)==({41} if p==3 and kind=="emb" else set())
    assert not (tick(j4,14+s*p*p)&K)
    assert not (tick(I(s,11,kind),14)&K)
    if p==3 and kind=="emb":
        assert {k:(k+1,k+15) for k in P}=={38:(39,53),41:(42,56)}
        g=lambda k,N:{x for x in I(s,k,kind) if x>=N}
        unc=lambda N:tick(plus(I(s,4,kind),g(4,N)),14)&K
        assert {t:next(N for N in range(30) if t not in unc(N)) for t in sorted(P)}=={38:13,41:16}
    if p!=2: continue
    for carried in (0,1,2):
        Q1=tick(I(s,8,kind),carried*s); Q2=tick(I(s,11,kind),carried*s)
        X=(tick(Q1,7)|Q2)&K
        clocks={t:(max(([t+8] if t-7 in Q1 else [])+([t+15] if t in Q2 else [])),t+15) for t in X}
        assert clocks==(addy[kind][0] if not carried else ({25:(33,40)} if carried==1 and kind=="emb" else {}))
    g=lambda k,N:{x for x in I(s,k,kind) if x>=N}
    unc=lambda N:(tick(plus(I(s,4,kind),g(4,N)),7)|plus(I(s,7,kind),g(4,N))|
                   plus(I(s,4,kind),g(7,N)))&K
    assert {t:next(N for N in range(30) if t not in unc(N)) for t in K}==addy[kind][1]

# Actual signed af/be short witnesses: 18 V^k in the source, then V -> U^3.
def val(n,p):
    if n==0: raise ValueError("use only nonzero test witnesses")
    q=0
    while n%p==0: n//=p; q+=1
    return q
for k,out in ((8,38),(9,41)):
    oldj=k%7; oldc=18*216**(k//7)
    j=3*oldj%7; coeff=oldc*6**(3*oldj//7)
    assert j+7*val(coeff,3)==out
    assert j+7*val(9*coeff,3)==out+14
    assert val(oldc,3)==5 and val(9*oldc,3)==7
# Coefficient ring O/3: equally valid for ramified coefficients.
t0=sp.symbols('t'); Q=sp.Poly(sp.cyclotomic_poly(5,t0),t0,modulus=3)
assert Q.is_irreducible
P=sp.Poly(sp.cyclotomic_poly(15,t0),t0,modulus=3)
assert P==Q**2
def modP(A):
    for j in range(len(A)-1,7,-1):
        a=A[j]%3
        for k in range(8):
            A[j-8+k]-=a*int(P.nth(k))
    return tuple(c%3 for c in A[:8])
E=[]
for w in product(range(3),repeat=8):
    A=[0]*12
    for i,j in product(range(8),range(5)): A[i+j]+=w[i]*int(Q.nth(j))
    E.append(modP(A))
assert len(set(E))==81
print("Three universal ghosts, 6 exact monic profiles, 9K witnesses and the actual O/3 nilpotent ambiguity verified.")
