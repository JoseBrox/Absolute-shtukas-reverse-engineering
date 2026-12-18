"""Exact controls for joint root refinement and genuine Beal successor profiles."""
from fractions import Fraction
from itertools import product
from math import gcd

import sympy as S

T,W=S.symbols("T W")


def vp(n,p):
    if not n:
        return float("inf")
    n=Fraction(n)
    a,b=n.numerator,n.denominator
    v=0
    while a%p==0:
        a//=p; v+=1
    while b%p==0:
        b//=p; v-=1
    return v


def crt_matrix(factors):
    degrees=[S.degree(f,T) for f in factors]
    n=sum(degrees)
    columns=[]
    for j in range(n):
        data=[]
        for f,d in zip(factors,degrees):
            r=S.Poly(S.rem(T**j,f,T),T)
            data.extend(r.nth(k) for k in range(d))
        columns.append(data)
    return S.Matrix(n,n,lambda i,j:columns[j][i])


def profile(p,e,h,ns):
    ds=[e*p**(h-j) for j in range(h+1)]
    g=[p-T**d for d in ds]
    fs=[f**n for f,n in zip(g,ns) if n]
    m=crt_matrix(fs)
    assert m.rows==sum(d*n for d,n in zip(ds,ns))
    length=sum(ns[i]*ns[j]*ds[j] for i in range(h+1) for j in range(i+1,h+1))
    assert vp(m.det(),p)==length
    for i,j in product(range(h+1),repeat=2):
        if i<j:
            assert vp(int(S.resultant(g[i],g[j],T)),p)==ds[j]
    return m.rows,length


def check_profiles():
    controls=[(2,1,0,(1,)),(2,1,1,(2,2)),(3,1,1,(2,2)),
              (2,1,2,(2,1,1)),(3,1,2,(1,0,1)),(3,1,2,(0,2,1)),
              (2,3,1,(1,1)),(3,2,1,(1,2)),(5,1,1,(2,1)),(5,1,2,(1,1,1)),
              (2,1,3,(1,1,1,1)),(3,1,1,(3,3)),(3,2,2,(1,1,0))]
    outputs=[profile(*args) for args in controls]
    assert outputs[1:4]==[(6,4),(8,4),(11,7)]
    return len(controls)


def check_component_conductors():
    tests=0
    for p,e,h,ns in [(2,1,1,(2,2)),(3,1,1,(2,2)),(2,1,2,(2,1,1)),(3,2,1,(1,1))]:
        fs=[(p-T**(e*p**(h-j)))**n for j,n in enumerate(ns)]
        M=crt_matrix(fs)
        for j,n in enumerate(ns):
            other=S.prod(f for i,f in enumerate(fs) if i!=j)
            d=S.degree(fs[j],T)
            base=sum(S.degree(x,T) for x in fs[:j])
            C=S.zeros(d)
            for k in range(d):
                poly=S.Poly(S.rem(other*T**k,fs[j],T),T)
                # The polynomial interpolant really has one marked component.
                v=S.zeros(M.rows,1)
                for t in range(d):
                    v[base+t]=poly.nth(t)
                    C[t,k]=poly.nth(t)
                lift=M.inv()*v
                assert all(x.is_Integer for x in lift)
            val=sum(n*ns[i]*e*p**(h-max(i,j)) for i in range(h+1) if i!=j)
            assert vp(C.det(),p)==val
            tests+=1
    return tests


def check_refinement():
    tests=0
    for p,e,h in [(2,1,0),(2,1,1),(3,1,1),(2,3,1),(3,2,2),(5,1,2)]:
        assert gcd(p,e)==1
        ns=[1+(j%2) for j in range(h+1)]
        A=S.prod((p-T**(e*p**(h-j)))**n for j,n in enumerate(ns))
        B=S.prod((p-W**(e*p**(h+1-j)))**n for j,n in enumerate(ns))
        assert S.expand(A.subs(T,W**p)-B)==0
        assert S.degree(B,W)==p*S.degree(A,T)
        scale=0
        # Evaluate only in p-adic order: p - p^(p^(h+1-j)) has valuation 1.
        for j,n in enumerate(ns):
            if p**(h+1-j)<1000:
                assert vp(p-p**(p**(h+1-j)),p)==1
            scale+=n
        assert scale==sum(ns)
        tests+=1
    return tests


def check_penultimate():
    for p in (2,3,5,7):
        E1,E2=p-p**p,p-p**(p*p)
        # Native D(2,1,1) if p=2, algebraic control for others.
        fs=[(p-(p-T)**p)**2,T,T-E1]
        M=crt_matrix(fs)
        assert M.rows==2*p+2 and vp(M.det(),p)==5
        both=crt_matrix([(p-(p-T)**p)**2,T*T,T-E1])
        assert both.rows==2*p+3 and vp(both.det(),p)==8
        # Exact old rational image in the true retained upper basis.
        A=S.Matrix([[1,E1,E1*E1,0],
                    [0,(E2-E1)//E1,(E2*E2-E1*E1)//E1,E2*E2]])
        # Use exact fractions, as E1 is not required to divide each entry integrally over Z.
        A[1,1]=S.Rational(E2-E1,E1)
        A[1,2]=S.Rational(E2*E2-E1*E1,E1)
        idx=min(vp(a,p) for a in A[1,:])
        assert idx==min(p-1,2)
        if p==2:
            assert M.rows==6 and idx==1
    return 4


if __name__=="__main__":
    print(f"{check_profiles()} exact joint profiles with CRT/resultant lengths")
    print(f"{check_component_conductors()} exact component-conductor images")
    print(f"{check_refinement()} root refinements; {check_penultimate()} exact penultimate/last scalar profiles")
