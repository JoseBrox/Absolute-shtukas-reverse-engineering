"""Exact arithmetic controls for the ordinary-mesh depth-profile proposal."""
from fractions import Fraction as Q
from itertools import product

def delta_profile(exponents, denom):
    return [Q(sum(e >= k for e in exponents), denom)
            for k in range(1, max(exponents, default=0)+1)]

def tail(u,k):
    return sum(u[k:], Q(0))

def triangle(d,a,h,tau):
    return max(d-a*tau,Q(0))**2/(2*a*h)

def integrated_steps(u,n,tau):
    result=Q(0)
    for k,v in enumerate(u,1):
        width=max(Q(0),Q(k,n)-max(tau,Q(k-1,n)))
        result += n*v*width
    return result

def smallest_even_h(n,t,h):
    x=max(Q(2*h),n*t+h)
    return 2*((x.numerator+2*x.denominator-1)//(2*x.denominator))

profiles=windows=tail_tests=round_tests=0
for exps in product(range(5), repeat=4):
    u=delta_profile(exps,7)
    assert sum(u,Q(0))==Q(sum(exps),7)
    assert all(x>=y>=0 for x,y in zip(u,u[1:]))
    profiles+=1
    for H in range(1,9):
        for h in range(1,H+1):
            f=lambda k:sum((min(e,k) for e in exps),0)*Q(1,7)
            w=sum(u[H-h:H],Q(0))
            assert f(H)-f(H-h)==w
            v=u[H-h] if H-h<len(u) else Q(0)
            assert w<=h*v
            windows+=1
    for n,t in product((9,27,81),(Q(0),Q(1,27),Q(1,9),Q(3,8),Q(1))):
        assert integrated_steps(u,n,t)<=tail(u,(n*t).__floor__())
        assert integrated_steps(u,n,Q(0))==sum(u,Q(0))
        tail_tests+=1
for n,h,t in product((9,27,81,243),range(1,9),(Q(1,100),Q(1,6),Q(3,7),Q(5,2))):
    H=smallest_even_h(n,t,h)
    assert H%2==0 and H>=2*h and H>=n*t+h
    assert H-h+1>=(n*t).__ceil__()
    assert H<max(2*h,n*t+h)+2
    round_tests+=1

sharp_cases=sharp_windows=0
for d,a,n in product((Q(1,2),Q(1),Q(7,3)),(Q(1,3),Q(1),Q(2)),(9,27,81,243)):
    K=(n*d/a).__ceil__()
    u=[max(d-a*Q(k,n),Q(0))/n for k in range(1,K+1)]
    for H in range(1,K+3):
        v=u[H-1] if H<=len(u) else Q(0)
        assert d<=a*Q(H,n)+(n+1)*v
        sharp_windows+=1
    for tau in (Q(0),d/(3*a),d/a,2*d/a):
        val=integrated_steps(u,n,tau)
        target=triangle(d,a,1,tau)
        # Right-endpoint step function under the decreasing triangle.
        # Pointwise error is <=a/n on [0,d/a] and zero beyond it.
        assert 0<=target-val<=d/n
        assert val<=tail(u,(n*tau).__floor__())
        sharp_cases+=1
    # Rational multiplicity realization: increments are divisor tails.
    multiplicities=[v-(u[k+1] if k+1<len(u) else Q(0)) for k,v in enumerate(u)]
    assert all(v>=0 for v in multiplicities)
    assert sum((k*v for k,v in enumerate(multiplicities,1)),Q(0))==sum(u,Q(0))
print(f"profiles={profiles} windows={windows} tails={tail_tests} rounding={round_tests}")
print(f"sharp_tail_cases={sharp_cases} sharp_transfer_windows={sharp_windows}")
print("PASS: exact abstract controls; no native valuation or Lean computation")

