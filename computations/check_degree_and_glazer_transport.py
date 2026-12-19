#!/usr/bin/env python3
"""Independent exact controls for CP363 degree placement and CP361 frame images."""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, gcd

def jet(nodes,ms):
    return [[0 if n<j else factorial(j)*comb(n,j)*a**(n-j)
             for a,m in zip(nodes,ms) for j in range(m)] for n in range(sum(ms))]

def gamma(v,m):
    return [comb(n,m)*v[n-m] if n>=m else 0 for n in range(len(v))]

def mv(A,v):
    return [sum(x*y for x,y in zip(row,v)) for row in A]

def solve(A,y):
    B=[list(map(Q,row))+[Q(v)] for row,v in zip(A,y)]
    det=Q(1)
    for j in range(len(B)):
        k=next(k for k in range(j,len(B)) if B[k][j])
        if j!=k: B[j],B[k]=B[k],B[j];det=-det
        p=B[j][j];det*=p
        B[j]=[x/p for x in B[j]]
        for k,r in enumerate(B):
            if k!=j:
                t=r[j];B[k]=[x-t*z for x,z in zip(r,B[j])]
    x=[r[-1] for r in B]
    assert mv(A,x)==list(y)
    return x,det

def modq(x,m):
    x=Q(x)
    return x.numerator*pow(x.denominator,-1,m)%m

# Canonical homogeneous generators of the divided degree algebra over Z[1/5].
def loc(g):
    if not g:return 0
    while g%5==0:g//=5
    return g
def degree_ideals(S):
    I=[1]+[0]*6
    for n in range(1,7):
        for m in S:
            if m<=n:I[n]=gcd(I[n],comb(n,m)*I[n-m])
    return I
full=[]
for state in product((False,True),repeat=6):
    S={m for m,on in enumerate(state,1) if on}
    if all(loc(x)==1 for x in degree_ideals(S)):full.append(S)
assert len(full)==4 and all({1,2,3,4}<=S for S in full)
assert min(full,key=len)=={1,2,3,4}
# Explicit generation of gamma_5 and gamma_6 on every basis vector.
B=[[int(j==n) for n in range(7)] for j in range(7)]
for e in B:
    assert gamma(gamma(e,4),1)==[5*x for x in gamma(e,5)]
    assert [a-b for a,b in zip(gamma(gamma(e,3),3),gamma(gamma(e,4),2))]==[5*x for x in gamma(e,6)]

# Actual CP363 divided and ordinary readings, under the same signed w placement.
d=[Q(0),Q(0),-Q(4,5),Q(0),-Q(48,125),Q(0),-Q(2496,625)]
v=gamma(d,1)
assert (v[3],v[5])==(-Q(12,5),-Q(48,25)) and d[3]==d[5]==0
assert (modq(v[3],8),modq(v[3],9),modq(v[5],9))==(4,3,6)
assert (v[3]/factorial(3),v[5]/factorial(5))==(-Q(2,5),-Q(2,125))
assert modq(d[6],9)==6 and all(720*x%9==0 for x in range(9))

# Actual CP361 degree-five identity-jet frame from the nonlinear contact example.
E=jet((0,1,2),(1,3,1))
e0=B[0][:5];e1=B[1][:5];e2=B[2][:5]
col=list(zip(*E))
R=lambda a:(a[1]-a[3],a[2]-a[4])
assert all(all(x%2==0 for x in R(c)) for c in col)
x,D=solve(E,e0);assert x==e0 and D==4
bad,_=solve(E,gamma(e0,1))
assert bad==[-Q(7,2),Q(4),-Q(2),Q(1),-Q(1,2)]
assert gamma(e0,1)==e1 and gamma(e0,2)==e2
assert R(e1)[1]%2==0 and R(e1)[0]%2 and R(e2)[1]%2
# Exhaust possible mod-2 images and one-step hull in the marked coordinates.
mod2=lambda a:tuple(x%2 for x in a)
H0={mod2(mv(E,v)) for v in product((0,1),repeat=5)}
H1={mod2([x+y for x,y in zip(v,gamma(z,1))]) for v,z in product(H0,repeat=2)}
assert H0=={v for v in product((0,1),repeat=5) if all(x%2==0 for x in R(v))}
assert H1=={v for v in product((0,1),repeat=5) if not R(v)[1]%2}
assert all(mod2(gamma(v,1)) in H1 for v in H1)

# Two completely explicit 7-degree CP361-type comparisons on ordered columns.
# These are comparisons of divided amplitudes, not a reconstruction of ordinary w_6.
X1=jet((0,1,2),(1,5,1))
x1,det1=solve(X1,d)
assert det1==576 and (x1[4],x1[5])==(-Q(94,75),Q(863,1250))
X2=jet((0,1,2),(2,3,2))
x2,det2=solve(X2,d)
assert det2==32
assert all(loc(q.denominator)==1 for q in x2)
assert all((4*q).denominator==1 for e in B for q in solve(X2,e)[0])
for m in range(7):
    assert all(loc(q.denominator)==1 for q in solve(X2,gamma(d,m))[0])
print("PASS: 64 homogeneous generator subsets, fixed CP363 mod-8 / mod-9 degree readings, "
      "actual CP361 d=5 exact two-state dyadic hull, two seven-degree exact frame controls.")
