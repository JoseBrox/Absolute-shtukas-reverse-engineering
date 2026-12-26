"""Exact arithmetic checks for the proposed all-depth ordinary recovery inequalities."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product

def envelope(b, a, t):
    return max([Q(0)]+[max(v-a*t,Q(0))/h for h,v in enumerate(b,1)])

def area(b,a):
    # Constant extension beyond the listed caps is dominated by the last listed cap.
    # Intersections with zero and between all lines partition the maximum exactly.
    lines=[(Q(0),Q(0))]+[(v/h,-a/h) for h,v in enumerate(b,1)]
    upper=max(b,default=Q(0))/a
    points={Q(0),upper}
    for (c,m),(d,n) in product(lines,repeat=2):
        if m!=n:
            t=(d-c)/(m-n)
            if 0<t<upper: points.add(t)
    xs=sorted(points)
    return sum(((y-x)*(envelope(b,a,x)+envelope(b,a,y))/2
                for x,y in zip(xs,xs[1:])),Q(0))

def dyadic_series(b):
    # Extend the last cap constantly. The final geometric tail is exact.
    N=len(b)
    assert N>0 and N&(N-1)==0
    return sum((b[h-1]**2/h for h in (2**j for j in range(N.bit_length()))),Q(0))+b[-1]**2/N

cases=0
for raw in combinations_with_replacement(range(5),8):
    b=[Q(i,3) for i in raw]
    for a,tau in product((Q(1,2),Q(3,2)),(Q(0),Q(1,5),Q(7,6))):
        shifted=[max(v-a*tau,Q(0)) for v in b]
        I=area(shifted,a)
        S=dyadic_series(shifted)
        assert S/(16*a)<=I<=S/a
        cases+=1

profile_checks=0
for raw in combinations_with_replacement(range(4),4):
    b=[Q(i,2) for i in raw]
    for a,n in product((Q(1,2),Q(2)),(9,27)):
        I=area(b,a)
        K=(n*b[-1]/a).__ceil__()
        v=[envelope(b,a,Q(k,n))/n for k in range(1,K+1)]
        assert all(x>=y>=0 for x,y in zip(v,v[1:]))
        assert sum(v,Q(0))<=I
        v += [Q(0)]*12
        for h in range(1,len(b)+1):
            for H in range(2*h,len(v)+1,2):
                assert b[h-1]<=a*Q(H,n)+(n+1)*sum(v[H-h:H],Q(0))
                profile_checks+=1

B=Q(0)
slopes=[]
prev=Q(0)
S=Q(0)
for j in range(201):
    B+=Q(2**(j//2),j+1)
    slopes.append((B-prev)/(1 if j==0 else 2**(j-1)))
    prev=B
    S+=B*B/2**j
    assert S<=32
    if j%2==0: assert B>=Q(2**(j//2),j+1)
assert all(a>=b>=0 for a,b in zip(slopes,slopes[1:]))
print(f"exact_envelope_checks={cases} profile_transfer_windows={profile_checks}")
print(f"rational_dyadic_slopes={len(slopes)}")
print("PASS: exact abstract controls; no native valuation or Lean computation")

