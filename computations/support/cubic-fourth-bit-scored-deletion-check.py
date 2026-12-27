#!/usr/bin/env python3
"""Replay the literal mark and certify constants of the AP same-frame deletion gate."""
from fractions import Fraction as Q
from math import isqrt

def omega(n):
    return [tuple((i >> k)&1 for k in range(n)) for i in range(1<<n)]

def linear(f,g,a=1,b=1):
    return tuple(a*x+b*y for x,y in zip(f,g))

def add(*a):
    return tuple(sum(z) for z in zip(*a))

def rise(f,k):
    return tuple((w[k]*f[i^(1<<k)] for i,w in enumerate(omega(len(f).bit_length()-1))))

def fall(f,k):
    return tuple(((1-w[k])*f[i^(1<<k)] for i,w in enumerate(omega(len(f).bit_length()-1))))

def pair_L(f):
    return add(rise(f,0),fall(rise(f,1),0))

def pair_U(f):
    return add(rise(f,0),rise(f,1),rise(rise(f,0),1))

def half(f):
    return tuple((Q(x+y,2) for x,y in zip(f[:8],f[8:])))

def S(f):
    l=pair_L(f[:8])
    return l+linear(add(pair_U(f[:8]),pair_U(f[8:])),l,1,-1)

def power(f,A,n):
    for _ in range(n): f=A(f)
    return f

def Moebius(f):
    return tuple(sum((-1)**((i^j).bit_count())*f[j]
                 for j in range(8) if i&j==j) for i in range(8))

def read_ell(f):
    c=Moebius(f)
    return c[2]-c[3]-c[6]+Q(c[5]+c[7],2)

unit=(1,)*16
F=lambda v:add(S(v),rise(v,2),S(rise(v,2)))
a3=power(unit,S,3)
a3b=rise(a3,2)
w3=power(unit,F,3)
w4=power(unit,F,4)
A=tuple((x*y*(1-2*r) for x,y,z,r in omega(4)))
B=tuple((z*v for (x,y,z,r),v in zip(omega(4),A)))
U=tuple(x*y*z for x,y,z in omega(3))
assert (a3,a3b)==(A,B) and (half(a3),half(a3b))==((0,)*8,(0,)*8)
assert w4==tuple(4*x for x in B)
assert half(w3)==tuple(6*x for x in U)
odd=linear(w3,half(w3)*2,1,-1)
assert odd==tuple((1-2*r)*(x*y+3*(1-x)*y*z) for x,y,z,r in omega(4))
assert Q(sum(x*x for x in w3),16)==Q(47,8)
assert Q(sum(x*x for x in odd),16)==Q(11,8)
assert Q(sum(x*x for x in half(w3)),8)==Q(9,2)
for h in range(1,19):
    q,p=3**h,3**(h-1)
    f=tuple(p*v%q for v in w3)
    assert f==tuple(p*x%q for x in A) and any(f)
    assert all(3**h*v%q==0 for v in w3)
    assert read_ell(tuple(p*x/q for x in half(w3)))==1
print("same sixteen-letter middle: true fresh and ordinary signals; divided terminal read = 1 at depths 1..18")
print("same uniform word count: retained squared norm 9/2, odd squared norm 11/8")

def atan_bounds(x,n):
    assert 0<x<1 and n%2==0
    partial=sum(((-1)**k*x**(2*k+1)/Q(2*k+1) for k in range(n)),Q(0))
    return partial,partial+x**(2*n+1)/Q(2*n+1)

def sqrt_bounds(x,n=42):
    den=10**n
    lo=isqrt((x.numerator*den*den)//x.denominator)
    assert Q(lo,den)**2<=x<Q(lo+1,den)**2
    return Q(lo,den),Q(lo+1,den)

def combine(x,y,a,b):
    return (a*x[int(a<0)]+b*y[int(b<0)],a*x[int(a>=0)]+b*y[int(b>=0)])

def show_bounds(label,bounds,places=12):
    lo,hi=bounds
    den=10**places
    low=lo.numerator*den//lo.denominator
    high=(hi.numerator*den+hi.denominator-1)//hi.denominator
    assert high-low<=2
    def render(n):
        return f"{n//den}.{n%den:0{places}d}"
    print(f"{label}: ({render(low)}, {render(high)})")
    
slo,shi=sqrt_bounds(Q(1,12))
theta=atan_bounds(slo,48)[0],atan_bounds(shi,48)[1]
P=combine(atan_bounds(Q(1,5),48),atan_bounds(Q(1,239),48),16,-4)
one=theta[0]/(2*P[1]),theta[1]/(2*P[0])
two=theta[0]/P[1],theta[1]/P[0]
n=48
loglo=sum((2*Q(1,3)**(2*k+1)/Q(2*k+1) for k in range(n)),Q(0))
loghi=loglo+2*Q(1,3)**(2*n+1)/(Q(2*n+1)*(1-Q(1,9)))
gauslo=sqrt_bounds(loglo/(2*P[1]))[0]
gaushi=sqrt_bounds(loghi/(2*P[0]))[1]
show_bounds("one-sided rank discrepancy",one)
show_bounds("minimum full retained-score event disagreement",two)
show_bounds("actual switch excess at the equal shift",(gauslo,gaushi))
