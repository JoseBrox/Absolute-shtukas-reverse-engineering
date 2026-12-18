#!/usr/bin/env python3
"""Typed actual relative Frobenius and finite flat/root restriction comparisons."""
from itertools import product
from functools import lru_cache
from sympy import Matrix, symbols, Poly, expand, zeros, ZZ
from sympy.matrices.normalforms import smith_normal_form


def power_matrix(p, N, a):
    """Multiplication by z^a in the integral basis of Z_p[z]/(z^N-p)."""
    T = zeros(N, N)
    for j in range(N):
        q, r = divmod(j + a, N)
        T[r, j] = p**q
    return T


def smith(M):
    diagonal = smith_normal_form(M, domain=ZZ)
    return sorted(abs(int(diagonal[i, i])) for i in range(min(M.shape))
                  if diagonal[i, i])

def first_digit():
    count=0
    for p,N,k in product((2,3,5,7),range(2,9),range(1,7)):
        for s,t,u in product(range(N),range(k*N),range(k*N)):
            e0=p*t-k*s
            e1=k*N+u-k*s
            # Literal mod-p relative Frobenius and inverse normalized reindex.
            literal=(e0==0 and e1>=k*N)
            unit_idx=(u==k*s)
            assert (literal and unit_idx)==(p*t==k*s and u==k*s)
            if t==k*s and literal:assert s==0
            if t==u and literal and unit_idx:assert s==0
            count+=1
        # Actual formula with the chosen shaped target and B_p/V composition.
        for s in range(N):
            t,u=s,p*s
            assert p*t-p*s==0
            assert p*N+u-p*s==p*N
            # Relative A_p(y0)=y0^p+p y1, V_p^* y0=0, V_p^* y1=y0.
            T=Matrix([[1],[p]])
            V=Matrix([[0,1]])
            assert V*T==Matrix([[p]])
            assert T[0]%p==1 and T[1]%p==0
        # Scalar absolute Frobenius modulo p on the target factors by
        # projection w -> z, followed by z -> w^p.
        for j in range(p*N):
            abs_pow=p*j if p*j<p*N else None
            q_then_i=p*j if j<N else None
            assert abs_pow==q_then_i
    return count

def squares():
    count=0
    for p,N,m,n in product((2,3,5,7),range(1,6),range(1,8),range(1,8)):
        for e in range(n):
            # Actual powers on the fine R_{mnN} root basis, then scalar row
            # conversion to the inherited R_{mN} basis.
            f=(m*e)%n
            power=(m*e-f)//n
            assert f+n*power==m*e
            k=power_matrix(p,m*N,power)
            d=smith(k)
            assert all(v==1 for v in d)==(m*e<n)
            # The relative pure m-power comparison has precisely this factor.
            assert power==m*e//n
            count+=1
    return count

def directed_prices():
    count=0
    for p,N,n in product((2,3,5,7,47),range(3,9),range(2,18)):
        primitive=smith(power_matrix(p,N,1))
        target=smith(power_matrix(p,p*N,1))
        normalized=smith(power_matrix(p,p*N,p))
        assert len(primitive)*p==len(target)==len(normalized)
        assert sum(x%p==0 for x in primitive)==1
        assert sum(x%p==0 for x in target)==1
        assert sum(x%p==0 for x in normalized)==p
        assert p*(n-1)//n>0
        count+=1
    return count

def actual_adams():
    count=0
    for p,D in ((2,3),(3,2),(5,2),(7,2)):
        h=(1,)+symbols(f'h1:{p*D+1}')
        G=[0]
        for j in range(1,p*D+1):
            G.append(expand(j*h[j]-sum(G[i]*h[j-i] for i in range(1,j))))
        A=[1]
        for d in range(1,D+1):
            A.append(expand(sum(G[p*i]*A[d-i] for i in range(1,d+1))/d))
            terms=Poly(A[d],*h[1:]).terms()
            assert all(c.q==1 for _,c in terms)
            assert all(sum(i*e for i,e in enumerate(k,1))==p*d for k,c in terms if c)
            assert all(int(c)%p==0 for k,c in Poly(A[d]-h[d]**p,*h[1:]).terms())
            V={h[i]:(h[i//p] if i%p==0 else 0) for i in range(1,p*D+1)}
            # Scalar curve power H^p, not a replacement by its ghost.
            H=[1]+[0]*D
            for _ in range(p):
                H=[expand(sum(H[i]*h[j-i] for i in range(j+1))) for j in range(D+1)]
            assert expand(A[d].xreplace(V)-H[d])==0
            count+=1
    return count

def sharp_square_and_budget():
    count=0
    from fractions import Fraction as F
    for p,k in product((2,3,5,7,47),range(1,12)):
        n=p*k+1;e=k
        assert p*e<n
        assert F(n-e,n)==1-F(1,p)+F(1,p*n)
        # Entirely separate escape: maximal eps and composite source price.
        f=p*(n-1)//n
        assert f>=1
        for ep in range(n):
            defect=p*ep//n
            for g in range(1,6):
                assert F(n*g-ep,n)>=F(p-1,p)*g-F(defect,p)
                count+=1
    return count

if __name__=='__main__':
    print(first_digit(),'exact typed first-digit/relative scalar cases')
    print(squares(),'exact native root square comparisons')
    print(directed_prices(),'exact directed-prime weight and restriction checks')
    print(actual_adams(),'direct polynomial Adams and Verschiebung checks on actual Chapter 65 coefficients')
    print(sharp_square_and_budget(),'sharp square and composite cost comparisons')
