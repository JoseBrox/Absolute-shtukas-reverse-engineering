#!/usr/bin/env python3
"""Exact finite controls for CL. Requires Python 3 and SymPy."""
from random import Random
from sympy import Matrix, Rational, eye, zeros, diag, kronecker_product as kron
from sympy.matrices.normalforms import hermite_normal_form as hnf

def cols(E,ix): return E[:,list(ix)]
def gdet(U,H): return (U.T*H*U).det() if U.cols else 1
def index_mod(U,m):
    return int(hnf(U.row_join(m*eye(U.rows))).det())
def gram_lift(A,K,V):
    return kron(qA,A).row_join(kron(qK,K)).row_join(kron(qV,V))
def gauge(A,K,V,H):
    if not A.cols or not K.cols: return 1
    GA=A.T*H*A; GK=K.T*H*K; J=A.T*H*K
    return (eye(K.cols)-Rational(1,12)*GK.inv()*J.T*GA.inv()*J).det()

B=Matrix([[1,1,1,0,1,0],[2,0,1,1,0,0],[0,0,1,0,3,1]])
qA=Matrix([1,0,-2,0,1,0]); qK=Matrix([0,-1,0,0,1,0]); qV=Matrix([0,0,0,0,0,1])
Q=qA.row_join(qK).row_join(qV)
assert Q.T*Q==Matrix([[6,1,0],[1,2,0],[0,0,1]])
assert B*Q==Matrix([[0,0,0],[0,0,0],[1,3,1]])
rnd=Random(2700)
n=6
combos=[
    ((0,1,2),(3,4),(5,)),
    ((0,),(3,),(5,)),
    ((0,1),(3,4),()),
    ((),(3,),()),
    ((0,1,2),(),(5,)),
    ((0,1,2),(3,4),(5,)),]
base=combos[0]; sizes=tuple(map(len,base))
ntest=ar=ge=sharp=0
for j in range(24):
    T=eye(n)
    for k in range(12):
        i,l=rnd.sample(range(n),2); T[:,i]=T[:,i]+rnd.randrange(-3,4)*T[:,l]
    H=eye(n)
    for k in range(j%4):
        u=Matrix([rnd.randrange(-3,4) for _ in range(n)]); H+=u*u.T
    assert abs(T.det())==1
    SA,SK,SV=[cols(T,I) for I in base]
    HT=kron(eye(6),H)
    F0=gram_lift(SA,SK,SV)
    mod0=SA.row_join(3*SK).row_join(SV)
    G0=gauge(SA,SK,SV,H)
    weights0=6**sizes[0]*2**sizes[1]
    g0=gdet(F0,HT)
    separate0=gdet(SA,H)*gdet(SK,H)*gdet(SV,H)
    assert g0==weights0*separate0*G0
    for Aset,Kset,Vset in combos:
        A,K,V=[cols(T,I) for I in (Aset,Kset,Vset)]
        delA,delK,delV=[i-j for i,j in zip(sizes,map(len,(Aset,Kset,Vset)))]
        X=gram_lift(A,K,V)
        image=A.row_join(3*K).row_join(V)
        Y=cols(F0,tuple(i for i in range(n) if i not in Aset+Kset+Vset))
        g1=gdet(X,HT)
        separate1=gdet(A,H)*gdet(K,H)*gdet(V,H)
        G1=gauge(A,K,V,H)
        assert G0<=G1 and G0/G1>=Rational(11,12)**(delA+delK)
        assert g1==6**len(Aset)*2**len(Kset)*separate1*G1
        if X.cols:
            quotient=Y.T*HT*Y-(Y.T*HT*X)*(X.T*HT*X).inv()*(X.T*HT*Y)
        else:
            quotient=Y.T*HT*Y
        assert quotient.det()==g0/g1
        assert quotient.det()==(separate0/separate1)*6**delA*2**delK*(G0/G1)
        # In the actual initial marked basis, the discarded output has 3 on K.
        idx=(T.inv()*image)
        omitted=tuple(i for i in range(n) if i not in Aset+Kset+Vset)
        P=cols(eye(n),omitted)
        assert idx.T*P==zeros(idx.cols,len(omitted))
        assert abs((P.T*T.inv()*mod0*P).det())==3**delK
        ge+=1
        for p,h in ((2,1),(2,3),(3,1),(3,2),(3,3),(5,1),(7,2)):
            m=p**h
            ix0=index_mod(mod0,m)
            ix1=index_mod(image,m)
            assert ix1//ix0==p**(h*(delA+delK+delV)-(p==3)*delK)
            ar+=1
    ntest+=1
# Sharpness: distinct primitive complementary physical lines with almost collinear vectors.
e=Matrix([1,0])
for m in (1,2,4,8,16,64,256):
    k=Matrix([m,1])
    v=zeros(2,0)
    z=gauge(e,k,v,eye(2))
    assert z==1-Rational(1,12)*Rational(m*m,m*m+1)
    assert z-Rational(11,12)==Rational(1,12*(m*m+1))
    sharp+=1
print(f"{ntest} integral marked fixtures; {ge} exact source Gram and quotient checks.")
print(f"{ar} exact ambient prime-depth quotient sizes; {ge} paid projected index controls.")
print(f"{sharp} exact near-parallel sharpness controls; no finite fixture models the original Gaussian rank law.")
