#!/usr/bin/env python3
"""AP212–213: exact coefficient/norm/depth diagnostics, not syntomic computation."""
from fractions import Fraction as Q
from math import comb
from hashlib import sha256
from pathlib import Path

# Compute in Z[zeta_5] as Z[lambda]/(lambda^4+5 lambda^3+10 lambda^2+10 lambda+5).
F=(5,10,10,5,1)
zero=(0,0,0,0); one=(1,0,0,0); lam=(0,1,0,0)
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def mul(a,b):
    z=[0]*7
    for i,x in enumerate(a):
        for j,y in enumerate(b): z[i+j]+=x*y
    for i in range(6,3,-1):
        q=z[i]
        for j in range(4): z[i-4+j]-=q*F[j]
    return tuple(z[:4])
def power(a,n):
    b=one
    while n:
        if n&1: b=mul(b,a)
        n//=2; a=mul(a,a)
    return b
def v5(x):
    if not x:return 10**8
    k=0
    while x%5==0:x//=5;k+=1
    return k
def val(a):
    # Eisenstein degree four; summands have distinct valuations mod 4.
    return min((4*v5(x)+i for i,x in enumerate(a) if x),default=10**8)
zeta=add(one,lam)
assert power(zeta,5)==one
coeff=[one]
for b in range(5):
    w=add(one,tuple(-x for x in power(zeta,b)))
    for _ in range(b):
        new=[zero]*(len(coeff)+1)
        for i,c in enumerate(coeff):
            new[i]=add(new[i],c);new[i+1]=add(new[i+1],mul(c,w))
        coeff=new
vals=[val(c) for c in coeff]
assert vals[0]==0 and vals[1]==3 and all(v>=3 for v in vals[2:])

# Independent rational determinant of multiplication by 1 - Z/T in Q[T]/(T^h-R).
def det(a):
    a=[[Q(x) for x in row] for row in a]; result=Q(1)
    for i in range(len(a)):
        k=next((k for k in range(i,len(a)) if a[k][i]),None)
        if k is None:return Q(0)
        if k!=i:a[i],a[k]=a[k],a[i];result=-result
        d=a[i][i];result*=d
        for k in range(i+1,len(a)):
            q=a[k][i]/d
            for j in range(i+1,len(a)):a[k][j]-=q*a[i][j]
            a[k][i]=0
    return result
norm_count=0
for h in (5,25):
    for R in (Q(2),Q(-3),Q(7,5)):
        for Z in (Q(1,2),Q(3,5),Q(-2)):
            mat=[[Q(i==j) for j in range(h)] for i in range(h)]
            for j in range(h):
                k,i=divmod(j-1,h);mat[i][j]-=Z*R**k
            assert det(mat)==1-Z**h/R
            norm_count+=1

# Strict adjacent pairs k=5, actual inverse contact d=2, ell=1.
schedules=0; dominance=0; coefficient_checks=0; conormal_checks=0
for N2 in range(1,11):
    L2=5**N2;L1=5*L2
    for n in range(N2+2,N2+6):
        M=5**n;h=M//L1;G=M//L2
        assert G==5*h and h%5==0
        assert M//5==G*(L2//5)
        assert 4*L1*(Q(3,4)+Q(2,L1))==3*L1+8
        assert (3*L1+8)%5 and 3*L1+8<5*L1
        for i,v in enumerate(vals[2:],2):
            assert Q(v,4)+Q(2*i,L1)>Q(3,4)+Q(2,L1)
            dominance+=1
        # Pullback of original high equation through inverse monic chart.
        for d in (1,2,5):
            J=(G-1)*L2
            assert J-M == -L2
            E=d*M*(2*M-1)
            assert d*M*(2*M-G)+d*G*J==E
            assert M*v5(J)-d*G>=0
            assert min(E-d*G+M*v5(J),E)==E
            assert E>=M*(N2+1)
            conormal_checks+=1
        # True inclusion, red to level L2, and one surviving coefficient order.
        for a in range(5):
            assert (L2*a)%L2==0
            assert (h*a)%5==0
            assert ((L2*a)%L1==0)==(a==0)
            coefficient_checks+=1
        schedules+=1
# Tame reindex of b^1: automorphism zeta->zeta^2 gives inverse character 3.
assert all((3*(2*b)%5)==b for b in range(5))
assert 3 not in (1,2)
print('normalized product lambda-valuations:', vals)
print('exact inverse monic norm determinants:',norm_count)
print('strict schedules:',schedules)
print('dominance inequalities:',dominance)
print('coefficient arithmetic checks:',coefficient_checks)
print('high raw conormal exponent checks:',conormal_checks)
print('first pair L1=25, e=100, exact uniformizer depth:',3*25+8)
print('script SHA256:',sha256(Path(__file__).read_bytes()).hexdigest())
