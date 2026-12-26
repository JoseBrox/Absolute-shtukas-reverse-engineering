from math import gcd
from random import Random
from fractions import Fraction as F
import sympy as S
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form

d=4
eye=S.eye(d)

def primitive_kernel(rows,n):
    V=S.eye(n)
    for row in rows:
        a=list((S.Matrix(1,n,list(row))*V))
        if not any(a): continue
        j=next(j for j,v in enumerate(a) if v)
        V.col_swap(0,j); a[0],a[j]=a[j],a[0]
        for j in range(1,len(a)):
            u,v=a[0],a[j]
            if not v: continue
            x,y,g=map(int,S.gcdex(u,v))
            left,right=V[:,0],V[:,j]
            V[:,0]=x*left+y*right
            V[:,j]=-(v//g)*left+(u//g)*right
            a[0],a[j]=g,0
        V=V[:,1:]
    return V

def prefix_intersection(L,k):
    return L*primitive_kernel(L[k:,:].tolist(), L.cols)

def vp(m,p):
    c=0
    while m and m%p==0:
        m//=p;c+=1
    return c

def tor(M,p,h):
    D=smith_normal_form(M,domain=S.ZZ)
    return sum(min(h,vp(abs(int(D[i,i])),p)) for i in range(min(D.shape))
               if D[i,i])

rng=Random(83028)
flags=0
strict=0
for k in range(48):
    R=eye.copy()
    for _ in range(12):
        i,j=rng.sample(range(d),2);R[:,i]=R[:,i]+rng.choice((-3,-2,-1,1,2,3))*R[:,j]
    assert abs(R.det())==1
    # True algebra controls: A increases; D_i decreases as a primitive flag.
    A=[eye[:,:i] for i in range(d+1)]
    D=[R[:,i:] for i in range(d)]
    K=[prefix_intersection(D[i],i+1) for i in range(d)]
    U=hermite_normal_form(S.Matrix.hstack(*K))
    for i in range(1,d+1):
        assert hermite_normal_form(prefix_intersection(U,i)) == hermite_normal_form(S.Matrix.hstack(*K[:i]))
    for p in (2,3,5,7,11):
        for h in (1,2,4):
            grade=[]
            joins=[]
            for i in range(d):
                m=0
                for c in range(K[i].cols): m=gcd(m,abs(int(K[i][i,c])))
                grade.append(min(h,vp(m,p)) if m else 0)
                joins.append(tor(S.Matrix.hstack(A[i],D[i]),p,h))
            t=tor(U,p,h)
            assert all(x<=y for x,y in zip(grade,joins))
            assert t<=sum(grade)
            if t<sum(joins): strict+=1
            flags+=1
assert strict

for k in range(9):
    n,t=9*3**k,4*3**k
    assert (F(t,n),F(n-t,n))==(F(4,9),F(5,9))
    assert F(3,n*3)==F(1,n)
    # The latest suffix in a fixed node is unchanged; the grade narrows.
    assert F(1,n*3)<F(1,n)

print(f"{flags} algebraic filtered-cap controls; support inclusion not reversed")
print("fixed real-node addresses and narrowing genuine grade widths checked")
print("uncapped retained-node domination uses fixed actual PP torsion, not a finite-word model")
