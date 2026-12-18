#!/usr/bin/env python3
"""Actual parity matrix factorization and marked Cartesian restriction."""
from itertools import product
from sympy import Matrix,eye,expand,symbols,zeros
from relative_native_frobenius_square import smith

def test(p,q,m):
    n=p*q+1; Q=m*q+(m-1)//p; P=m*n; j=(m-1)//p
    x,Y=symbols('x Y')
    M=Matrix([[x**(p-1),Y**(P-Q)],[-Y**Q,-x]])
    T=Matrix.diag(1,Y**j)
    S=(T.inv()*M*T).applyfunc(expand)
    E=Matrix([[x**(p-1),Y**(m*(n-q))],[-Y**(m*q),-x]])
    assert S==E
    assert (T.inv()*M.adjugate()*T).applyfunc(expand)==E.adjugate()
    assert (M*M.adjugate()).applyfunc(expand)==(Y**P-x**p)*eye(2)
    assert (Matrix([[1,x**(p-1)/Y**Q]])*T).applyfunc(expand)==Matrix([[1,x**(p-1)/Y**(m*q)]])
    return True

def loss(p,q,N):
    n=p*q+1;L=p*n*N
    B={n*a+p*b for a in range(p*N) for b in range(n)}
    assert len(B)==L
    def member(v):
        return v>=0 and v>=(v%p)*n
    loss=[]
    for e in B:
        # Actual J basis uses e unless w times that monomial needs one p.
        v=e if member(e+1) else e+L
        u=next(s+ n-1 for s in B if (s+n-1)%L==e%L)
        assert (u-v)%L==0 and u>=v
        loss.append((u-v)//L)
    assert sorted(loss)==[0]*(L-q)+[1]*q
    return True

def tensor_torsion(p,q,N):
    n=p*q+1;L=p*n*N;B=sorted({n*a+p*b for a in range(p*N) for b in range(n)})
    assert len(B)==L
    def member(v):return v>=0 and v>=(v%p)*n
    J=[v if member(v+1) else v+L for v in B]
    jidx={v%L:i for i,v in enumerate(J)}
    def mult(a):
        M=zeros(L,L)
        for i,v in enumerate(J):
            z=v+a;l=jidx[z%L]
            k=(z-J[l])//L
            assert k>=0 and z-J[l]==k*L
            M[l,i]=p**k
        return M
    a,b,c,x=mult(p*q),mult((p-1)*n),mult(p*(n-q)),mult(n)
    M=Matrix.vstack(Matrix.hstack(b,c),Matrix.hstack(-a,-x))
    A=Matrix.vstack(Matrix.hstack(-x,-c),Matrix.hstack(a,b))
    assert M*A==A*M==zeros(2*L,2*L)
    assert smith(M)==smith(A)==[1]*(L-2*q)+[p]*(2*q)
    alpha,beta=n-1,n*(p-1);lam=beta-alpha
    if p>=3:
        assert {lam%p,(2*lam)%p}=={p-1,p-2}
        assert {(2*beta-alpha)%p,(beta+p*n-2*alpha)%p}=={p-1,p-2}
    return True

if __name__=='__main__':
    print(sum(test(p,q,p*a+1) for p,q,a in product((2,3,5,7),range(5),range(1,6))),
          'exact inherited parity and adjugate matrices')
    print(sum(loss(p,q,N) for p,q,N in product((2,3,5,7),range(6),range(1,4))),
          'actual one-generator quotient Smith profiles')

    print(sum(tensor_torsion(p,q,N) for p,q,N in product((2,3,5),range(1,4),range(1,3))), 'exact self-tensor and periodic Tor Smith computations')
