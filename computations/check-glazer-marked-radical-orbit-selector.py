#!/usr/bin/env python3
"""Construct finite integral radical algebras and test exact common orbit rows."""

from itertools import combinations, product
from math import comb, prod

import sympy as S

Y=S.Symbol('Y')


def eval_field(f,x,modulus):
    out=S.Poly(0,Y,domain=S.QQ)
    for a in f.all_coeffs():
        out=(out*x+a).rem(modulus)
    return out


def pow_field(x,n,modulus):
    out=S.Poly(1,Y,domain=S.QQ)
    while n:
        if n&1:
            out=(out*x).rem(modulus)
        n//=2
        if n:
            x=(x*x).rem(modulus)
    return out


def algebra(g,N,f,q=1):
    """g lower coefficients; X**N=q**(N-1) f(Theta), one endpoint."""
    D=len(g)
    book=list(product(range(D),range(N//2),range(N)))
    loc={abc:i for i,abc in enumerate(book)}
    M=len(book)

    def t_power(r):
        if r<D:
            return [int(i==r) for i in range(D)]
        return [-sum(a*b for a,b in zip(g,words)) for words in zip(*(t_power(r-D+j) for j in range(D)))]

    def replacement(a,b,c,coord):
        if coord==0:
            return [(i,b,c,x) for i,x in enumerate(t_power(a+1)) if x]
        if coord==1:
            return [(a,b+1,c,1)] if b+1<N//2 else [(a,0,c,-1)]
        if c+1<N:
            return [(a,b,c+1,1)]
        ker=[sum(q**(N-1)*val*t_power(a+j)[i] for j,val in enumerate(f)) for i in range(D)]
        return [(i,b,0,x) for i,x in enumerate(ker) if x]

    mats=[]
    for coord in range(3):
        mat=S.zeros(M)
        for j,(a,b,c) in enumerate(book):
            for u,v,w,n in replacement(a,b,c,coord):
                mat[loc[u,v,w],j]=n
        mats.append(mat)
    assert all(m*n==n*m for m in mats for n in mats)

    T=2*comb(M,2)
    for t in range(T+1):
        A=mats[0]+t*mats[1]+t*t*mats[2]
        P=S.Poly(A.charpoly(Y).as_expr(),Y,domain=S.QQ)
        if S.degree(S.gcd(P,P.diff()))==0:
            break
    else:
        raise AssertionError('separator cutoff violated')
    assert t<=T
    e=S.zeros(M,1); e[0]=1
    cols=[e]
    for _ in range(1,M):
        cols.append(A*cols[-1])
    basis=S.Matrix.hstack(*cols)
    delta=abs(int(basis.det(method='domain-ge')))
    disc=abs(int(S.discriminant(P)))
    assert delta and disc and disc%delta**2==0
    bound=max(2,max(map(abs,g)),max(map(abs,f)),q)
    C=3*(1+bound+D*bound**2*(1+bound)**D)*max(1,T)**2
    assert delta<=(2*C)**comb(M,2)
    inv=basis.inv(method='DM')
    coords=[S.Poly.from_list(list(reversed(list(inv*m*e))),Y,domain=S.QQ) for m in mats]
    assert all(delta%a.q==0 for x in coords for a in x.all_coeffs())
    factors=[pol for pol,multiplicity in S.factor_list(P)[1] for _ in range(multiplicity)]
    assert prod(factors)==P
    return t,coords,factors


def group(t,coords,F,N):
    base,c,r=[x.rem(F) for x in coords]
    powers=[pow_field(c,i,F) for i in range(N)]
    return {(u,v) for u in range(1,N,2) for v in range(N)
            if eval_field(F,(base+t*powers[u]+t*t*powers[v]*r).rem(F),F).is_zero}


def orbit_controls():
    N=8
    t,coords,factors=algebra([0],N,[16])
    assert len(factors)==8 and all(F.degree()==4 for F in factors)
    zmod=S.Poly(Y**4+1,Y,domain=S.QQ)
    z=S.Poly(Y,Y,domain=S.QQ)
    radical=(z+pow_field(z,7,zmod)).rem(zmod)
    first=(t*z+t*t*radical).rem(zmod)
    second=(t*z+t*t*(z*radical).rem(zmod)).rem(zmod)
    F1,=[F for F in factors if eval_field(F,first,zmod).is_zero]
    F2,=[F for F in factors if eval_field(F,second,zmod).is_zero]
    assert F1!=F2
    G1=group(t,coords,F1,N)
    G2=group(t,coords,F2,N)
    assert G1=={(1,0),(3,4),(5,4),(7,0)}
    assert G2=={(u,(v+u-1)%8) for u,v in G1}
    assert (3,6) in G2 and (3,6) not in G1
    t,coords,factors=algebra([0],N,[3])
    assert len(factors)==1 and factors[0].degree()==32
    G=group(t,coords,factors[0],N)
    assert G==set(product(range(1,8,2),range(8)))
    # A genuinely non-Q base for which all candidates must fix Theta.
    t,coords,factors=algebra([-2,0],4,[3])
    assert len(factors)==1 and factors[0].degree()==16
    assert group(t,coords,factors[0],4)==set(product((1,3),range(4)))
    # Independent full polynomial interpolation on a concrete actual orbit.
    def v2(n):
        return (abs(n)&-abs(n)).bit_length()-1 if n else float('inf')
    rows=[(1,u,v) for u,v in sorted(G)]
    least=min(v2(int(S.det(S.Matrix(m)))) for m in combinations(rows,3))
    assert least==1
    # On the same finite orbit, degree two only needs one more uniform shift.
    rows=[(1,u,v,u*u,u*v,v*v) for u,v in sorted(G)]
    # Triangular Newton simplex and exact divisibility of all columns imply v=6.
    sample=[(1+2*i,j) for i in range(3) for j in range(3-i)]
    det=int(S.det(S.Matrix([(1,u,v,u*u,u*v,v*v) for u,v in sample])))
    assert v2(det)==6
    assert all((u-1)%2==0 and (u-1)*(u-3)%8==0 and (u-1)*v%2==0 and v*(v-1)%2==0 for _,u,v,_,_,_ in rows)
    return len(G1),len(G2),len(G),least,v2(det)


if __name__=='__main__':
    print('two marked 16 branches, true 3 orbit, actual degree-one/two determinant orders:',orbit_controls())
