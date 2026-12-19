"""Exact controls for segment minima between the literal CP400 dyadic endpoints."""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
from runpy import run_path
import sympy as sp

prior=run_path(str(Path(__file__).with_name("check_native_real_dyadic_slice.py")))
log_box,G=prior["log_box"],prior["G"]
A=(Q(1431,1000),Q(179,125))
B=(Q(1673,1000),Q(837,500))
ts=(Q(1,64),Q(1,32))
bad,good,a=Q(297,4000),Q(93,1250),Q(16,255)
for tau,(l,u) in zip(ts,(A,B)):
    assert log_box(G(l))[1]<tau<log_box(G(u))[0]
    assert bad+tau-a*u>0
lo,hi=log_box(Q(51,50))
assert ts[0]<lo<hi<ts[1]
assert bad+hi-Q(8,85)<0<good+lo-Q(8,85)
assert Q(7431,100000)<Q(8,85)-hi<Q(8,85)-lo<Q(7432,100000)
assert bad+ts[0]-a/A[0]>0
assert Q(7,5)<A[0]<A[1]<Q(3,2)<Q(31,20)<Q(8,5)<B[0]<B[1]<Q(9,5)

w,E,V,Z=sp.symbols('w E V Z')
N=2*(w+1)**2+(w-1)**2
D=2*(w+1)**2
g1=sp.cancel(sp.diff(N,w)/N-sp.diff(D,w)/D)
den=(w+1)*(3*w*w+2*w+3)
assert sp.cancel(g1-4*(w-1)/den)==0
p=-6*w**3+4*w*w+10*w+8
assert sp.cancel(sp.diff(g1,w)-4*p/den**2)==0
assert p.subs(w,sp.Rational(7,4))==sp.Rational(179,32)
h=3*w**3+5*w*w-59*w+67
l,u=sp.Rational(29,20),sp.Rational(3,2)
assert h.subs(w,l)>0>h.subs(w,u)
assert not any(l<sp.Rational(k,d)<u for k in (1,67) for d in (1,3))
assert sp.cancel(g1-sp.Rational(1,16)+h/(16*den))==0

c=sp.Rational(3,2)
for k in range(1,7):
    J=[sp.diff(g1,w,j).subs(w,c)/factorial(j+1) for j in range(2*k)]
    T=sum(J[j]*(w-c)**(j+1) for j in range(2*k-1))
    H=sp.Poly(sp.expand(-N*D*sp.diff(T,w)+sp.diff(N,w)*D-N*sp.diff(D,w)),w)
    assert J[-1]!=0
    for _ in range(2*k-1):
        H=H.exquo(sp.Poly(w-c,w))
    assert H.eval(c)!=0 and sp.sign(H.eval(c))==sp.sign(J[-1])

for c,kind in ((Q(7,5),"left"),(Q(3,2),"interior"),(Q(9,5),"right")):
    T=1+(w-c)**2/w
    assert sp.cancel(sp.diff(T,w)-(1-c*c/w**2))==0
    assert ("left" if c<A[0] else "right" if c>B[1] else "interior")==kind
    if kind=="interior":
        assert A[1]<c<B[0] and T.subs(w,c)==1
p=1+(w-Q(3,2))**2*(w-Q(8,5))**2
assert all(A[1]<q<B[0] and p.subs(w,q)==1 for q in (Q(3,2),Q(8,5)))
f=(20*w-31)*(5*w-8)
assert all(f.subs(w,q)>0 for q in (*A,*B,Q(3,2)))
assert all(A[1]<q<B[0] and f.subs(w,q)==0 for q in (Q(31,20),Q(8,5)))
assert sp.cancel(2*(w+1)/(w+1))==2

for F,Q0 in ((w,1),(1,w),(w*w+w+1,w)):
    sA=sp.resultant(N-E*D,F-V*Q0,w)
    sB=sp.resultant(N-E**2*D,F-V*Q0,w)
    R=sp.resultant(sA,sB.subs(V,V-Z),V)
    assert sp.expand(R.subs(Z,0))!=0
print("Actual endpoint intervals, clamp and guard cases, six flat orders and three resultant comparisons verified.")
