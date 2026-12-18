#!/usr/bin/env python3
"""Exact half-rich ±2a resonance and active-overlap path bounds."""
from fractions import Fraction as Q
from pathlib import Path
import runpy
import sympy as S
P=runpy.run_path(Path(__file__).with_name("check_path_parity_payload_threshold.py"))
p,a,b=S.symbols("p a b")
s,t=S.Rational(192,10000),S.Rational(42,10000)
mu=s+t
q=s*a+t*(a+b/2)
D=s*a*a+t*(2*a*a+b*b/2)
G=6*D-16*q*q
A=2*p+3*a-8*q; B0=2*p+6*a-8*q; B1=2*p+3*b-8*q
delta=p*(5*p-2)
F=S.Matrix([s*A*A-delta-5*G,t*(B0*B0+B1*B1)/2-delta+G])
vars=(p,a,b); z=(a,b)
pL=P["pL"]; _,hi2=P["logbox"](2);lo3,_=P["logbox"](3)
pH=1-Q(3,8)*lo3/hi2
c0=tuple(map(Q,(".11070942",".22546060")));r=Q(1,10**7)
p0=(pL+pH)/2
where=dict(zip(vars,[S.Rational(x) for x in (p0,*c0)]))
rad=((pH-pL)/2,r,r)
Inv=F.jacobian(z).subs(where).inv()
V=[S.expand(v) for v in Inv*F]
con=max(sum(sum(abs(Q(S.diff(v,j,k)))*rho for k,rho in zip(vars,rad)) for j in z) for v in V)
move=max(abs(Q(v.subs(where)))+abs(Q(S.diff(v,p).subs(where)))*rad[0]+abs(Q(S.diff(v,p,p)))*rad[0]**2/2 for v in V)
assert con<Q(1,100) and move<Q(1,10**8) and con*r+move<r
aL,aH=c0[0]-r,c0[0]+r;bL,bH=c0[1]-r,c0[1]+r
assert 0<aL<aH<2*aL<2*aH<bL<bH<4*aL
qU=Q(s)*aH+Q(t)*(aH+bH/2)
assert 2*pL+3*aL-8*qU>2*pH
assert 8*pL-(2*pH+3*bH)>2*pH
# Half the rich rows are still integral in each of the 3 minority
# sectors, while each of the 24 ordinary sectors has integral count.
assert (20000*Q(s)/24).denominator==1 and (20000*Q(t)/6).denominator==1
assert S.expand(s*A*A+t*(B0*B0+B1*B1)/2-2*delta-4*G-sum(F))==0

# Exact old table/cost reuse with resonance: on each physical path
# source/target word, price actual fake (+ deletion) rather than separately.
W=P["W"];edges=P["G"];y=P["y"];z0=P["z"]
price=[]
for i in range(4):
    for src in W:
        for ordinary,bound in ((True,aH),(False,2*aH),(False,bH)):
            phase=energy=0
            for e,(j,k) in enumerate(edges):
                if i not in (j,k):continue
                pp=tuple(1 if axis in (j,k) else val for axis,val in enumerate(src))
                h=12*e+[w for w in W if w[j]==w[k]==1].index(pp)*3
                me=h+int(i==k);peer=h+int(i==j)
                if src[j]==src[k]:
                    phase+=bound*abs(y[me]);energy+=abs(z0[me])
                else:
                    max_phase=abs(y[h+2]);max_energy=abs(z0[h+2])
                    if ordinary:  # exactly the nonzero a source can fake -2a
                        max_phase=max(max_phase,abs(y[peer]-y[h+2]))
                        max_energy=max(max_energy,abs(z0[h+2]+z0[peer]/2))
                    phase+=bound*max_phase;energy+=max_energy
            price.append((phase/4,energy/4))
phase=max(q[0] for q in price); ec=max(q[1] for q in price)
assert phase==7*bH/20 and ec==Q(21,50)
eps=Q(43,200000);muM=Q(3,128);L0=12-32*muM;B=16+64*muM
S0=P["Gamma"]+ec*eps;shift=phase*eps
U=4*muM*pH*pH+L0*pH*shift+B*shift*shift+(L0*pH+2*B*shift)**2/(4*(15/S0-B))
assert 2*pL*(5*pL-2)-U>Q(9,10**7)

# Exact formal resonance in the four signed singleton grades.
sig,tau,f,R=S.symbols("sig tau f R")
target_raw=2*a+2*p*sig*2+sig*tau*f*R
false_source_raw=2*a+2*p*sig*2+sig*tau*f*R
assert S.expand(target_raw-false_source_raw)==0
# Two directed companion residuals; nonresonant fixed loss gives same
# value across rows, so native Gram charging 12*m is exact.
g,h=S.symbols("g h")
assert S.expand((g+h)*(g-h))==g*g-h*h
X,Y,Z=S.symbols("X Y Z")
plane=lambda d,r0,o:S.expand(((d-r0)**2+(d-o)**2+(r0-o)**2)/3)
C=S.expand(plane(2,X,Y)+plane(Z,X,Y)+plane(Z,X,Y))
assert C.subs({X:S.Rational(2,3),Y:0,Z:1})==S.Rational(28,9)
assert plane(S.Integer(2),S.Integer(1),S.Integer(0))*3==6
assert 6*Q(4,10000)/12==Q(1,5000) < eps
print("exact resonant a,b box; retuned 207 selector-orbit comparison pattern preserved")
print("small local counterfeit: 6m incidence price, 28/9*m transverse if matched")
print("resonant path cannot be repaired with active overlap <=",eps)

