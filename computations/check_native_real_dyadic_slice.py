"""Exact controls for selected logarithmic levels and nonzero test witnesses."""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
from runpy import run_path
import sympy as sp

def G(w, r=2):
    return 1 + ((w - 1) / (w + 1))**r / 2

def log_box(q, n=8):
    z = (q - 1) / (q + 1)
    assert 0 < z < 1
    lo = 2 * sum(z**(2*i+1) / (2*i+1) for i in range(n))
    return lo, lo + 2*z**(2*n+1) / ((2*n+1)*(1-z*z))

def first(A, B):
    for j in range(10):
        for k in range(1, 2**j):
            q = Q(k, 2**j)
            if A[1] < q < B[0]:
                return j, q
            assert q <= A[0] or q >= B[1]
    raise AssertionError("no certified slice")

def exp_box(x, n):
    z = sum(x**j / factorial(j) for j in range(n+1))
    a = x**(n+1) / factorial(n+1)
    return z, z + a / (1-x/(n+2))

def root_box(x, r, k):
    a, b = Q(0), Q(1,2)
    for _ in range(k):
        c = (a+b)/2
        if c**r <= x:
            a = c
        else:
            b = c
    return a, b

def w_of(q):
    return (1+q)/(1-q)

def check():
    prior = run_path(str(Path(__file__).with_name("check_common_active_filtered_comparison.py")))
    j = (0,1,2,3)
    assert [prior["src168"](j)[0], prior["targ168"](j,1,1)[0]] == [(1,-1,-1,-1),(1,1,-1,-1)]
    ws = Q(4,3), Q(3,2), Q(2)
    gs = [G(w) for w in ws]
    assert gs == [Q(99,98), Q(51,50), Q(19,18)]
    t0,t1,t2 = map(log_box, gs)
    assert first(t0,t1) == (6,Q(1,64)) and first(t1,t2) == (5,Q(1,32))
    h0,h1,h2 = map(log_box, ws)
    assert first(h0,h1) == (3,Q(3,8)) and first(h1,h2) == (1,Q(1,2))
    test = lambda w: (5*w-7)*(20*w-29)
    a,b,c,d = Q(71,50),Q(36,25),Q(5,3),Q(7,4)
    for l,h,t in [(a,b,Q(1,64)),(c,d,Q(1,32))]:
        assert G(l)-1 <= t < (G(h)-1)/G(h)
    assert all(test(w)>0 for w in ws)
    assert a>Q(7,5) and b<Q(29,20) and (5*a-7)*(29-20*b)==Q(1,50)
    assert test(c)==Q(52,9) and all(w-1>0>1/w-1 for w in ws)
    for r in range(2,16):
        for m in ((2*r-1).bit_length(), (2*r-1).bit_length()+2):
            h = Q(1,2**m)
            p = r*(m+1)+1
            L = Q(1,2**(p+1))
            delta = (h/(2+h))**r/2
            assert r*h <= Q(1,2)
            assert Q(1,2**(m+1)) < h/(1+h) < h
            assert L < delta/(1+delta) < delta < 2*L
            assert L < delta < delta/(1-delta) < 2*L
            wm,wp = 1/(1+h),1+h
            P = lambda x,sgn: 2**p*(x-1)**r-sgn*(x+1)**r
            assert P(1,1)<0<P(wp,1)
            if r%2:
                assert P(wm,-1)<0<P(1,-1)
            else:
                assert P(wm,1)>0 and G(wm,r)==G(wp,r)
            A,B = exp_box(L,max(p+4,18+(r-1)*(m+1)+10))
            for side in (-1,1):
                bounds = (2*(1-1/A),2*(1-1/B)) if (side<0 and r%2) else (2*(A-1),2*(B-1))
                assert L<=bounds[0]<=bounds[1]<=2*delta
                lo = root_box(bounds[0],r,26)[0]
                hi = root_box(bounds[1],r,26)[1]
                l,u = (w_of(-hi),w_of(-lo)) if side<0 else (w_of(lo),w_of(hi))
                assert u-l<Q(1,2**18) and l>Q(1,2)
                if side<0:
                    assert wm<l<=u<1
                else:
                    assert 1<l<=u<wp
    x,y = sp.symbols("x y")
    for r in range(1,4):
        den = 2*(x+1)**r
        pol = den+(x-1)**r-y*den
        for f in (x+1, 2*x-3, x*x-2, (5*x-7)*(20*x-29)):
            d = sp.degree(f,x)
            m = d+r
            columns = [f*x**i for i in range(r)] + [pol*x**i for i in range(d)]
            M = sp.Matrix(m,m,lambda j,k:sp.expand(columns[k]).coeff(x,j))
            R = sp.expand(M.det())
            assert R != 0 and sp.degree(R,y)<=d
            C = M.adjugate()[:,0]
            assert sp.expand(sum(columns[j]*C[j] for j in range(m))-R)==0
    print("actual source and arm; 56 reciprocal logarithmic brackets; 12 Sylvester identities: OK")

if __name__ == "__main__":
    check()
