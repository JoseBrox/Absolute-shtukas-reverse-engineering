"""Independent low-degree check: actual nonconstant integral ordinary shadow,
formal source equations, and sharp full-vector losses at 2 and 3."""
from fractions import Fraction as Q
from math import factorial
from itertools import product

L=8
def add(*fs):
    r={}
    for f in fs:
        for i,v in f.items():r[i]=r.get(i,Q(0))+v
    return {i:v for i,v in r.items() if v}
def sc(a,f):return {i:a*v for i,v in f.items() if a*v}
def mul(f,g):
    r={}
    for (i,j),v in f.items():
        for (k,l),w in g.items():
            if i+k+j+l<=L:r[(i+k,j+l)]=r.get((i+k,j+l),Q(0))+v*w
    return {i:v for i,v in r.items() if v}
def der(f,k):return {(i-(k==0),j-(k==1)):v*(i,j)[k] for (i,j),v in f.items() if (i,j)[k]}
def log(f):
    assert (0,0) not in f
    F={(0,0):Q(1)};terms=[]
    for n in range(1,L+1):
        F=mul(F,f);terms.append(sc(Q((-1)**(n-1),n),F))
    return add(*terms)
one={(0,0):Q(1)};u={(1,0):Q(1)};v={(0,1):Q(1)}
Y={(i,j):Q((-1)**(i+j),factorial(i)) for i in range(L+1) for j in range(L+1-i)}
X=add(Y,sc(-1,one))
# y1/ζ=(1+v)(1+X); the actual log pivot must be u.
assert sc(-1,log(add(mul(add(one,v),Y),sc(-1,one))))==u
# x(0,v)=1/(1+v)-1 is an integral, nonconstant shadow.
assert all(X.get((0,j),0)==(-1)**j for j in range(1,L+1))
assert all((factorial(i)*a).denominator==1 for (i,j),a in X.items())
assert X[(2,0)]==Q(1,2)
G=sc(-1,log(mul(v,X)))
assert all(sum(e)==L for e in add(der(G,0),mul(mul(v,X),der(G,0)),mul(v,der(X,0))))
assert all((factorial(i)*a if i else j*a).denominator==1 for (i,j),a in G.items())
def val(a,p):
    if not a:return 10**6
    m=0
    while a%p==0:a//=p;m+=1
    return m
def qval(a,p):return 10**6 if not a else val(a.numerator,p)-val(a.denominator,p)
checked=0
for p,k,i,j in product((2,3),range(1,4),range(1,6),range(1,5)):
    # In the normalized source take z2=ζ (1+X) v^j, subgroup b2=0.
    # ζ is a common unit, so check rational components only.
    G0={(a,b+j):c for (a,b),c in Y.items() if a+b+j<=L}
    if i+j>L:continue
    M=factorial(i);s=val(M,p)
    V=sc(p**(k+s-1),G0)
    assert qval(V[i,j],p)==k-1
    assert all(qval((factorial(a) if a else b)*c,p)>=k+s-1 for (a,b),c in V.items())
    # Ordinary-pivot variant: discrepancy -log(1+v) times p^(k+s-1); v^i clearer i.
    s0=val(i,p)
    V0=sc(-p**(k+s0-1),log(v))
    assert qval(V0[0,i],p)==k-1
    assert all(qval(b*c,p)>=k+s0-1 for (a,b),c in V0.items())
    checked+=1
print(f"PASS: exact nonconstant mixed-shadow source chart through order {L}; {checked} sharp paired full-jet checks at 2 and 3.")
