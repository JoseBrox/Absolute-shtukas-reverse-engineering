"""Exact rational interval certificate for the sharp dyadic two-packet envelope."""
from fractions import Fraction as F

def series(q):
    # log(q), 1 <= q <= 2, via 2 artanh((q-1)/(q+1)).
    x = (q-1)/(q+1)
    n = 16
    lo = 2*sum(x**(2*j+1)/(2*j+1) for j in range(n))
    return lo, lo + 2*x**(2*n+1)/((2*n+1)*(1-x*x))

L2, U2 = series(F(2))

def logI(q):
    assert q >= 1
    k = 0
    while q > 2:
        q /= 2
        k += 1
    l, u = series(q)
    return l+k*L2, u+k*U2

def ratio(n):
    s = F(6*n+16,27*2**n)
    ls,us = logI(1/s)
    lt,ut = logI(1/(1-s))
    Hlo,Hhi = s*ls+(1-s)*lt, s*us+(1-s)*ut
    a = s*(n+1+F(12,6*n+16))
    return a*L2/Hhi,a*U2/Hlo

sep = F(561,500)
for n in range(1,12):
    l,u=ratio(n)
    if n==9:
        assert sep < l <= u < F(11221,10000)
    else:
        assert u < sep

n,c = 12,F(28,25)
s=F(6*n+16,27*2**n)
# With H(s)/s >= n log 2 - log((6n+16)/27) + 1 - s:
assert (c-1)*n*L2 - c*logI(F(6*n+16,27))[1] + c*(1-s) - U2*(1+F(12,6*n+16)) > 0
# Lower bound for derivative of the same margin at all x >= 12.
assert (c-1)*L2 - c*F(6,6*n+16)>0
assert c < sep
print("Unique maximum on positive tail vertices at n=9; 1.122 < dilation < 1.1221.")
