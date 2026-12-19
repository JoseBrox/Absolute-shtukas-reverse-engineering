"""Mod-4 and linked-sign coequalizer, raw kernels, and depth checks."""
from itertools import product

for q,v in product((2,4),(1,2)):
    d=2+v
    P=list(product(range(q),repeat=d))
    def mul(a,b):
        x,y,z=a[:3];h,i,j=b[:3]
        p=(x*h,x*i+y*h,x*j+z*h)
        if v==2:
            p+=(a[3]*h+x*b[3]+y*j+z*i,)
        return tuple(t%q for t in p)
    def image(a):
        return (a[0],a[1],a[1])+((2*a[2]%q,) if v==2 else ())
    def basis(j):
        return tuple(int(i==j) for i in range(d))
    raw={x for x in P if not any(image(x))}
    expected={x for x in P if not x[0] and not x[1] and (v==1 or 2*x[2]%q==0)}
    assert raw==expected
    C=basis(1)
    all_C={mul(x,C) for x in P}
    for r,t2 in product((1,2,6),range(q)):
        g=(0,(1-2**r)%q,0)+((-2*t2%q,) if v==2 else ())
        assert {mul(x,g) for x in P}==all_C
    assert {x for x in P if image(x) in all_C}=={x for x in P if not x[0] and not x[1]}
    U=tuple(a+b for a,b in zip(C,basis(2)))
    assert len(P)//len({mul(U,x) for x in P})==q*q
linked={(a,b) for a,b in product(range(4),repeat=2) if a%2==b%2}
ann={(a,b) for a,b in linked if 2*a%4==2*b%4==0}
double={(2*a%4,2*b%4) for a,b in linked}
assert len(ann)==4 and len(double)==2 and (0,2) in ann-double

R=list(product(range(4),repeat=2))
def pi(z):
    a,b=z
    return ((-a-b)%4,(a-b)%4)
def power(z,n):
    for _ in range(n):z=pi(z)
    return z
doubles={(2*a%4,2*b%4) for a,b in R}
for n,idx in enumerate((2,4,2,1),start=1):
    ann={z for z in R if power(z,n)==(0,0)}
    assert len(ann & doubles)==idx*len({(2*a%4,2*b%4) for a,b in ann})
print("Exact signed raw kernels, equivariance ideal, linked sign and geometric depth controls.")
