#!/usr/bin/env python3
"""Exact controls for the actual shared full B_R signed compiler.
Only physical endpoint orders and scalar signed coefficient costs are computed.
"""
from fractions import Fraction as F
from itertools import product

def det(M):
    A=[list(r) for r in M]; n=len(A); s=1; last=1
    for i in range(n-1):
        if not A[i][i]:
            k=next((k for k in range(i+1,n) if A[k][i]), None)
            if k is None: return 0
            A[k],A[i]=A[i],A[k]; s=-s
        x=A[i][i]
        for j in range(i+1,n):
            for k in range(i+1,n):
                z=A[j][k]*x-A[j][i]*A[i][k]
                assert z%last==0
                A[j][k]=z//last
            A[j][i]=0
        last=x
    return s*A[-1][-1]

def compiler(m,g):
    cols=4*m+g+2
    b,bbar=0,1
    def row(terms):
        r=[0]*cols
        for i,k in terms: r[i]=k
        return r
    M=[]
    for i in range(m):
        z,zb,l,r=range(2+4*i,6+4*i)
        M += [row(((z,1),(zb,-1))),
              row(((b,1),(z,-1),(l,-1),(r,-1)))]
    M += [row(((b,1),(bbar,-1)))]
    for i in range(g):
        M += [row(((b,1),(2+4*m+i,-1)))]
    M += [row(((b,1),))]
    assert len(M)==2*m+g+2 and len(M[0])+len(M)==6*m+4+2*g
    return [[int(i==j)+sum(x*y for x,y in zip(r,s))
             for j,s in enumerate(M)] for i,r in enumerate(M)]

def coefficients():
    checks=0
    for m,g in product(range(1,9),range(11)):
        assert det(compiler(m,g))==2**g*11**(m-1)*(11*(g+5)+6*m)
        checks+=1
    # Positivity of every coefficient of 4(11g+61)^3−11^3(11g+79).
    p=(4*61**3-11**3*79,12*61**2*11-11**4,12*61*11**2,4*11**3)
    assert min(p)>0
    # Two separately charged diagonal certificates versus one two-head read.
    p2=(16*61**2-11*67,32*61*11-11**2,16*11**2)
    assert min(p2)>0
    for g in range(129):
        assert 2**(2+6*g)*(11*g+61)**3>11**3*(11*g+79)
        assert 2**(4+3*g)*(11*g+61)**2>11*(11*g+67)
    return checks,len(p)+len(p2)

def geometry():
    checks=0
    for n,omega,eta in product((11,13,17,25),(F(1,37),F(1,9)),(F(1,20000),F(1,3000))):
        for t in range(5,(n+1)//2):
            k=n-t+1
            for i in range(k+1,n-2):
                for theta in (-eta/8,F(0),eta/8):
                    s=[omega*j/n for j in range(n+1)]
                    a=[-F(3,2)+z-theta for z in s]
                    b=[ F(3,2)+z+theta for z in s]
                    f=[-1+theta+z/16 for z in s]
                    e=[ 1-theta-z/16 for z in s]
                    assert k<i<i+1<i+2<n and i+3<=n
                    assert a[i]<a[i+1]<a[i+2]<a[i+3]<b[n-t]<b[i]<b[n]
                    assert b[i]<b[i+1]<b[i+2]<b[i+3]
                    assert f[i]<f[i+1]<f[i+2]<f[n]<e[n]<e[i+2]<e[i+1]<e[i]
                    for h in (i,i+1,i+2,n):
                        assert a[h]<b[n-t]<b[h]<=b[n]
                        assert b[h]-b[n-t]>0
                        checks+=1
    return checks

if __name__=="__main__":
    print("Original right-head, nested terminal and full B_R controls:",geometry())
    print("Exact shared-head Gram determinants and strict polynomial coefficients:",*coefficients())
    print("The replay computes actual signed certificate costs, not native rank or positivity.")
