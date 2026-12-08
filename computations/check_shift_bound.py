"""Exact short-window shift/Gamma lower certificate for the odd character mod 43."""
from fractions import Fraction as F
from math import factorial


def log_unit(x,n=20):
    z=(x-1)/(x+1)
    s=2*sum(z**(2*k+1)/(2*k+1) for k in range(n))
    return s,s+2*z**(2*n+1)/((2*n+1)*(1-z*z))


def log_bounds(x):
    x=F(x); k=0
    while x>2: x/=2; k+=1
    assert x>=1
    a,b=log_unit(x); c,d=log_unit(F(2))
    return a+k*c,b+k*d


def exp_negative_lower(x,n=15):
    # Odd alternating partial sum for e^(-x/k), x/k<=1; raise to k.
    k=(x.numerator+x.denominator-1)//x.denominator
    assert n%2==1
    y=x/k
    z=sum((-y)**i/factorial(i) for i in range(n+1))
    assert z>0
    return z**k


def main():
    assert F(1,2)<log_bounds(2)[0] and log_bounds(2)[1]<F(3,4)
    assert F(3,4)<log_bounds(3)[0] and log_bounds(3)[1]<F(3,2)
    assert log_bounds(5)[0]>F(3,2)
    assert log_bounds(43)[0]>F(94,25)
    assert log_bounds(2)[1]<F(347,500)
    assert log_bounds(3)[1]<F(1099,1000)
    # Machin's formula and alternating arctan series.
    def atan_bounds(x):
        s=sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(10))
        return s,s+x**21/21
    a,b=atan_bounds(F(1,5)); c,d=atan_bounds(F(1,239))
    assert 16*a-4*d>F(157,50) and 16*b-4*c<F(22,7)
    assert log_bounds(F(22,7))[1]<F(573,500)
    H200=sum(F(1,k) for k in range(1,201))
    assert H200-log_bounds(200)[0]<F(29,50)
    assert F(433,250)**2<3
    assert exp_negative_lower(F(9,8))>F(81,250)
    assert exp_negative_lower(F(9,4))>F(21,200)
    baseline=F(94,25)-F(573,500)-F(29,50)+F(157,100)-3*F(347,500)
    prime_upper=F(3,2)*F(347,500)+F(1099,1000)/F(433,250)
    gamma_lower=F(2,3)*(F(81,250)+F(21,200))
    lower=baseline+gamma_lower-prime_upper
    assert lower>F(1,8)
    print('Exact lower bound:',lower,'> 1/8 for chi_43 at L=3/2.')


if __name__=='__main__': main()
