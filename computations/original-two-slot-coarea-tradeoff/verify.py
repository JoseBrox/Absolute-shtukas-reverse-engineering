#!/usr/bin/env python3
"""AQ exact original AP20d two-slot step controls, not a Gaussian realization."""
from itertools import permutations
from sympy import Matrix, Rational as R, eye, zeros, kronecker_product as K

I = eye(2)
e, f = I[:,0], I[:,1]
l = [e, f, e+f]
n = [e+2*f, 2*e+f, e-f]
G = Matrix([[2,-1],[-1,2]])
G4 = K(G,G)
D = [K(u,u)/2 for u in l]
N = [K(u,u)/6 for u in n]
def cat(cols):
    return Matrix.hstack(*cols)
def P(A,H):
    return A*(A.T*H*A).inv()*A.T*H
def normed(x,H):
    return (x.T*H*x)[0]
def coordinates(B,x):
    return B.gauss_jordan_solve(x)[0]

for i,j in permutations(range(3),2):
    a,b=l[i],l[j]
    # First three columns are the two ORIGINAL same-path offers' sum.
    M=cat([K(a,a),K(a,b),K(b,a),K(b,b)])
    assert abs(M.det())==1
    assert (N[i].T*G4*M[:,:3])==zeros(1,3)
    assert (N[i].T*G4*D[j])[0]==R(3,4)
for i in range(3):
    assert normed(D[i],G4)==normed(N[i],G4)==1
    assert (N[i].T*G4*D[i])[0]==0
assert sum((P(d,G4) for d in D),zeros(4))==sum((P(n0,G4) for n0 in N),zeros(4))
S=cat([K(e,e), K(e,f)+K(f,e), K(f,f)])
A=K(e,f)-K(f,e)
assert abs(cat([S,A]).det())==2  # NOT the ordinary two-slot pair split at 2
assert abs(coordinates(S,cat([K(u,u) for u in l])).det())==1
print("6 original ordered primitive pairs; quotient singular 3/4 in product metric")
print("domain/dual projector balance; primitive symmetric triple, real Sym/Alt split has index 2")

s=Matrix([[0,1],[1,0]])
t=Matrix([[1,-1],[0,-1]])
group=[I,s,t,s*t,t*s,s*t*s]
assert len({tuple(g) for g in group})==6
GB=S.T*G4*S
G0=K(GB,G4)
# Multiplicity B = Sym^2(V). Invariant identity tensor between B and chart Sym^2(V).
w=zeros(12,1)
for p in range(3):
    w+=K(eye(3)[:,p], S*GB.inv()[:,p])
assert normed(w,G0)==3
for g in group:
    gg=K(g,g)
    B=coordinates(S,gg*S)
    h=K(B,gg)
    assert h*w==w and h.T*G0*h==G0
count=0
for lam in (R(1,7),R(1,2),R(1),R(5),R(31,2)):
    H=G0+lam*G0*w*w.T*G0
    Hi=H.inv()
    for i,j in permutations(range(3),2):
        fD,fN = K(eye(3),D[j]),K(eye(3),N[i])
        Domain = fD.T*H*fD
        Dual = fN.T*G0*Hi*G0*fN
        Quotient = GB*Dual.inv()*GB
        expected=(1+lam)*(1-lam/(1+3*lam))
        assert Domain.det()*Dual.det()/GB.det()**2==expected>1
        u,v=coordinates(S,D[j]), coordinates(S,N[i])
        x=v-u*(u.T*GB*v)[0]
        assert normed(x,Quotient)>normed(x,Domain)>0
        # The same Rayleigh quotient times 9/16 exceeds the product singular²
        # benchmark, while the exact determinant of all squared singulars drops.
        assert (R(9,16)*Quotient).det()/Domain.det()==R(9,16)**3/expected
        count+=1
print(count,"mixed multiplicity determinant and hostile individual-singular checks")

# Exact direct tensor law and normalization, no independent regrading.
H1=Matrix([[5,1],[1,2]])
H2=Matrix([[3,-1],[-1,4]])
HH=K(H1,H2)
for i,j in permutations(range(3),2):
    a,b=l[i],l[j]
    R1=(b.T*H1*(I-P(a,H1))*b)[0]/normed(b,H1)
    R2=(b.T*H2*(I-P(a,H2))*b)[0]/normed(b,H2)
    PP=cat([K(a,a),K(a,b),K(b,a)])
    DD=K(b,b)
    val=(DD.T*HH*(eye(4)-P(PP,HH))*DD)[0]/normed(DD,HH)
    assert val==R1*R2
print("6 unequal prescribed-product quotient identities")
