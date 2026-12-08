"""Exact rational certificate for the average over characters modulo 65537."""
from fractions import Fraction as Q
from math import isqrt

def log_unit(x,n=16):
    z=(x-1)/(x+1);s=2*sum(z**(2*k+1)/(2*k+1) for k in range(n))
    return s,s+2*z**(2*n+1)/((2*n+1)*(1-z*z))
def log_bounds(x):
    x=Q(x); k=0
    while x>2:x/=2;k+=1
    a,b=log_unit(x);c,d=log_unit(Q(2));return a+k*c,b+k*d

if __name__=='__main__':
    ell=65537;L=15
    assert all(ell%i for i in range(2,isqrt(ell)+1))
    lo2,hi2=log_bounds(2); assert lo2>Q(69,100) and hi2<Q(7,10)
    assert 11*lo2>Q(15,2)
    lo,hi=log_bounds(ell);assert lo>11 and hi<12 and hi<L<2*lo
    assert log_bounds(Q(22,7))[1]<Q(6,5)
    H200=sum(Q(1,j) for j in range(1,201));assert H200-log_bounds(200)[0]<Q(3,5)
    baseline=Q(ell-2,ell-1)*11-Q(39,10)
    prime=Q(4*L*2048,ell)+Q(24,(ell-1)*256)
    pole=Q(2048,ell-1)
    lower=baseline-prime-pole
    assert lower>5
    print('Exact averaged window lower bound > 5:',lower)
