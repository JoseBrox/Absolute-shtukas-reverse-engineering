"""Exact fixture and exponent controls for the joint-overflow comparison."""
from math import isqrt, prod
from fractions import Fraction


def norm(z):
    x,y=z
    return x*x-2*y*y


def divide(z,g):
    x,y=z
    a,b=g
    d=norm(g)
    n,m=x*a-2*y*b,y*a-x*b
    if n%d==0 and m%d==0:
        return n//d,m//d
    return None


def order(z,g):
    count=0
    while (q:=divide(z,g)) is not None:
        z=q
        count+=1
    return count


def prime(n):
    return n==2 or n>2 and n%2==1 and all(n%d for d in range(3,isqrt(n)+1,2))


u=(8545052106297582,6042264289955411)
a,b=u
factors=(u,(a+1,b),(2*a+1,2*b))
flist=[[2,17,17,223,809,5279,15473],
       [23,23,48407393979743],
       [31,31,17351,25577,160031]]
chosen=[(5,2),(5,1),(7,3)]
assert all(Fraction(a)-r>0 for r in (Fraction(1,4),Fraction(1,2)))
assert (a-Fraction(1,4))**2>2*b*b>(a-Fraction(1,2))**2
assert (a%2,b%2)==(0,1)
for i,(factor,g,fl) in enumerate(zip(factors,chosen,flist)):
    assert all(prime(q) for q in set(fl))
    assert norm(factor)==prod(fl) and norm(g)==(17,23,31)[i]
    assert order(factor,g)==2 and order(factor,(g[0],-g[1]))==0
    assert all(order(other,g)==0 for j,other in enumerate(factors) if i!=j)
    assert len(set(fl[2+(i==0):]))==len(fl[2+(i==0):])
D_norm=prod(map(norm,factors))
uncapped=2**2*D_norm**2
clip_radicand=uncapped//(2*prod(map(norm,chosen)))
assert clip_radicand*2*17*23*31==uncapped

a=Fraction(1,5)
assert 3*a==(1+a)/2 and 3-3*a==Fraction(12,5) and 4-(3-3*a)==Fraction(8,5)
for gamma in (Fraction(-1),Fraction(0),Fraction(1,3),Fraction(39,100)):
    assert 3*gamma-gamma/2-1<0
assert 3*Fraction(2,5)-Fraction(2,5)/2-1==0
print("Three exact split ideal orders, prime factorizations, and moving cap exponents.")
