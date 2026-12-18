"""Exact scalar constants for the strengthened native one-edge obstruction."""
from fractions import Fraction as F

def log_integer(n, terms=32):
    x=F(n-1,n+1)
    s=2*sum((x**(2*k+1)/(2*k+1) for k in range(terms)), F(0))
    return s,s+2*x**(2*terms+1)/((2*terms+1)*(1-x*x))

a,b=log_integer(2)
c,d=log_integer(3)
p0,p1=1-F(3,8)*d/a,1-F(3,8)*c/b
R0,R1=p0/(2*(1-p0)),p1/(2*(1-p1))
assert F(1,3)<R0<R1<F(5,14)
def bound(r):
    return (3*r-1)/4
# The angular threshold (3r-1)/4 is increasing.
assert F(592975357145,10**14)<bound(R0)<bound(R1)<F(592975357146,10**14)
assert 3**5<2**8 and 3**9>2**14
print("rho^2:", float(R0), float(R1))
print("Necessary carried-bit loss:",float(bound(R0)),float(bound(R1)))
