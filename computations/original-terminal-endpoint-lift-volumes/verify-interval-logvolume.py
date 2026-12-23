#!/usr/bin/env python3
"""Finite original-template graph check; no Gaussian or native metric is assigned."""
from sympy import Matrix, Rational as F, diag, eye, kronecker_product as K, zeros
n=10; t1,t2,lo,mid,hi=5,6,7,8,9
I=eye(n); e=[I[:,j] for j in range(n)]
r={j:e[j]+e[n-1-j] for j in range(t1,n)}
r[7]+=e[6]
r[8]+=e[6]
W=Matrix.hstack(*([r[j] for j in range(t1,n)]+e[t1:]))
assert abs(W.det())==1
Hi=W.inv()
H=Hi.T*diag(*[F(j%4+1,j%3+1) for j in range(n)])*Hi
def block(vecs):
    return Matrix.hstack(*vecs) if vecs else zeros(n,0)
def P(x): return block(e[:x])
def Q(x): return block(e[x:])
def R(x): return block([r[j] for j in range(x,n)])
def D(x,y): return block([r[j] for j in range(x,y)])
def E(x,y): return block(e[x:y])
def qinv2(S,P0):
    G=S.T*H*S
    X=P0.T*H*S
    QG=G-X.T*(P0.T*H*P0).inv()*X
    return G.det()/QG.det()
csR=lambda x:qinv2(R(x),P(x))
csQ=lambda x:qinv2(Q(x),P(x))
cD=lambda x,y:qinv2(D(x,y),P(x))
cE=lambda x,y:qinv2(E(x,y),P(x))
assert cD(lo,hi)==cD(lo,mid)*cD(mid,hi)
assert cE(lo,hi)==cE(lo,mid)*cE(mid,hi)
assert cD(t2,hi)*csR(hi)==csR(t2)
assert cE(lo,hi)*csQ(hi)==csQ(lo)

BC=[Matrix(b) for b in [(1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1)]]
def right(T):
    Ds=[P(t1),R(t1),P(t2),R(t2),P(T),Q(T)]
    Fm=Matrix.hstack(*(K(b,V) for b,V in zip(BC,Ds)))
    S=diag(*Ds) # common external right-label source, each full physical n
    G=diag(*(V.T*H*V for V in Ds))
    return Fm,S,G
vals={}
for T in (lo,mid,hi):
    Fm,S,G=right(T)
    exact=G.det()/(Fm.det()**2*H.det()**3)
    pred=cD(t1,t2)*cD(t2,T)**2*csR(T)**2*csQ(T)/3**(2*(T-t1))
    assert exact==pred
    vals[T]=exact
    assert all(x.q==1 for x in 3*Fm.inv())
assert vals[hi]/vals[lo]==1/(3**(2*(hi-lo))*cE(lo,hi))

for A in (8,9):
    for V in (5,6,7):
        for q in (2,3,7):
            domains=(P(A),Q(A),R(V),P(V))
            B=[Matrix(b) for b in [(1,0),(0,1),(1,1),(1,q)]]
            Fm=Matrix.hstack(*(K(b,Z) for b,Z in zip(B,domains)))
            G=diag(*(Z.T*H*Z for Z in domains))
            exact=G.det()/(Fm.det()**2*H.det()**2)
            assert exact==csR(V)*csQ(A)/q**(2*V)

Y=Matrix.hstack(*(3*K(eye(3)[:,i],e[j])
                  for j in (lo,mid) for i in range(3)))
all_lifts={}
for T in (lo,mid,hi):
    Fm,S,G=right(T)
    V=Fm.inv()*Y
    assert all(x.q==1 for x in V)
    all_lifts[T]=S*V
AB=Matrix.hstack(all_lifts[hi][:,:3],all_lifts[lo][:,3:])
assert AB==all_lifts[mid]
# No source orthogonality assumption: verify one genuine overlap and Fischer.
Q=AB.T*diag(*([H]*6))*AB
assert Q[:3,3:]!=zeros(3)
assert Q.det()<Q[:3,:3].det()*Q[3:,3:].det()
assert (Y.T*diag(H,H,H)*Y)[:3,3:]==zeros(3)

# Distinct logical gate: the suffix oblique projection and Fischer angle.
t=F(3,5)
A=Matrix([[1,t],[t,1]]) # inherited form in two actual interval directions
B=Matrix([[0,1]])      # original suffix projection
assert (B*A.inv()*B.T)[0]==1/(1-t*t)
S0=diag(F(1,100),F(99,100)); S1=diag(F(99,100),F(1,100))
assert S0+S1==eye(2) and S0.det()==S1.det() and S0!=S1
print("exact: interval/tail log-volume telescopes; 3 right and 18 left determinant cases")
print("same physical 3E^3 lift splice with original earlier spill; nonorthogonal lifted blocks")
print("oblique suffix angle and spectrum-vs-operator symmetry checks")
