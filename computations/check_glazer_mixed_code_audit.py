"""Exact mixed-prime Kummer orbit checks, including hidden Smith axes and a cubic code."""
from itertools import product
from math import gcd, factorial, prod
from sympy import Matrix, Poly, Symbol, ZZ, cyclotomic_poly
from sympy.matrices.normalforms import smith_normal_form

def image(N,A,conds=()):
    return {tuple((u*A[0][j]+v*A[1][j])%N for j in range(2))
            for u,v in product(range(N),repeat=2)
            if all((c[0]*u+c[1]*v-s)%2==0 for c,s in conds)}

def projected():
    N=12
    erased=((1,0),(1,4));visible=((0,4),(1,4))
    for e in [0,1]:
        a=image(N,erased); b=image(N,erased,(((0,1),e),))
        assert a==b and len(a)==36
        a=image(N,visible); b=image(N,visible,(((0,1),e),))
        assert b=={(v1,v2) for v1,v2 in a if v1%2==e}
        assert len(a)==2*len(b)
    # Neither code row by itself is visible, but their sum is visible.
    N=60
    f=((1,0),(-1,4))
    a=image(N,f)
    for e1,e2 in product(range(2),repeat=2):
        rows=(((1,0),e1),((0,1),e2))
        assert image(N,f,rows[:1])==image(N,f,rows[1:])==a
        b=image(N,f,rows)
        assert b=={(u,v) for u,v in a if u%2==(e1^e2)} and len(b)*2==len(a)
    print('Exact N=12 and N=60 projected fibre checks: erased, visible, and visible only after combining equations.')

def cubic():
    x=Symbol('x'); poly=lambda f:Poly(f,x,domain=ZZ)
    P=poly(cyclotomic_poly(21,x))
    pow3={pow(3,j,7):j%3 for j in range(6)}
    t=poly(sum(x**(7*pow3[a]+3*a) for a in range(1,7))).rem(P)
    J=poly(2+3*x**14)
    assert (t**3-7*J).rem(P).is_zero
    assert (J*poly(2+3*x**7)-7).rem(P).is_zero
    for b in range(21):
        if gcd(b,21)!=1 or b%3!=1:continue
        tr=poly(t.as_expr().subs(x,x**b)).rem(P)
        assert (tr-t*poly(x**((-7*pow3[b%7])%21))).rem(P).is_zero
    print('Exact cubic Gauss sum, Jacobi norm, and all 6 cyclotomic eigencharacters checked in Z[x]/Φ₂₁.')


def vp(k,p):
    o=0
    while k%p==0:
        assert k
        k//=p;o+=1
    return o

def newton_cases():
    count=0
    for p,d,es,a in product((2,3,5,7),(2,3,4),((),(0,),(1,),(0,2)),(0,1,2)):
        I=sorted((v for v in product(range(d+1),repeat=len(es)+1) if sum(v)<=d),key=lambda z:(sum(z),z))
        def unit_node(k):
            if a:return 1+p**a*k
            q,r=divmod(k,p-1)
            return 1+r+p*q
        X=[(unit_node(v[0]),*(p**e*r for e,r in zip(es,v[1:]))) for v in I]
        A=Matrix([[prod(x**j for x,j in zip(x_row,c)) for c in I] for x_row in X])
        SN=smith_normal_form(A,domain=ZZ)
        data=[vp(abs(int(SN[i,i])),p) for i in range(len(I))]
        answer=[]
        for v in I:
            q=v[0]//(p-1)
            c=a*v[0]+vp(factorial(v[0]),p) if a else q+vp(factorial(q),p)
            answer.append(c+sum(e*r+vp(factorial(r),p) for e,r in zip(es,v[1:])))
        assert data==sorted(answer),(p,d,es,a)
        count+=1
    print(count,'exact integer Smith controls for full-unit and fixed-cyclotomic-base simplex grids.')

if __name__=='__main__':
    projected();cubic();newton_cases()
