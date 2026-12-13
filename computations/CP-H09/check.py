#!/usr/bin/env python3
"""CP-H09: native Hodge tensors, selected flags, and a certified deficient curve.
SymPy integer/rational algebra; pinned CP-H04 outward interval AGM.
"""
from fractions import Fraction as F
from math import gcd, comb, prod
from itertools import combinations, permutations
from pathlib import Path
import sys
import sympy as sp
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'CP-H04'))
from cert_scan import I, PI, S, intervals, eff


def check_local():
    n=0
    for p in (2,3,5,7,11):
        for bad in (False,True):
            g=[p**((i+1)//2) if bad else 1 for i in range(5)]
            for depth in range(int(bad),5):
                t=13*p**depth
                a=[g[i]*t**(4-i)//g[4] for i in range(5)]
                assert all(a[i]*g[4]==g[i]*t**(4-i) for i in range(5))
                assert a[-1]==1 and a[-2]==t
                rows=sp.Matrix([[(-1)**i*a[i] for i in range(5)],a])
                assert gcd(*(abs(int(rows[:,[i,j]].det())) for i,j in combinations(range(5),2)))==2*t
                for q in (1,2):
                    for i in range(5-q):
                        assert a[i]%a[i+q]==0
                    for i in range(5):
                        for j in range(i,5):
                            # Consecutive length q+1 syzygies, leading minor 1.
                            syz=[]
                            for k in range(i,j-q+1):
                                v=[0]*(j-i+1);v[k-i]=1
                                v[k-i+q]=(1 if q==1 else -1)*a[k]//a[k+q]
                                syz.append(v)
                            A=rows[:q,i:j+1]
                            assert A.rank()==min(q,j-i+1)
                            assert len(syz)==j-i+1-A.rank()
                            if syz:
                                C=sp.Matrix(syz).T
                                assert A*C==sp.zeros(q,len(syz))
                                assert C[:len(syz),:].det()==1
                n+=1
    print('local selected-row/kernel/saturation cases',n)
    for k in range(1,17):
        exps=[(i+1)//2 for i in range(k+1)]
        age=F(sum(i%2 for i in range(k+1)),2)
        assert sum(exps)-age==F(k*(k+1),4)
        for i in range(k+1):
            assert exps[i]+exps[k-i]-exps[k] in (0,1)
    print('native determinant carry tests weights 1..16; weight-four coarse exponents', [0,1,1,2,2])
    c=[12//comb(4,i) for i in range(5)]
    assert c==[12,3,2,3,12] and prod(c)==2592
    print('weight-four integral cup scalars',c,'determinant factor',prod(c))


def power(x,k):
    r=I(1)
    for _ in range(k):r=r*x
    return r

def mul(A,B):
    C=[I(0) for _ in range(len(A)+len(B)-1)]
    for i,a in enumerate(A):
        for j,b in enumerate(B):C[i+j]=C[i+j]+a*b
    return C

def angle_ratio(x,y,signs):
    # W^i(V+yW)^(4-q-i) prod(V+(y+sign*x)W); orthogonal monomial squared norms 1/binomial.
    q=len(signs);P=[]
    for i in range(5-q):
        a=[I(1)]
        for z in [y]*(4-q-i)+[y+sign*x for sign in signs]:a=mul(a,[I(1),z])
        P.append([I(0)]*i+a)
    G=[[sum((a[i]*b[i]/comb(4,i) for i in range(5)),I(0)) for b in P] for a in P]
    r=len(P);det=I(0)
    for p in permutations(range(r)):
        sign=(-1)**sum(p[i]>p[j] for i in range(r) for j in range(i+1,r))
        term=I(sign)
        for i in range(r):term=term*G[i][p[i]]
        det=det+term
    num=I(1)
    for i in range(r):num=num*G[i][i]
    assert det.lo>0
    return num/det


def actual_deficit():
    L=11**2;R=3**2*5**6*7**3;H=2**21*23
    assert L+R==H and gcd(L,R)==1
    dl,dr,dh=map(eff,(L,R,H));M=dl*dr*dh;N=M//4
    assert N==2*3*5*7*11*23
    D=H//dh;j0=dl*((D*pow(dl,-1,dr))%dr)
    f,scale=intervals(L,R)
    mid=F(f.lo+f.hi,2*S)
    j=j0+dl*dr*round((D*mid-j0)/(dl*dr));u=dh*j
    assert 0<u<H and u%(dl*dh)==0 and (H-u)%(dr*dh)==0
    y=scale*(F(u,H)-f);x=scale*F(M,H)
    assert 2*y.abs().hi<x.lo and (x*PI).hi<S
    # Signed curve a=-L,b=H; reflected shape R/H gives m_raw=u, m_min=u/4.
    a,b=-L,H;c=a+b;a2=(b-a-1)//4;a4=-a*b//16
    assert u%4==0 and 4*a2==b-a-1 and 16*a4==-a*b
    c4=(1+4*a2)**2-48*a4;Delta=(a*b*c)**2//256
    assert c4==a*a+a*b+b*b and gcd(c4,Delta)==1
    m=u//4
    for p in (2,3,5,7,11,23):
        X=0 if p==2 or a*b%p==0 else a*pow(4,-1,p)%p
        Y=0 if p==2 else -X*pow(2,-1,p)%p
        assert (Y*Y+X*Y-X**3-a2*X**2-a4*X)%p==0
        assert (Y-3*X**2-2*a2*X-a4)%p==0 and (2*Y+X)%p==0
        assert (m+X)%p==0
    print('deficit triple',L,R,H,'N',N,'minimal model',(1,a2,0,a4,0),'m_min',m,'shadow',F(u,H))
    print('x=N*A/pi',x.report(),'signed minimizing y',y.report(),'e^(2h)',(1/(x*PI/N)).report(6))
    a1=1+power(y+x,2);b1=1+power(y-x,2);c1=1+(y+x)*(y-x)
    R2=sum((power(a1*b1,3-i)*power(c1,2*i) for i in range(4)),I(0))
    det=4*x*x*R2
    A=power(a1,4);B=power(b1,4);C=power(c1,4)
    # Both eigenvalues positive; use det/max for smallest eigenvalue.
    maxeig=(A+B+(power(A-B,2)+4*C*C).sqrt())/2
    inv=(maxeig/det).sqrt()
    print('joint row image index',2*N,'least real right-inverse norm',inv.report())
    print('finite-real local minimum multiplicative cost',(2*N*inv).report(6),'cost/e^(2h)',(2*PI*x*inv).report())
    for signs in [(1,),(-1,),(1,-1)]:
        ar=angle_ratio(x,y,signs)
        assert ar.lo>S
        print('adapted flag',signs,'exp(2*total angle charge)',ar.report())

if __name__=='__main__':
    check_local();actual_deficit()
