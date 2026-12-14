#!/usr/bin/env python3
"""CP-H13 exact local, typed-output and global routing diagnostics.
No computation of stable Hodge minima or higher supported complexes.
"""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, gcd, prod
import sympy as sp


def val(n,p):
    n=abs(int(n)); assert n
    v=0
    while n%p==0:n//=p;v+=1
    return v


def ceil(q):return -((-q.numerator)//q.denominator)


def check_disk():
    X,C=sp.symbols('X C'); cases=means=constants=0
    maxima={1:F(7,2),2:F(21,4),3:F(13,2)}
    for k in (1,2,3):
        mod=8 if k<3 else 16; lam=F(k+2,3); M=2**ceil(4*lam)
        for a in range(3,mod,4):
            for b in range(1,mod):
                if val(b,2)!=k:continue
                P=3*X**4+4*(b-a)*X**3-6*a*b*X**2-a*a*b*b
                for mu in range(8):
                    # P has four conjugate roots over Q_2 (AHE49).
                    # Its leading coefficient 3 is a 2-adic unit.
                    d=F(val(sp.resultant(P,X+mu,X),2),4)
                    valid=all(val(comb(4,i),2)+i*d>=i*lam for i in (1,2,3))
                    assert valid==(mu%2**ceil(F(k,2))==0)
                    means+=1
                    if not valid:continue
                    G=sp.Poly(sp.resultant(P,(X+mu)**4+C,X),C)
                    mx=max(F(val(G.eval(c),2),4) for c in range(M))
                    assert mx==maxima[k] and mx<4*lam
                    constants+=M
                    H=sp.resultant(P,(X+mu+8)**4-(X+mu)**4,X)
                    assert F(val(H,2),4)>=4*lam
                cases+=1
    print('dyadic reference classes',cases,'integer mean tests',means,'rational constant residues',constants)
    print('maximal rational constant-cancellation depths',maxima)


def stirling(k):
    S=[[0]*(k+1) for _ in range(k+1)];S[0][0]=1
    for n in range(1,k+1):
        for j in range(1,n+1):S[n][j]=S[n-1][j-1]+j*S[n-1][j]
    return S


def check_outputs():
    count=0;ident=0
    for k in range(1,11):
        S=stirling(k)
        for l in range(k+1):
            for d in range(k+1):
                assert l**d==sum(comb(l,j)*factorial(j)*S[d][j] for j in range(min(l,d)+1))
                ident+=1
        for m in range(2,13):
            for j in range(1,m):
                theta=F(j,m); c=[ceil(i*theta) for i in range(k+1)]
                for p in (2,3,5,7):
                    for depth in (1,2):
                        t=p**depth
                        # Newton divided outputs in their actual coarse line frames.
                        M=[[S[d][l]*t**(d-l)*F(p)**(c[k-d]-c[k-l]) if d>=l else 0 for d in range(k+1)] for l in range(k+1)]
                        assert all(F(z).denominator==1 for row in M for z in row)
                        assert all(M[l][l]==1 for l in range(k+1))
                        diag=[factorial(l)*t**l*F(p)**(c[k-l]-c[k]) for l in range(k+1)]
                        assert all(F(z).denominator==1 for z in diag)
                        assert all(diag[l+1]%diag[l]==0 for l in range(k))
                        for l in range(k+1):
                            for d in range(k+1):
                                actual=l**d*t**d*F(p)**(c[k-d]-c[k])
                                assert actual==sum(comb(l,a)*diag[a]*M[a][d] for a in range(l+1))
                            assert val(diag[l],p)==val(factorial(l),p)+l*depth-c[k]+c[k-l]
                            native=F(val(factorial(l),p)+l*depth)-l*theta
                            assert ceil(native)==val(factorial(l),p)+l*depth-(l*j//m)
                        count+=1
    print('Stirling evaluation identities',ident,'actual divided-output matrix and profile cases',count)
    for k in range(2,21):
        S=stirling(k)
        for j in range(1,k):assert k*S[k-1][j]>0
    print('pure-power leading linear coefficients checked degrees 2..20')


def check_routes():
    ks=(1,4,6); ts=(F(2,3),F(3,4)); k=sum(ks); rows=[]
    for i in range(k+1):
        rr=[v for v in product(*(range(ka+1) for ka in ks)) if sum(v)==i]
        cc=[tuple(sum(ceil(a*t) for a in v)-ceil(i*t) for t in ts) for v in rr]
        assert tuple(min(c[j] for c in cc) for j in (0,1))==(0,0)
        good=[v for v,c in zip(rr,cc) if c==(0,0)]
        if i!=9:assert good
        else:
            assert not good
            assert [v for v,c in zip(rr,cc) if c[0]==0]==[(0,3,6)]
            assert [v for v,c in zip(rr,cc) if c[1]==0]==[(0,4,5),(1,4,4)]
        rows.append((i,len(rr),len(good)))
    print('three-site routes (total Hodge degree, count, joint zero count)',rows)
    # Actual CP-H09 curve. Reuse its certified signed defect, no new AGM.
    P,Q=210,253;assert P*Q==53130 and gcd(P,Q)==1
    b=pow(P,-1,Q);a=(1-P*b)//Q;assert a*Q+b*P==1
    # Reflected shape and signed minimizing primitive lift already certified.
    yhi=F(1,200);assert F('0.004606597447')<yhi
    lower=min(P,Q)/(1+yhi)**22
    assert lower>187
    print('H09 group products',P,Q,'integral Bezout coefficients',a*Q,b*P,'finite-real multiplicative cost >187')


if __name__=='__main__':
    check_disk();check_outputs();check_routes()
