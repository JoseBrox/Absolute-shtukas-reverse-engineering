"""Exact controls for regular positive charts and their physical projections."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
from runpy import run_path

def poly(c,w):
    z=Q(0)
    for a in reversed(c): z=w*z+a
    return z
def derivative(c): return [j*c[j] for j in range(1,len(c))]
def powers(a,b,r,sgn):
    return [comb(r,j)*b**j*(sgn*a)**(r-j) for j in range(r+1)]
def slope(P,R,w):
    return poly(derivative(P),w)/poly(P,w)-poly(derivative(R),w)/poly(R,w)
def taylor(c,z,j):
    return sum(c[k]*comb(k,j)*z**(k-j) for k in range(j,len(c)))
def radius(D,B,H,degree):
    lo=Q(1,2**(2*degree*H)); K=2+2**(2*degree*H)
    C0=2**(D+1)*B*B; C=C0*K**(2*D)
    eps=Q(1,(C0*2**(4*D*H))**degree)
    return min(Q(1),lo/(12*D),eps/(4*D*D*C)),eps,Q(B*B*K**(2*D))

checks=0
for a,b,H in [(1,1,1),(2,1,1),(3,2,2)]:
    w0=Q(a,b)
    for r in range(1,14):
        R=[2*x for x in powers(a,b,r,1)]
        P=[x+y for x,y in zip(R,powers(a,b,r,-1))]
        assert all(c>0 for c in P+R) and poly(P,w0)==poly(R,w0)
        c=[poly(R,w0)*taylor(P,w0,j)-poly(P,w0)*taylor(R,w0,j) for j in range(r+1)]
        assert c[:-1]==[0]*r and c[-1]==poly(R,w0)*b**r
        J=((w0,0,0),(1-w0*slope(P,R,w0),1,0),(0,0,1))
        assert J[0][0]*J[1][1]*J[2][2]==w0
        if r>=2: assert J==((w0,0,0),(1,1,0),(0,0,1))
        rho,eps,Z=radius(r,max(sum(P),sum(R)),H,1)
        assert c[-1]>=eps and w0-rho>0
        points=[w0+i*rho/4 for i in range(-4,5)]
        for w in points:
            y=w-w0
            if y:
                v=slope(P,R,w)
                assert v*y**(r-1)>0
                assert abs(v)>=r*eps*abs(y)**(r-1)/(2*Z)
        for k,w in enumerate(points):
            for wp in points[k+1:]:
                if r%2==0 and (w-w0)*(wp-w0)<0: continue
                z=poly(P,w)/poly(R,w); zp=poly(P,wp)/poly(R,wp)
                assert abs(z-zp)/max(z,zp)>=eps*abs(w-wp)**r/(2**r*Z)
                checks+=1
        if r%2==0:
            for w in points:
                wp=w0*w0/w
                assert poly(P,w)*poly(R,wp)==poly(P,wp)*poly(R,w)

for M in (2,7,23,10**5):
    e=Q(1,M)
    assert slope([1+e,1],[1,1],Q(1))==-e/(2*(2+e))
    for w in (Q(1),e):
        w2=(M-1+w)/M
        assert Q(w,M)/w2==(Q(1,M) if w==1 else Q(1,M*M-M+1))
    w=1+e/2
    R=lambda w:1+e*(w-1)-(w-1)**2
    assert R(w)==1+e*e/4 and R(w-e/4)==R(w+e/4)<R(w)

A=run_path(str(Path(__file__).with_name('check_common_active_filtered_comparison.py')))
d=(0,1,2,3)
words=[A['src168'](d)[0]]+[A['targ168'](d,i,1)[0] for i in (1,2,3)]
assert [tuple(i for i,v in enumerate(w) if v==1) for w in words]==[(0,),(0,1),(0,2),(0,3)]
assert [tuple(j for j,v in enumerate(w) if v==1)==(0,) for w in words]==[True,False,False,False]
assert [w[1]==1 for w in words]==[False,True,False,False]
print('actual CP391 positive projection controls PASS:',checks,'certified pairwise margins')

# Affine positive-log germs with genuinely different regular projections.
from itertools import combinations
from math import gcd,lcm,prod
import sympy as sp

def prmax(V):
    V=[sp.Rational(x) for x in V]
    D=lcm(*(int(x.q) for x in V))
    M=[int(x*D) for x in V]
    g=gcd(*M)
    return max(abs(x)//g for x in M)
def tangent(A,I):
    U=tuple(i for i in range(A.cols) if i not in I)
    T=sp.zeros(A.cols,len(U)); B=-A[:,list(I)].inv()*A[:,list(U)]
    for k,i in enumerate(I): T[i,:]=B[k,:]
    for k,i in enumerate(U): T[i,k]=1
    assert A*T==sp.zeros(A.rows,len(U))
    return T,U
count=0
for grad in ([[1,2,0],[0,2,3]], [[1,1,1,1]], [[2,3,5,7],[11,4,0,13]],
             [[1,0,1,1,2],[0,1,1,0,1],[0,0,1,2,1]]):
    n=len(grad[0]); m=len(grad)
    W=sp.diag(*[sp.Rational(i+2,i+1) for i in range(n)])
    A=sp.diag(*[sp.Rational(1,i+2) for i in range(m)])*sp.Matrix(grad)
    G=A*W
    Is=tuple(combinations(range(n),m)); D={I:G[:,list(I)].det() for I in Is}
    C=prmax(D.values())
    assert C*C<=m**m*prod(prmax(G[r,:])**2 for r in range(m))
    for I in Is:
        assert D[I]==prod(W[i,i] for i in I)*A[:,list(I)].det()
        if not D[I]: continue
        T,U=tangent(G,I); T0,_=tangent(A,I)
        for J in Is:
            if not D[J]: continue
            R,V=tangent(G,J); L=T[list(V),:]
            assert R[list(U),:]*L==sp.eye(len(U))
            assert L.det()==(-1)**(sum(I)+sum(J))*D[J]/D[I]
            assert L==W[list(V),list(V)].inv()*T0[list(V),:]*W[list(U),list(U)]
            assert all(max(abs(int(sp.Rational(z).p)),int(sp.Rational(z).q))<=C for z in L)
            count+=1
print(count,'exact changed projection pairs passed.')
