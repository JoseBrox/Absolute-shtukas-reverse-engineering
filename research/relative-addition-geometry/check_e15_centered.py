"""Exact coefficient, frequency-alias, and worst-case tail checks for RA127."""
from fractions import Fraction
from math import floor
from sympy import Matrix


def sigma5(n):
    return sum(k**5 for k in range(1,n+1) if n%k == 0)


def row(n):
    if n%2:
        return [Fraction(sigma5(n),n),0,0]
    j=n//2
    odd=j
    while odd%2==0:
        odd//=2
    z=Fraction((j//odd)**5*sigma5(odd),j)
    eta=Fraction(sigma5(j),j)
    return [0,z,eta-z]


main=Matrix([row(r) for r in (1,2,4)])
assert main == Matrix([[1,0,0],[0,1,0],[0,16,Fraction(1,2)]])
assert main.det() == Fraction(1,2)
assert max(sum(abs(x) for x in main.inv().row(i)) for i in range(3)) == 34
for n in range(1,600):
    assert max(map(abs,row(n))) <= 4*n**4
for p in (101,103,127,199,211,509):
    ell=p//3
    for r in (1,2,4):
        assert min([r+ell,p-r-ell,p-r])-r >= ell-8
        target={r:1}
        for n in range(1,p-r):
            w=int(n%p in (r,p-r))-int(n%p in (r+ell,p-r-ell))
            if n<ell-4:
                assert w==target.get(n,0)
        N=p*p
        assert Fraction(N-8,N) >= Fraction(9,10)
    # e^(-pi Y)<1/20 for Y>=1. Worst horizontal scale uses P<=3ell+2.
    hor = 32*Fraction((3*ell+2)**4,20**(ell-8))
    # For Y>=20 log P: exp(-.9*pi*Y) < P^-54.
    trans = 8*Fraction(p**8*16,p**54-16)
    assert max(hor,trans)<Fraction(1,1000)
# The grouped bound decreases for each subsequent ell>=33.
assert Fraction(3*34+2,3*33+2)**4<20
print("Triangular determinant 1/2, inverse infinity norm 34;"
      " verified 599 harmonic coefficients and 6 phase cycles with rational tail bounds.")
