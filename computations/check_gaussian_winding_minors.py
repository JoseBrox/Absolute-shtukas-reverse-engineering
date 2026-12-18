"""Independent exact checks of hidden winding mechanics; Gaussian diagnostics optional."""
from itertools import combinations, product
from collections import Counter
from sympy import Matrix, symbols, expand, Rational

def flags(n):
    checks=0
    for s in range(1,n+1):
        for I in combinations(range(n),s):
            A=[[int(i==j or I[j]==i) for j in range(s)] for i in I]
            assert Matrix(A).det()==1
            checks+=1
    return checks

def winding(M,L):
    binary=[]
    for ell in range(L):
        C=Counter((r//L,(ell+r%L)%L) for r in range(M*L))
        assert len(C)==M*L and set(C.values())=={1}
        binary.append(C)
    assert all(C==binary[0] for C in binary)
    assert {(r,(ell+r%L)%L) for r,ell in product(range(M*L),range(L))}==set(product(range(M*L),range(L)))
    return L

def two_windings(M,L,U):
    count=0
    for ell,eta in product(range(L),range(U)):
        C=Counter((k//(L*U),(ell+(k//U)%L)%L,(eta+k%U)%U) for k in range(M*L*U))
        assert len(C)==M*L*U and set(C.values())=={1}
        count+=1
    return count

if __name__=='__main__':
    print(sum(flags(n) for n in range(2,9)),"exact unit projection minors in unsymmetrized lower chart.")
    print(sum(winding(M,L) for M,L in product(range(2,11),repeat=2)),"single spectators; all output digit grids exactly uniform.")
    print(sum(two_windings(M,L,U) for M,L,U in product(range(2,7),repeat=3)),"double spectators; all output digit grids exactly uniform.")
    p=symbols('p')
    vX=2*p*p+1+2*p*(1-p)
    cov0=3*p/2+Rational(1,2)
    beta2=(1-2*p)/2
    c2=p*p/2
    assert expand(vX-(1+2*p))==0
    assert expand(c2+beta2-(1-p)**2/2)==0
    assert expand(cov0-(1-p)/2-2*p)==0
    print("Exact normalized marginal and mixed covariance polynomial identities.")
