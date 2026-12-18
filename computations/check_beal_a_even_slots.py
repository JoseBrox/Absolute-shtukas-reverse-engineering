"""Exact fraction check of pivot-order and integration identities (not an Ainf simulation)."""
from fractions import Fraction as F

def pivot_orders(m,t,third_unit_gap=None):
    b0=-t;b1=-2*t;b2=-4*t
    d=F(-2,3)+2*t if m==3 else 2*t
    vX1=4*t
    gap=F(1,3) if m==3 else (F(2,3) if m==4 else (third_unit_gap or F(1)))
    vX2=8*t+gap
    if d<0:
        lower=2*b0+d
        assert 1<vX1-2*d and 1<vX2-4*d
        M1,M2=F(1),F(1)
        N1,N2=1+vX1,1+vX2
    else:
        lower=2*b0
        N1=N2=F(2)
        if m==3:
            assert 1+2*d<vX1 and 1+4*d<vX2
            M1=1+2*d; M2=1+4*d
        else:
            assert 1+2*d>vX1
            M1=vX1
            # For m>=5 this is an effective order; only the lower bound is used.
            M2=vX2
    P=lower+(b1+min(M1,N1))/2
    if M1<=N1:
        other=M2+2*(N1-M1)
        assert other!=N2
        third=b2+min(1+M2,other,N2)
    else:
        other=N2+2*(M1-N1)
        assert other!=M2
        third=b2+min(1+N2,other,M2)
    return P,P+third/4

def closed(m,t):
    if m==3:
        if t<F(1,3):return -F(1,6)-t,-F(1,6)-2*t+F(1,4)*min(2,1+8*t)
        if t<=F(7,12):return -F(1,6)-t,F(1,3)-2*t
        return 1-3*t,1-4*t+F(1,4)*min(3,8*t-F(8,3))
    if t<=F(1,2):
        cap=min(2,1+F(2,3)+8*t) if m==4 else F(2)
        return -3*t+min(2*t,1),-2*t+F(1,4)*cap
    return 1-3*t,1-4*t+F(1,4)*min(3,8*t-2)

if __name__=='__main__':
    n=0
    for m in (3,4,5):
        P0,T0=closed(m,F(0))
        for t in {F(j,120) for j in range(481)}|{F(17,24),F(7,12),F(5,8),F(1,24),F(1,8),F(1,2),F(1,3)}:
            P,T=closed(m,t)
            assert P<=P0 and T<=T0 and (not t or P<P0)
            for k in ([None] if m<5 else [F(1),F(4,3),F(2),F(17,3)]):
                assert (P,T)==pivot_orders(m,t,k),(m,t,k,(P,T),pivot_orders(m,t,k))
                n+=1
        gain=F(10,13)*(F(3,10)*P0+F(1,5)*T0)
        assert gain=={3:-F(1,39),4:F(5,78),5:F(1,13)}[m]
        print(m, P0,T0,gain,gain+F(1,3))
    print(n,'exact zero/positive-weight pivot and branch controls.')
