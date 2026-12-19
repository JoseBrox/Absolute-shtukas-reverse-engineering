"""Half-integer flag valuation, shear, and mirrored third-read controls."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod


def vp(x,p):
    if not x:
        return float('inf')
    a,b=F(x).as_integer_ratio()
    v=0
    while a%p==0:
        a//=p
        v+=1
    while b%p==0:
        b//=p
        v-=1
    return v


def local(p,m,x):
    c=F(m,2); r=abs(c-x); b=min(x/2,c-x/2)
    n=c if x<=c else -c; t=vp(n,p)
    v1=r+t-1
    v2=r+vp(n*(n-1)/2+n*t,p)-2
    gate=min(0,2*v1,v2)
    expect=((min(0,2*r-2) if (n-1).numerator%p==0 else min(0,r-2))
            if t==0 else min(0,r-1) if t==1 else 0)
    assert gate==expect
    assert min(0,v1)+(min(0,v2) if v1>=0 else min(v1,v2-v1))==gate
    if m==3:
        assert gate<r-F(1,2)
    return b,2*b+min(0,v1),3*b+gate


if __name__=="__main__":
    count=0
    for p,m in product((5,7,11,13,17,19,23,29,31),(3,*range(4,151))):
        c=F(m,2)
        for r in [F(j,8) for j in range(min(8*c,32).__floor__()+1)]+[c]:
            L,R=local(p,m,c-r),local(p,m,c+r)
            assert L[:2]==R[:2]
            gap=max(0,min(r,2-r))
            assert L[2]-R[2]==(gap if m%p==2 else -gap if m%p==p-2 else 0)
            count+=2
    assert local(13,15,F(13,2))==(F(13,4),F(13,2),F(39,4))
    assert local(13,15,F(17,2))==(F(13,4),F(13,2),F(35,4))
    assert local(19,3,F(3,2))[2]==F(1,4)
    for p in (5,7,13,19,73):
        assert vp(F(3,8),p)==0
        assert {k for k in range(p) if vp(F(3,8)*(k+F(1,2)),p)>=1}=={(p-1)//2}
    for v in (F(0),F(1,8),F(-2,9),F(1,3)):
        U=(1+v)/(1-v); r=(U**3-1)/(U**3+1); E=v*v
        assert r==v*(3+E)/(1+3*E)
        assert E*(3+E)**2==r*r*(1+3*E)**2
        if r:
            assert -2*v/r==-2*(1+3*E)/(3+E)  # cancel common rho
    for p,wants in ((5,[0,0,1,1,2]),(73,[0,0,1,2,3])):
        assert [max(0,*(j-1-vp(comb(2*j,j),p) for j in range(N)))
                for N in range(1,6)]==wants
    A=[F(comb(2*j,j),4**j) for j in range(20)]
    assert all(sum(A[j]*A[n-j] for j in range(n+1))==1 for n in range(len(A)))
    N0=2**7*3**16*73**4*271**4*919**4
    rows=[(pow(7,-1,N0),N0),(13**4,13**5),(1,19)]
    M=prod(m for _,m in rows)
    k=sum(x*(M//m)*pow(M//m,-1,m) for x,m in rows)%M
    assert (7*k-1)%N0==0 and vp(k,13)==4 and vp(k,19)==0
    print(count,"exact mirrored weight tests, named controls and even-unit/shear identities passed")
