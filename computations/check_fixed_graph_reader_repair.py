#!/usr/bin/env python3
"""Exact interval checks for the legitimate independent-scalar graph readers."""
from fractions import Fraction as F
from check_earlier_private_star import I,root
def log_integer(a,n=30):
    x=F(a-1,a+1);s=2*sum((x**(2*k+1)/F(2*k+1) for k in range(n)), F(0))
    return I(s,s+2*x**(2*n+1)/((2*n+1)*(1-x*x)))
p=1-F(3,8)*log_integer(3)/log_integer(2)
R=p/(2*(1-p))
q=root(I(2))/(24+root(I(2)))
r0=(4*q-1)/3;ell=(1+r0)/2;eta=R+r0
d=F(1,3)
A2=d*d/(1-ell);N=1+d*d/(1-A2)
def areas(t):
    M=(1-t)*(1-q)/3;Q=(1-t)*q;D=M+t*(1-ell);M0=M+Q*D/(D+4*Q)
    x2=M*R/M0**2;z2=Q*D**2*R/((D+4*Q)**2*M0**2);y2=4*Q*z2*M/D**2;u2=1-R/M0
    De=(y2+u2)/2
    Ke=Q*De/(z2+De);Ko=M*De/(x2+De)
    le2=Q*z2/(4*(z2+De)**2);lo2=M*x2/(4*(x2+De)**2)
    assert M0.l>R.u and le2.l>lo2.u>0
    G=t*ell/N;Gx=t*ell/N**2*(1-d*d*A2/(1-A2)**2)
    return G,Gx,M,M0,Ke,Ko
G,Gx,M,M0,Ke,Ko=areas(F(73,4000))
K=G+Ke+Ko;gamma=eta/K
S=gamma**2*K;j=gamma**2*(Gx+Ke-Ko)-eta;b=2*gamma**2*Ko;a0=ell-S-j;k=1-ell-b;sp=gamma**2*(Ke+Ko)
assert min(j.l,b.l,a0.l,k.l)>0
assert (R-(root(sp/5)+root((ell-sp)*F(4,5)))**2).l>F(16,1000)
assert (ell-b).l>0
assert (-root(R)+root(2-2*root(R/ell))).u<0
DG=Ke+8*Ke**2/M+gamma**2*Ke**2/j;k2=2*gamma**2*Ke**2/DG
cost10=R/k+(1+k2/a0)/10
ownborrow=F(1,10)*(Ke+8*Ke**2/M)/DG
cost7=F(49,36)*R/k+R/(36*(k2+a0))
assert cost10.u<F(862535,10**6)
assert ownborrow.l>F(2935,10**5)
assert cost7.u<F(996300,10**6)
print('3/4',cost10,ownborrow,'7copies',cost7)
print('mutual spend cap',cost10+F(1,10))
G,Gx,M,M0,Ke,Ko=areas(F(7,500))
assert (M0-R).l>F(16,10000)
beta=F(683,200);alpha=(eta-beta*Ko)/(G+Ke);J=alpha**2*(Gx+Ke)-beta**2*Ko-eta
assert J.l>0
# The reflected spare remains a positive multiple on the old integral grid.
t=F(7,500);Q=(1-t)*q;DD0=M+t*(1-ell)
x2=M*R/M0**2;z2=Q*DD0**2*R/((DD0+4*Q)**2*M0**2);y2=4*Q*z2*M/DD0**2;u2=1-R/M0
De=(y2+u2)/2
le=root(Q*z2/(4*(z2+De)**2));lo=root(M*x2/(4*(x2+De)**2))
assert (alpha*le-beta*lo).l>F(81,1000)
S=alpha**2*(G+Ke)+beta**2*Ko+J
b=2*beta**2*Ko;c=S-b;V=1-S;L=ell-S;T=r0-c
w=root(3*(V-L)/2);s=root(L/2);u1,u2,u3=w-s,2*s,-w-s
assert u1.l>u2.u and u2.l>u3.u
mu=2*L-V;nu=((u1**2+2*u2*u3)/3-3*V/2)/4
assert mu.u<T.l and T.u<nu.l
m=u3/root(I(2));gg=c+root(L)*m;z=S+m**2;DD=ell*z-gg**2
cost=R*(ell+z+2*gg)/DD
assert cost.u<F(998453,10**6)
reverse=root(R/ell)-root(1-(eta+b)**2/ell)
assert reverse.l>F(4641,10**5)
print('FULL t=0.014',Ke,Ko,J,mu,T,nu,cost,reverse)
