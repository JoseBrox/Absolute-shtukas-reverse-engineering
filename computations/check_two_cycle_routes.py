#!/usr/bin/env python3
"""Independent stdlib tests for nine transported CP292 charts and a stale ray."""
from itertools import product
from math import gcd

def mm(A,B):
    return tuple(tuple(sum(a*b for a,b in zip(row,col)) for col in zip(*B)) for row in A)
def transpose(A):
    return tuple(zip(*A))
def kron(A,B):
    return tuple(tuple(a*b for a in row for b in s) for row in A for s in B)
def coeff(row,x):
    return sum(a*b for a,b in zip(row,x))
def mv(A,x,N):
    return tuple(coeff(row,x)%N for row in A)
def mp(A,j):
    z=tuple(tuple(int(i==k) for k in range(len(A))) for i in range(len(A)))
    for _ in range(j):
        z=mm(z,A)
    return z

C=((0,-1),(1,-1)); Ci=((-1,1),(-1,0)); I=mp(C,0)
assert mm(C,Ci)==I and mp(C,3)==I
powers=[mp(C,i)for i in range(3)]
ip=[mp(Ci,i)for i in range(3)]
qs=[tuple(coeff(row,(1,1)) for row in A) for A in powers]
assert qs==[(1,1),(-1,0),(0,-1)]
assert ip==[((1,0),(0,1)),((-1,1),(-1,0)),((0,-1),(1,-1))]
def normal(row):
    return tuple(a*next(x for x in row if x) for a in row)
hplanes=set()
for i,j in product(range(3),repeat=2):
    A=kron(powers[i],powers[j])
    AI=kron(ip[i],ip[j])
    assert mm(transpose(AI),((1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)))==transpose(AI)
    # Full evaluation pairing in the declared primal/reciprocal bases.
    assert mm(transpose(A),transpose(AI))==mp(A,0)
    # A and B step maps after the word gauges are removed on the actual middle.
    CA,CB=kron(C,I),kron(I,C)
    assert mm(CA,mm(CB,A))==mm(CB,mm(CA,A))==kron(powers[(i+1)%3],powers[(j+1)%3])
    for step in (CA,CB):
        assert mm(mp(step,3),A)==A
    hplanes.add(normal(mm(((1,-1,-1,1),),AI)[0]))
assert len(hplanes)==9
print('Nine exact ordered ray layouts, cocycle loops, reciprocal evaluations, and generic hyperplane labels verified.')

def expstep(a,k,N):
    # Coefficient in monomial slot k of U^a T is gcd(N,6^s).
    s,r=divmod(a,7)
    return gcd(N,6**(s+int(k<r)))
def pure_line(v,q,row,N):
    s=coeff(row,v)%N
    return s if tuple(s*a%N for a in q)==v else None
def read_a(row,x,N):
    return tuple(coeff(row,(x[i],x[i+2]))%N for i in range(2))
def read_b(row,x,N):
    return tuple(coeff(row,x[i:i+2])%N for i in (0,2))
def true_a(x,q,row,N):
    return all(pure_line((x[i],x[i+2]),q,row,N) is not None for i in range(2))
def true_b(x,q,row,N):
    return all(pure_line(x[i:i+2],q,row,N) is not None for i in (0,2))
def double_q(x,qa,qb,ra,rb,N):
    z=coeff(ra,read_b(rb,x,N))%N
    return z if tuple(z*a*b%N for a,b in product(qa,qb))==x else None
def ideal(a,k,N):
    return set(range(0,N,expstep(a,k,N)))
def through_b(data,q_a,ca,row_b,N):
    t0={coeff(ca,read_b(row_b,x,N))%N for x in data if true_a(x,q_a,ca,N)}
    t1={z for x in data if (z:=pure_line(read_b(row_b,x,N),q_a,ca,N)) is not None}
    return t0,t1
def through_a(data,q_b,cb,row_a,N):
    t0={coeff(cb,read_a(row_a,x,N))%N for x in data if true_b(x,q_b,cb,N)}
    t1={z for x in data if (z:=pure_line(read_a(row_a,x,N),q_b,cb,N)) is not None}
    return t0,t1

checked=0; mismatch=0
for p,n,k in product((2,3),(1,2),range(7)):
    N=p**n
    # In one monomial slot the three scaled CP292 generators are independent.
    data={(-z%N,x%N,(-x+y)%N,(y+z)%N)
          for x,y,z in product(ideal(4,k,N),ideal(7,k,N),ideal(5,k,N))}
    true_expected=set(range(0,N,gcd(expstep(7,k,N),3*expstep(5,k,N),N)))
    mixed_expected=ideal(5,k,N)
    for i,j in product(range(3),repeat=2):
        A=kron(powers[i],powers[j])
        X={mv(A,x,N)for x in data}
        qa,qb=qs[i],qs[j]
        ra0,ra1=ip[i]; rb0,rb1=ip[j]
        for rb in (rb0,rb1):
            t0,t1=through_b(X,qa,ra0,rb,N)
            assert t0==t1==mixed_expected
        for ra in (ra0,ra1):
            t0,t1=through_a(X,qb,rb0,ra,N)
            assert t0==t1==mixed_expected
        both={z for x in X if (z:=double_q(x,qa,qb,ra0,rb0,N)) is not None}
        assert both==true_expected
        for r,(ra,rb) in enumerate(product((ra0,ra1),(rb0,rb1))):
            a={coeff(ra,read_b(rb,x,N))%N for x in X}
            b={coeff(rb,read_a(ra,x,N))%N for x in X}
            assert a==b==ideal((5,4,4,5)[r],k,N)
        checked+=1
    # One genuine A-cycle with the old q_A line inadvertently retained.
    X={mv(kron(C,I),x,N)for x in data}
    small,big=through_b(X,(1,1),(1,0),(1,0),N)
    assert small==ideal(7,k,N) and big==ideal(4,k,N)
    mismatch+=small!=big
assert checked==252 and mismatch==12
print(checked,'finite monomial-slot/chart controls; old q_A after one A-cycle gives three mismatched slots at each bad prime/depth.')

# Formal fractional evaluations as monomial generators c U^j.
# Multiplication by U^3 clears every denominator below.
def fracmul(A,B):
    return tuple((a*b,i+j)for a,i in A for b,j in B)
def frac_sig(A,k,N):
    return gcd(N,*(a*expstep(j+3,k,N)for a,j in A))
D=[(1,7),(3,5)]; Ds=[(1,-5),(2,-7)]
U5=[(1,5)]; U5s=[(1,-5)]
U4=[(1,4)]; U4s=[(1,-4)]
U7=[(1,7)]; U7s=[(1,-7)]
tests=(
    (D,Ds,[(1,0)]),(U5,U5s,[(1,0)]),(U4,U4s,[(1,0)]),(U7,U7s,[(1,0)]),
    (U5,Ds,[(1,0),(2,-2)]),(U4,Ds,[(1,-1),(2,-3)]),
    (U4,U7s,[(1,-3)]))
for p,n,k in product((2,3,5,7),range(1,5),range(7)):
    for A,B,Ival in tests:
        assert frac_sig(fracmul(A,B),k,p**n)==frac_sig(Ival,k,p**n)
print('Exact normalized matched/cross-route evaluation ideals verified at 112 scalar positions.')
