#!/usr/bin/env python3
"""Exact independent checks for the U4-U5 genuine overlap paired carry."""
from collections import Counter
from itertools import product
from sympy import Matrix, diag, eye, expand, sympify, symbols, zeros

# Actual word-sector masses and exact cutoff support, independently of labels.
words=list(product((-1,1), repeat=4))
xy=lambda w:((w[0]+w[1])//2,(w[2]+w[3])//2)
counts=Counter(map(xy,words))
assert counts[(0,0)]==4 and counts[(-1,-1)]==1
b4,b5=symbols('b4 b5',positive=True)
s4=2*b4*(1-b4);s5=2*b5*(1-b5)
lam2=b5*(1-b4)/(b4*(1-b5))
alphaO2=expand(32*s5*(1-lam2)).cancel()
assert alphaO2==(64*b4*b5-64*b5**2)/b4
assert expand(2*(1+b4*b5)+2*b5*(1-b4))==2+2*b5
assert (s4*s5*lam2-(2*b5*(1-b4))**2).cancel()==0
assert all(expand(2*(x+b4*y))!=0 for x,y in counts if (x,y)!=(0,0))
for i,j in product(range(2),repeat=2):
    H={4,5,6}
    Ai,Bj={i},{2+j}
    nonneg=(Ai|{2,3}|H)&(Bj|{0,1}|H)
    assert nonneg==Ai|Bj|H and nonneg-(Ai|Bj)==H

# Six defects identity, with no global evaluation assumption.
a0,a1,b0,b1,h,c,d,e,t,g=symbols('a0 a1 b0 b1 h c d e t g')
A,B=a0+a1,b0+b1
f=lambda x,y:1-2*(x+y+h)+c*x*y+d*x*h+e*y*h
assert expand(sum(f(a,b) for a,b in product((a0,a1),(b0,b1)))-2*f(A,0)-2*f(0,B)-c*A*B)==0
M=lambda q:Matrix([[1,1/sympify(q)],[q,1]])
cc,dd,ee=2-t-1/t,2-t/g-g/t,2-g-1/g
assert expand((a0*M(t)+b0*M(1)+h*M(g)-eye(2)).det()-f(a0,b0).subs({c:cc,d:dd,e:ee}))==0

m=8; I=eye(m); Z=zeros(m); O=zeros(m)
coeff=[1,-1,0,1,-1,1,0,-1]
for j in range(m-1): Z[j+1,j]=1
for i,a in enumerate(coeff): Z[i,m-1]=-a
Zi=Z.inv()
unit=lambda A:abs(A.det())==1
integral=lambda A:all(x.q==1 for x in A)
rows=Matrix.hstack
cols=Matrix.vstack
I2=eye(2*m)
def reads(l,v,E):
    return cols(l,l*E),rows(v,E.inv()*v)
def paired(L,V,C,D):
    assert integral(C) and integral(D)
    assert L*C==D*V==D*C==I2

# One retuned helper works on the two zero grades alone.
G=Z**8
s=2*I-G-G.inv()
A=s.inv(); h=I-2*A
assert G**2==Z and unit(s) and unit(A) and unit(h)
for t in (I,Z):
    l=rows(I,Z,I)
    v=cols(A*(I+Z**2).inv(),A*Z*(I+Z**2).inv(),h)
    L,V=reads(l,v,diag(t,t,G))
    Q=L*V
    assert unit(Q) and unit((Q-I2)[:m,m:])
    assert (Q-I2)==(Q-I2)[:,m:]*(Q-I2)[:m,m:].inv()*(Q-I2)[:m,:]
    R=Q.inv()*(Q-I2)[:,m:]*(Q-I2)[:m,m:].inv()
    S=(Q-I2)[:m,:]
    N=cols(-Z,I,O)
    base=rows(V,N)
    assert L*N==zeros(2*m,m) and unit(base)
    paired(L,V,V*Q.inv()+N*S,rows(I2,R)*base.inv())

# Two helpers + fixed old receiver on both one-plane exact zero grades.
SH=cols(rows(O,I),rows(I,O))
mu=-Z**2*(I+Z**2).inv()
for t,a,vold in ((Z,I+Z**2,cols(I,Z)),(I,-Z**2,cols(mu,mu*Z))):
    l=rows(I,O,I,Z)
    v=cols(O,I,vold)
    L,V=reads(l,v,diag(SH,t,t))
    e=vold*a.inv()
    N=cols(rows(-I,O),rows(-t,O),rows(e[:m,:],-Z),rows(e[m:,:],I))
    base=rows(eye(4*m)[:,:2*m],N)
    assert unit(base) and L*N==zeros(2*m,2*m)
    coords=base.inv()*V
    Q,W=coords[:2*m,:],coords[2*m:,:]
    X=cols(rows(O,O),rows(I,O))
    P=W-X*Q
    assert P.det()==(-a).det() and unit(P)
    Dk=(I2-Q)*P.inv()
    paired(L,V,base*cols(I2,X),rows(I2-Dk*X,Dk)*base.inv())
# Same two helpers and same frozen receiver on all four crossed nonnegative corners.
for i,j in product(range(2),repeat=2):
    l=rows(I,O,(I,Z)[i],(I,Z)[j])
    v=cols(O,I,(I,Z)[i],mu*(I,Z)[j])
    L,V=reads(l,v,diag(SH,Z,I))
    paired(L,V,eye(4*m)[:,:2*m],rows(I2,(I2-SH)*V[2*m:,:].inv()))

# The signed norm in the actual carrying two-plane and on the fixed extreme.
x,y,z,w=symbols('x y z w')
K=Matrix([[x,y],[z,w]])
T=Matrix([[-1,1],[0,1]])
assert K+T*K*T==Matrix([[2*x-z,-x+z+w],[0,2*w+z]])
assert K+(-eye(2))*K*(-eye(2))==2*K
assert Matrix([[2,0],[3,-1]])+T*Matrix([[2,0],[3,-1]])*T==eye(2)
print("exact: physical overlap/grade sections, symbolic six-defect identity, retuned +1 zero-grade pair, frozen +2 all six, native norm carries")
xc,xd,xe=2-cc,2-dd,2-ee
assert expand(xc**2+xd**2+xe**2-xc*xd*xe-4)==0
print("exact: Laurent trace identity underlying the robust four-of-six dyadic cutoff")
