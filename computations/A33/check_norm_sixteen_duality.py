"""Finite certificate for nine global residual lifts modulo 16 on E_{96/215}."""
from itertools import product
from math import comb

PRIMES = (2, 3, 5, 7, 17, 43)
PLACES = (*PRIMES, "real")
LAMBDA = 1290
COMPLEMENT = 25585
CASES = {
    1: ((-161,1,21), (-185,1,15), (-595,11,-1190), (-731,5,-731)),
    3: ((-10,1,-1190), (-24,1,-714), (-86,3,-86)),
}


def unit_part(n,p):
    exponent = 0
    while n % p == 0:
        exponent += 1
        n //= p
    return exponent,n


def squareclass(n):
    value = -1 if n < 0 else 1
    n = abs(n)
    for p in PRIMES:
        e,n = unit_part(n,p)
        if e % 2:
            value *= p
    assert n == 1
    return value


def hilbert(a,b,p):
    if p == 'real':
        return int(a < 0 and b < 0)
    v,u = unit_part(a,p)
    w,t = unit_part(b,p)
    if p == 2:
        return (((u-1)//2)*((t-1)//2) + v*((t*t-1)//8) + w*((u*u-1)//8)) % 2
    return (v*w*((p-1)//2) + v*(pow(t%p,(p-1)//2,p)!=1)
            + w*(pow(u%p,(p-1)//2,p)!=1)) % 2


def defect(kind,u,v,n,p):
    B = 215*v
    if kind == 1:
        return (hilbert(LAMBDA,n,p),
                hilbert(LAMBDA,u-B,p) ^ hilbert(-B*(u-B),n,p),
                hilbert(-COMPLEMENT,u,p) ^ hilbert(-B*u,n,p),0,0)
    h = 4*u+B
    return (0,0,hilbert(-LAMBDA,u,p) ^ hilbert(B*u,n,p),
            hilbert(COMPLEMENT,h,p) ^ hilbert(B*h,n,p),hilbert(COMPLEMENT,n,p))


def fourth_dual_column(a,b,c,d,k):
    # Coefficient of X^(4-k)Y^k in (dX-cY)^(4-j)(-bX+aY)^j.
    # The denominator det(g)^4 equals one modulo 16.
    result = []
    for j in range(5):
        val = sum(comb(4-j,i)*comb(j,k-i)*d**(4-j-i)*(-c)**i
                  *(-b)**(j-k+i)*a**(k-i) for i in range(k+1)
                  if i <= 4-j and k-i <= j)
        result.append((val - (a*d-b*c)*(j==k)) % 16)
    return tuple(result)


def check_column_formulas():
    checked = 0
    for a,b,c,d in product(range(1,16,2),range(0,16,2),
                           range(0,16,2),range(1,16,2)):
        if b%4 == 0:
            expected = (c//2,(d*d-1)//8,b//4,0,0)
            assert fourth_dual_column(a,b,c,d,1) == tuple(8*(x%2) for x in expected)
            checked += 1
        if c%4 == 0:
            expected = (0,0,c//4,(a*a-1)//8,b//2)
            assert fourth_dual_column(a,b,c,d,3) == tuple(8*(x%2) for x in expected)
            checked += 1
    return checked


def rank_of_squareclasses(numbers):
    basis = {}
    for n in numbers:
        mask = int(n<0) + sum(1 << (j+1) for j,p in enumerate(PRIMES) if n%p == 0)
        while mask:
            i = mask.bit_length()-1
            if i not in basis:
                basis[i]=mask
                break
            mask ^= basis[i]
    return len(basis)


if __name__ == '__main__':
    print("verified matrix identities:",check_column_formulas())
    ranks = []
    for kind,entries in CASES.items():
        field = COMPLEMENT if kind == 1 else LAMBDA
        for u,v,predicted in entries:
            n = u*u-v*v*field
            assert squareclass(n) == predicted
            bits = {p:defect(kind,u,v,n,p) for p in PLACES}
            assert not any(bits[5])
            assert not any(bits[17][i] for i in (0,1,2,4))
            assert not any(bits['real'][i] for i in (1,3))
            pairing = bits[2][1]^bits[3][1]^bits[7][3]^bits[17][3]^bits[43][2]
            assert pairing == 0
            assert all(sum(bits[p][i] for p in PLACES) % 2 == 0 for i in range(5))
            print(kind,u,v,n,predicted,"strict pairing",pairing)
        ranks.append(rank_of_squareclasses([-1]+[z for _,_,z in entries]))
    assert ranks == [5,4]
    print("independent residual dimensions:",ranks)
