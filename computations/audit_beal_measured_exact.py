"""Exact rational pivot controls and Gaussian-integer phase tests for measured D."""
from fractions import Fraction as F
from itertools import product

def triple_kernel(c,h,tau):
    delta=c-h
    if tau<=c/2:
        lower=min(2*tau,delta)
        b1=2*tau; b2=4*tau
        if 2*tau<=delta:
            M1,N1,M2,N2=c-4*tau,2,c-8*tau,2
        else:
            M1,N1,M2,N2=c-2*delta,1+c-4*tau,c-4*delta,1+c-8*tau
        if M1<=N1:
            T=N1-M1
            assert N2!=M2+2*T
            other=min(N2,M2+2*T); free=M2+1
        else:
            T=M1-N1
            assert M2!=N2+2*T
            other=min(M2,N2+2*T); free=N2+1
    else:
        t=tau-c/2; b1=-2*t; b2=-c-4*t
        if 2*t<h:
            lower=delta
            M1=F(3,2) if h==F(1,2) else 1
            M2=1; N1=1+4*t; N2=1+8*t
            if h>=1:
                assert M1<=N1
                other=8*t+2;free=M2+1
            elif M1<=N1:
                assert N2!=M2+2*(N1-M1)
                other=min(N2,M2+2*(N1-M1));free=M2+1
            else:
                assert M2!=N2+2*(M1-N1)
                other=min(M2,N2+2*(M1-N1));free=N2+1
        else:
            lower=2*c-2*tau
            elif_half=h==F(1,2)
            M1=(4*t+1-2*h if h>=1 else 4*t+F(1,2) if elif_half else 4*t)
            M2=(8*t+1-4*h if h>0 else 8*t)
            N1=N2=2
            if M1<=N1:
                if elif_half:other=F(5,2)
                else:
                    assert N2!=M2+2*(N1-M1)
                    other=min(N2,M2+2*(N1-M1))
                free=M2+1
            else:
                if elif_half:other=8*t-F(1,2)
                else:
                    assert M2!=N2+2*(M1-N1)
                    other=min(M2,N2+2*(M1-N1))
                free=N2+1
    pair=lower+F(1,2)*(b1+min(M1,N1))
    return pair,pair+F(1,4)*(b2+min(other,free))

def prediction(c,h,tau):
    d=c-h
    K=F(3,2)*c + (F(1,4) if h==F(1,2) else (F(1,2)-h if h>=1 else 0))
    e2=min(1+3*tau,c/2+tau,K-tau,(5*c+2)/2-3*tau)
    env=min(F(7,4)+4*tau,1+c/4+2*tau,(3*c+1)/4)
    if tau<=c/2:
        exact=min(env,d+(3*c+4)/4-2*tau) if h>0 else env
    else:
        t=tau-c/2
        if h>=1:g=2 if t<=h/2+F(1,4) else min(3,8*t-4*h)
        elif h<=0:g=min(2,8*t+1) if t<=F(1,2) else min(3,8*t-2)
        elif t<=F(1,8):g=1
        elif t<F(1,4):g=8*t
        elif t<=F(3,8):g=min(8*t,F(5,2))
        else:g=min(3,8*t-F(1,2))
        exact=e2+F(1,4)*(-c-4*t+g)
    assert exact<=env
    return e2,exact

def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[0],-a[1]
def sc(x,a):return x*a[0],x*a[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def v2(n):
    if n<1:n=-n
    return (n&-n).bit_length()-1
def val(a):
    norm=F(a[0])**2+F(a[1])**2
    return F(v2(norm.numerator)-v2(norm.denominator),2)

if __name__=='__main__':
    n=0
    for c,h in [(F(3),F(1)),(F(3),F(1,2)),(F(7,2),F(2)),(F(4),F(0)),(F(4),F(1)),(F(5),F(1,2)),(F(6),-F(1,3))]:
        times={F(j,96) for j in range(901)}|{c/2+t for t in [F(0),F(1,8),F(1,4),F(5,16),F(3,8),F(7,16),F(1,2),F(5,8),h/2,h/2+F(1,4),h/2+F(3,8)]}
        for t in times:
            assert prediction(c,h,t)==triple_kernel(c,h,t),(c,h,t,prediction(c,h,t),triple_kernel(c,h,t))
            n+=1
    phase=0
    for a,b,u,v in product(range(-2,3),repeat=4):
        K=(2*a,2*b-1);s=(8*u,8*v)
        D2=add(add(s,(-1,0)),K)
        D4=add(add(mul(mul(s,s),s),(-1,0)),sc(F(7,2),mul(K,K)))
        assert val(D2)==F(1,2) and val(D4)==-1
        assert val(add(D4,sc(-F(49,4),mul(D2,D2))))==-F(1,2)
        phase+=1
    wL=F(339804,10**6);wS=F(1471378,10**6);wR=F(1893774,10**6)
    assert wL**4<F(1,75) and wS**4<F(75,16) and wR**8<3*F(7605,1024)**2
    print(n,'exact Fraction branch cases including all transitions,',phase,'exact cyclotomic Gaussian-rational cancellation controls, and strict saving-root bounds.')
