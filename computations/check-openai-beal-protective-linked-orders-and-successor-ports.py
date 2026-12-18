"""Exact controls for protective port and scalar extension calculations."""
from fractions import Fraction
from itertools import product
from math import comb, gcd

import sympy as S
from sympy.matrices.normalforms import smith_normal_form


def vp(n,p):
    if not n:
        return float("inf")
    n=Fraction(n)
    v=0
    d=n.denominator
    a=n.numerator
    while a%p==0:
        v+=1; a//=p
    while d%p==0:
        v-=1; d//=p
    return v


def rem_power(poly,j,relation,var):
    return S.Poly(S.rem(poly**j,relation,var),var)


def modrank(rows,p):
    a=[[int(x)%p for x in row] for row in rows]
    if not a:
        return 0
    r=0
    for col in range(len(a[0])):
        j=next((j for j in range(r,len(a)) if a[j][col]),None)
        if j is None:
            continue
        a[r],a[j]=a[j],a[r]
        s=pow(a[r][col],-1,p)
        a[r]=[s*t%p for t in a[r]]
        for k in range(r+1,len(a)):
            b=a[k][col]
            if b:
                a[k]=[(x-b*y)%p for x,y in zip(a[k],a[r])]
        r+=1
    return r


def local_smith_vals(A,p):
    # Ignore factors prime to p, after clearing denominators by a p-unit.
    l=S.ilcm(*(int(x.q) for x in A))
    assert vp(l,p)==0
    B=smith_normal_form((l*A).applyfunc(int),domain=S.ZZ)
    return [vp(B[i,i],p) for i in range(min(B.shape))]


def check_module_budgets():
    Y=S.symbols("Y")
    count=0
    for p,u in product((2,3,5,7),range(1,12)):
        E=p-p**p
        f=p-(p-Y)**p
        mono=[rem_power(f-E,j,Y**u,Y) for j in range(u)]
        assert modrank([[a.nth(i) for i in range(u)] for a in mono],p)==(u+p-1)//p
        for d in range(0,7):
            J=[rem_power(f,j,Y**u,Y) for j in range(d)]
            K=[S.Poly(S.rem(f**d*Y**i,Y**u,Y),Y) for i in range(u)]
            A=S.Matrix([[a.nth(i) for a in J+K] for i in range(u)])
            w=min(p*d,u)
            assert u-modrank(A.tolist(),p)==w-(w+p-1)//p
            if u==2 and d:
                assert local_smith_vals(A,p)==[0,min(d,p)]
            count+=1
    return count


def multiply_repaired(a,b):
    # Lower grade-one coefficient split into 1 and tau components (tau^2 never appears).
    return S.Matrix([a[0]*b[0], a[0]*b[1]+a[1]*b[0],
                     a[0]*b[2]+a[2]*b[0],
                     a[3]*b[3], a[3]*b[4]+a[4]*b[3]])


def check_actual_successor():
    for p in (2,3):
        E=p-p**p
        L=S.Matrix([[1,0,0,0,0],[0,1,0,0,0],[0,0,0,0,1],
                    [1,E,E**2,0,0],[0,p**p,2*E*p**p,E**2,E]])
        for i,j in product(range(5),repeat=2):
            x=L.inv()*multiply_repaired(L[:,i],L[:,j])
            assert all(vp(a,p)>=0 for a in x)
        retained=S.Matrix([[1,0,0],[1,E,0],[0,p**p,E]])
        projection=L[[0,3,4],:]
        assert local_smith_vals(retained.inv()*projection[:,:4],p)==[0,0,1]
        assert local_smith_vals(retained.inv()*projection,p)==[0,0,0]
        assert projection[:,4]==S.Matrix([0,0,E])
    return 2


def check_combined():
    count=0
    for p,k,e in product((2,3),range(7),range(1,5)):
        m,n=p**k,p**(p*e)
        A=S.diag(1,1,1,m)
        B=S.diag(1,1,1,n)
        T=S.kronecker_product(A,B)
        orders=sorted(vp(T[j,j],p) for j in range(16))
        assert orders==sorted([0]*9+[k]*3+[p*e]*3+[k+p*e])
        assert len([v for v in orders if v])==(7 if k else 4)
        count+=1
    X,C,B=S.symbols("t C B",nonzero=True)
    for j in range(1,4):
        assert S.expand((C*X**j+B*X**(j-4))*X**(4-j))==C*X**4+B
    return count


def check_tame_indices():
    U=S.symbols("U")
    count=0
    for p,e,u in product((2,3,5,7),range(1,8),range(1,5)):
        if gcd(p,e)!=1:
            continue
        n=e*u
        relation=(p-U**e)**u
        columns=[rem_power(U**p,j,relation,U) for j in range(n)]
        M=S.Matrix([[a.nth(i) for a in columns] for i in range(n)])
        exponent=u*(p-1)*(e-1)//2+e*p*u*(u-1)//2
        assert abs(M.det())==p**exponent
        assert modrank(M.tolist(),p)==(n+p-1)//p
        # Residues left after quotienting correction coordinates by U^p and 1.
        assert len([j for j in range(n) if 0<j<p])==min(n,p)-1
        count+=1
    return count


if __name__ == "__main__":
    print(f"{check_module_budgets()} rational module/restriction budgets; {check_actual_successor()} exact rank-five successor repairs")
    print(f"{check_combined()} combined Smith models, primitive quartic chart transitions")
    print(f"{check_tame_indices()} pure tame monogenic index and additive-port controls")
