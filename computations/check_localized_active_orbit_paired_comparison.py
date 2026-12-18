#!/usr/bin/env python3
"""Independent exact checks of the localized nonlinear pairing handoff."""
from collections import Counter, defaultdict
from itertools import product
from fractions import Fraction
from sympy import Matrix, diag, eye, expand, prod, symbols, zeros

# Actual conditional old-Walsh/cubic fill counts.
fibres=defaultdict(Counter)
for f in product((-1,1), repeat=6):
    v=[prod(f[i] for i in S) for S in ((0,1),(1,5),(0,4),(4,5))]
    eta_a,eta_b=(prod(f[i] for i in S) for S in ((0,1,2),(5,1,3)))
    fibres[tuple(v)][eta_a-eta_b]+=1
assert len(fibres)==8
assert all(c=={-2:2,0:4,2:2} for c in fibres.values())

# Work over the literal old cyclotomic integer order in its regular matrices.
m=8; I=eye(m); Z=zeros(m); O=zeros(m)
coeff=[1,-1,0,1,-1,1,0,-1] # Phi_15 (ascending, excluding monic term)
for j in range(m-1): Z[j+1,j]=1
for i,a in enumerate(coeff): Z[i,m-1]=-a
Zi=Z.inv()
def unit(M): return abs(M.det())==1
def integral(M): return all(x.q==1 for x in M)
C=(I-Z)*(I-Zi); Ci=C.inv(); U=(I-Z).inv()
assert all(unit(x) for x in (Z,Z-Zi,I-Z,I+Z,I+Z**2,C,Z+Zi))
assert not (C-4*I).is_zero_matrix

def rows(*xs):return Matrix.hstack(*xs)
def cols(*xs):return Matrix.vstack(*xs)
I2=eye(2*m)
def receiver(l,v,E):
    return cols(l,l*E), rows(v,E.inv()*v)
def paired(L,V,N,D_K,C_K):
    Q=L*V; W=rows(V,N)
    assert unit(W)
    assert D_K*C_K==I2-Q.inv()
    C0=V*Q.inv()+N*C_K
    D0=rows(I2,D_K)*W.inv()
    assert integral(C0) and integral(D0)
    assert L*C0==D0*V==D0*C0==I2
    return C0,D0

# No-helper two-opposing actual A cuts, one *fixed* receiver.
B=I-2*Ci
lamB=rows(I,Z)
vecB=cols(B*(I+Z**2).inv(),B*Z*(I+Z**2).inv())
assert lamB*vecB==B and unit(B)
for i in range(2):
    k=(I,Z)[i]
    l=rows(k,lamB)
    v=cols(Ci*k.inv(),vecB)
    E=diag(Z,I,I)
    L,V=receiver(l,v,E)
    N=cols(O,-Z,I)
    Q=L*V; Qm=Q-I2
    assert (Qm[:m,m:]==-Z*Ci) and unit(Qm[:m,m:])
    assert Qm==Qm[:,m:]*Qm[:m,m:].inv()*Qm[:m,:]
    paired(L,V,N,Q.inv()*Qm[:,m:]*Qm[:m,m:].inv(),Qm[:m,:])
for j in range(2):
    x=2*Ci; y=(B*(I+Z**2).inv(),B*Z**2*(I+Z**2).inv())[j]
    assert I-2*(x+y)+C*x*y==I-4*Ci and not (I-4*Ci).is_zero_matrix

# Formal determinant and general two-plane scalar dyadic necessity.
x,y,s,t=symbols('x y s t', nonzero=True)
Q=Matrix([[x+y,x/s+y/t],[s*x+t*y,x+y]])
assert expand(Q.det()-x*y*(2-s/t-t/s))==0
assert expand(s*x+t*y+s*t*(x/s+y/t)-(s+t)*(x+y))==0
# Odd-prime sign escape in rank2: exact at target evaluation level.
assert Q.subs({x:Fraction(1,2),y:Fraction(1,2),s:1,t:-1})==eye(2)

# One helper: each G_ij has separately integral exact paired embedding.
lam=rows(I,Z,I,Z,I);v=cols(U,U*Zi,-U,-U*Zi,I)
assert lam*v==I
d=U*(Zi-Z)
Q0=cols(rows(I,d),rows(O,I))
for i,j in product(range(2),repeat=2):
    kb=(I,Z)[j]
    ia=(I,Z)[i]
    l=rows(ia,kb,I)
    z=cols(U*ia.inv(),-U*kb.inv(),I)
    L,V=receiver(l,z,diag(Z,I,I))
    assert L*V==Q0
    N=cols(O,I,-kb)
    assert L*N==zeros(2*m,m)
    C0,D0=paired(L,V,N,cols(d,O),rows(O,I))
    # Associated true rays and helper inclusion and complementary retraction.
    keep=(i,2+j,4)
    T=rows(*(eye(5*m)[:,k*m:(k+1)*m] for k in keep))
    Lg,Vg=receiver(lam,v,diag(Z,Z,I,I,I))
    assert Lg*T*C0==D0*T.T*Vg==D0*T.T*T*C0==I2
assert set(range(5)).intersection(*[{i,2+j,4} for i,j in product(range(2),repeat=2)])=={4}

# Two helper coordinates: one literal coherent old embedding for ALL corners.
lam2=rows(I,Z,I,Z,I,O);v2=cols(I,Z,-I,-Z,I,O)
E2=diag(Z,Z,I,I,cols(rows(O,I),rows(I,O)))
Lb,Vb=receiver(lam2,v2,E2)
H=eye(6*m)[:,4*m:6*m]
assert Lb*H==H.T*Vb==H.T*H==I2
for i,j in product(range(2),repeat=2):
    keep=(i,2+j,4,5)
    T=rows(*(eye(6*m)[:,k*m:(k+1)*m] for k in keep))
    assert T*T.T*H==H and H.T*T*T.T==H.T
    assert Lb*T*T.T*H==H.T*T*T.T*Vb==I2
print("exact: eight Walsh fibers, two opposing paired rank3 sections, dyadic identity, all four +1-helper corners, coherent +2-helper inclusions")

# Actual unretuned CP330 one-cut and mixed-corner defect norms.
mu=-Z**2*(I+Z**2).inv()
a=(I,Z**2); b=(mu,mu*Z**2)
A=a[0]+a[1]; B=b[0]+b[1]
def defect(x,y): return I-2*(x+y)+C*x*y
assert [abs(defect(x,B).det()) for x in a]+[abs(defect(A,y).det()) for y in b]==[31,61,26821,34101]
assert [abs(defect(x,y).det()) for x,y in product(a,b)]==[1,25,30721,271]
QH=cols(rows(O,I),rows(I,O))
for i,j in product(range(2),repeat=2):
    l=rows(I,O,(I,Z)[i],(I,Z)[j])
    v=cols(O,I,(I,Z)[i],mu*(I,Z)[j])
    L,V=receiver(l,v,diag(QH,Z,I))
    C0=eye(4*m)[:,:2*m]
    V_old=V[2*m:,:]
    assert unit(V_old)
    D0=rows(I2,(I2-QH)*V_old.inv())
    assert integral(D0) and L*C0==D0*V==D0*C0==I2
L,V=receiver(rows(I,O,O),cols(O,I,O),diag(QH,I))
assert L*V==QH
paired(L,V,cols(O,O,I),cols(I,-I),rows(I,-I))
print("exact: eight literal robust defect norms; unchanged-receiver +2 pointwise and +3 coherent paired constructions")
