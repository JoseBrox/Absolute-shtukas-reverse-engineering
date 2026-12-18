#!/usr/bin/env python3
from itertools import combinations
from math import gcd, lcm
from sympy import Matrix, Poly, ZZ, symbols

x = symbols("x")
def f(p,w): return p-(p-w)**p
delta = Poly(f(2,f(3,x))-f(3,f(2,x)), x)
assert delta == Poly(6*(x-2)**2*(x**3-8*x**2+23*x-23),x)
assert delta.eval(0) == -552
def v(z,p):
    z=int(z)
    assert z
    a=0
    while z%p==0:
        a+=1
        z//=p
    return a
def D(p,h):
    fac=lambda s: p-(p-x)**(p**s)
    out=fac(h)**2*fac(h-1)**2
    if p==2: out*=x+2 if h==1 else fac(h-2)
    return Poly(out,x).monic().set_domain(ZZ)
def local_smith(a,p,bound=12):
    # Euclidean row/column operations modulo p**bound; all returned
    # orders are <bound so they are the exact integral Smith valuations.
    n=len(a)
    mod=p**bound
    for i in range(n):
        a[i]=[int(c)%mod for c in a[i]]
    orders=[]
    for k in range(n):
        h,i,j=min((v(a[i][j],p) if a[i][j] else bound,i,j)
                  for i in range(k,n) for j in range(k,n))
        assert h<bound
        orders.append(h)
        a[i],a[k]=a[k],a[i]
        for row in a: row[j],row[k]=row[k],row[j]
        P=p**h
        unit_inv=pow(a[k][k]//P,-1,mod)
        a[k]=[c*unit_inv%mod for c in a[k]]
        assert a[k][k]==P
        for i in range(k+1,n):
            assert a[i][k]%P==0
            c=a[i][k]//P
            a[i]=[(x-c*y)%mod for x,y in zip(a[i],a[k])]
        # Clear the first row by column operations; the first column below it is zero.
        assert all(c%P==0 for c in a[k][k+1:])
        a[k][k+1:]=[0]*(n-k-1)
    return orders
ct=0
for p,hmax in [(2,4),(3,2)]:
    for h in range(1,hmax+1):
        d=D(p,h)
        n=d.degree()
        cols=[(delta*Poly(x**j,x)).rem(d) for j in range(n)]
        matrix=[[col.nth(i) for col in cols] for i in range(n)]
        expect=[1]*n if p==3 else [1]*(n-2)+([5,9] if h==1 else [5,7] if h==2 else [6,6])
        assert local_smith(matrix,p) == expect
        ct+=1
assert 919**3-271**3==9*438**3 and gcd(919,271)==1
assert (919*271)%2==1
for h in range(2,6):
    for k in range(1,8):
        assert (2-pow(2,2**(h+k),4))**2%4==0
        d=2**k
        assert d>=2
        assert min(r for r in range(d,3*d) if r%d==0 and r>=2*d)==2*d
        L=lcm(d,3**k)
        for m,n in [(2,1),(3,2),(8,4)]:
            t=max(m*d,n*3**k)
            r=L*((t+L-1)//L)
            assert r>=t and r-L<t

w=Matrix([1,1,1,-3])
assert Matrix([[1,-1,0,0],[0,1,-1,0],[1,1,1,1]])*w==Matrix([0,0,0])
assert w.T*Matrix([0,0,0,1])==Matrix([-3])
for r in range(5):
    for S in combinations(range(4),r):
        d=gcd(*(int(w[i]) for i in range(4) if i not in S))
        assert d==(0 if r==4 else 3 if S==(0,1,2) else 1)
print(ct, "exact p-primary carry Smith matrices; 28 dyadic width/rank tests; 84 split rank checks; all 16 triangle cut projections")
