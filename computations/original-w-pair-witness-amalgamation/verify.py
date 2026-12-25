#!/usr/bin/env python3
"""Directed exact constants, literal tuples, and stacked signed compiler.
No lattice fixture is used to infer native EX rank or positivity."""
from fractions import Fraction as F
from itertools import product

sigma=F(1);r=sigma/192000000;kappa=F(1,16);beta=F(9,10**13)
w=r/(8*sigma);C=(beta/20480000)*w*w
clip=(F(7,8)-F(1,500)-F(1,250)-F(1,16))*C
assert clip==F(1613,2000)*C>F(3,4)*C
for a,t in product((F(42,100),F(44,100)),(F(95,100),F(98,100))):
    t0=t-F(1,96000)
    leftI,rightI=-t0+11*r/16,-t0+13*r/16
    leftJ,rightJ=-a-r/8,-a+r/8
    assert -1<leftI<rightI<1 and -1<leftJ<rightJ<1
    assert rightI-leftI==w and rightJ-leftJ==2*w
    assert F(49,100)<leftJ-leftI<F(60,100)
lam=C/400; om=C/500; eta=min(lam/32,om/100)
assert lam<min(r/128,C/200) and om<min(r/8,C/200) and eta<lam/16
cnt=0
for n in range(9,181):
    for t in range(1,(n+1)//2):
        a,b=om*t/n,om*(n-t)/n
        assert 0<a<om/2<b<om
        # The two fixed monitored early collars are half the total drift.
        for theta in (-eta/8,eta/8):
            left=-3*r/2-theta;right=3*r/2+om+theta
            assert left<left+a<left+om/2< -r/8
            assert r/8<right-om/2<right-om+b<right
            assert -r+kappa*om+theta< -13*r/16
            assert -11*r/16<r-kappa*om-theta
            assert -lam< -lam/2+theta<lam/2-theta<lam
            assert om+2*theta<2*r
            cnt+=1
print("Exact EH gap/width and budget checks; original endpoint/collar instances:",cnt)
def lin(*xs):return tuple(sum(y)for y in zip(*xs))
def mul(c,v):return tuple(c*x for x in v)
e=[tuple(int(i==j)for j in range(5))for i in range(5)]
u,x,v,p,w=e;z=lin(u,x,v)
M=((1,1,1,0,1,0),(2,0,1,1,0,0),(0,0,1,0,3,1))
def rows(vals):
    return tuple(lin(*(mul(c,val)for c,val in zip(m,vals)))for m in M)
regular=(mul(-3,u),v,mul(6,u),p,lin(mul(-1,z),mul(-2,u)),lin(mul(3,z),w))
assert rows(regular)==(mul(-1,x),p,w)
leaf=(mul(3,u),lin(u,mul(-1,x)),mul(-6,u),p,mul(2,u),w)
assert rows(leaf)==(mul(-1,x),p,w)
assert lin(regular[-1],mul(-1,leaf[-1]))==mul(3,z)
print("Actual claimed literal regular and empty-head leaf signed rows checked.")
def det(A):
    a=[row[:]for row in A]; d=1;s=1
    for j in range(len(a)-1):
        sq=next(i for i in range(j,len(a))if a[i][j])
        if sq!=j:a[j],a[sq]=a[sq],a[j];s=-s
        piv=a[j][j]
        for k in range(j+1,len(a)):
            for l in range(j+1,len(a)):
                q,r=divmod(a[k][l]*piv-a[k][j]*a[j][l],d);assert r==0
                a[k][l]=q
            a[k][j]=0
        d=piv
    return s*a[-1][-1]
for g in range(13):
    B=[list(row)+[0]*(6*g)for row in M]
    for i,k in product(range(6),range(g)):
        row=[0]*(6+6*g)
        row[i]=1;row[6+i*g+k]=-1
        B.append(row)
    A=[[int(i==j)+sum(a*b for a,b in zip(u,v))for j,v in enumerate(B)]for i,u in enumerate(B)]
    t=F(2,g+2)
    need=(F(2)**(g-1)*(g+2))**6*(1+21*t+108*t*t+89*t**3)
    assert det(A)==need
print("Exact held-guard stacked Gram determinants:",g+1)
print("Replay checks constants and coefficients; original all-prime loss is a native rank theorem, not simulated torsion.")
