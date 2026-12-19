"""Actual masks, stationary witnesses and monic arithmetic for cut-natural rules."""
from itertools import permutations, product
from math import gcd, comb

ID=tuple(range(4)); V=list(permutations(ID)); R=(5,6,9,10)
E=({6,9},{3,12},{5,10}); M=('01|23','02|13','03|12'); weight=(5,4,4,5)
def comp(p,q):return tuple(p[i] for i in q)
def w(p,a):return sum(((a>>(3-j))&1)<<(3-p[j]) for j in ID)
W={p:tuple(w(p,a) for a in R) for p in V}
def matching(p):return M.index('|'.join(sorted(''.join(map(str,sorted(q))) for q in (p[:2],p[2:]))))
ports={p:{m:E.index({w0 for w0,k in zip(W[p],weight) if k==m}) for m in (4,5)} for p in V}
edges=[]
for p,s in product(V,repeat=2):
    j=matching(p); q=comp(s,p)
    if matching(q)==(j+1)%3 and {w(s,a) for a in E[j]}==E[j]:
        m=next(m for m in ports[p] if ports[p][m]==j)
        assert ports[q][m]==j and ports[p][9-m]!=ports[q][9-m]
        edges.append((p,q,m,any(w(s,a)!=a for a in E[j])))
assert len(edges)==96
for p,i,e in product(V,range(4),range(2)):
    keep=[j for j,a in enumerate(W[p]) if (a>>(3-i))&1==e]
    assert keep==[j for j,a in enumerate(R) if (a>>(3-p.index(i)))&1==e]
    assert len(keep)==2 and {weight[j] for j in keep}=={4,5}
for p,m in product(V,(4,5)):
    assert any((p==a or p==b) and m==k and not r for a,b,k,r in edges)
    assert any((p==a or p==b) and m==k and r for a,b,k,r in edges)
# 0,1,omega,omega+1 have unit pairwise differences.
Phi=(1,-1,0,1,-1,1,0,-1,1)
assert all(sum(c*a**i for i,c in enumerate(Phi))==1 for a in (0,1,-1))
v=lambda d:{(d,0):1+(-1)**d}|{(j,d-j):(-1)**j*comb(d,j) for j in range(1,d)}
assert v(2)=={(2,0):2,(1,1):-2} and v(3)=={(3,0):0,(1,2):-3,(2,1):3}
def mon(k,n):
    q,a=divmod(k,7);return tuple(6**q%n if i==a else 0 for i in range(7))
def mul(x,y,n):
    z=[0]*7
    for i,j in product(range(7),repeat=2):
        q,a=divmod(i+j,7);z[a]=(z[a]+6**q*x[i]*y[j])%n
    return tuple(z)
def add(x,y,n):return tuple((a+b)%n for a,b in zip(x,y))
def sc(c,x,n):return tuple(c*a%n for a in x)
def power(x,d,n):
    z=mon(0,n)
    for _ in range(d):z=mul(z,x,n)
    return z
def steps(k,n):
    D=[n]*7
    for e in range(7):D=[gcd(d,x) for d,x in zip(D,mon(k+e,n))]
    return D
for p,h,m in product((2,3,5,7),range(1,5),(4,5)):
    n=p**h; J=[gcd(n,gcd(2*x,y)) for x,y in zip(steps(2*m,n),steps(m+7,n))]
    for d in range(2,9):
        for (j,k),c in v(d).items():
            assert all((c*x)%y==0 for x,y in zip(steps(m*j+7*k,n),J))
        assert all(x%y==0 for x,y in zip(steps(7*d,n),J))
for p,d in ((2,2),(3,3)):
    for h in range(1,5):
        n=p**h; c=6**max(0,h-2)
        assert all(all((c*a*b)%n==0 for b in steps(4*j+7*k,n)) for (j,k),a in v(d).items())
        assert all((c*b)%n==0 for b in steps(7*d,n))
        y=sc(c,power(mon(4,n),d,n),n)
        assert (any(y),any(mul(mon(1,n),y,n)))==(h>=2,h>=2)
        assert all(not x%(p**(h-1)) for x in y)
        if h>=2:
            x=mon(4,n); B=mon(7,n); z=add(B,sc(-1,x,n),n)
            assert not any(sc(c,add(power(x,d,n),power(z,d,n),n),n))
for h in (3,4,5):
    n=3**h; c=6**(h-3)
    assert all((3*c*b)%n==0 for b in steps(15,n))
    assert all((c*b)%n==0 for b in steps(21,n))
    y=sc(c,power(mon(4,n),3,n),n)
    assert any(x%(3**(h-1)) for x in y)
    assert all(not x%(3**(h-2)) for x in y)
omega=tuple(int(j==1) for j in range(8))
omega7=tuple(int(j==7) for j in range(8))
assert len(Phi)==9 and omega7!=omega  # both already in the monic coefficient basis
print('24 ordered charts, 96 arrows, 192 mask transports; 1344 ideal inclusions and finite nonlinear witnesses.')
