"""Exact squareclass and eigenquadratic Frobenius checks on the CB72 fiber."""
from itertools import product
from math import comb, isqrt

LAM, MU = 1290, 25585
UNITS = (-1, 2, 3, 5, 7, 17, 43)
NORMS = (-1190, -34, -714, -510)
TORSION = ((MU, 1, 1, 1, 1), (-1, 1, LAM, 1, -LAM*MU),
           (LAM, MU, LAM, MU, 1), (1, -1, 1, MU, -LAM*MU),
           (1, LAM, 1, 1, 1))
SURVIVOR = (1, 714, 1, MU, 1)


def unit(n, p):
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v, n


def local(n, p):
    if p == 'real':
        return (n < 0,)
    v, u = unit(n, p)
    if p == 2:
        return v % 2, u % 8
    return v % 2, pow(u % p, (p-1)//2, p)


def check():
    for p, j in [(2,4), (3,4), (5,3), (7,2), (17,2), (43,3), ('real',None)]:
        row = TORSION[j] if j is not None else (1,)*5
        assert [local(d,p) for d in row] == [local(d,p) for d in SURVIVOR]
    rows = []
    for p in (127,383,2111,863):
        assert not any(p % d == 0 for d in range(2, isqrt(p)+1))
        bit = lambda d: int(local(d,p)[1] == p-1)
        assert p%32 == 31
        digit = lambda a,b,D: bit(D) ^ ((1^bit(MU))*bit(a)) ^ ((1^bit(LAM))*bit(b))
        residuals = ((1,-1190),(-34,1),(1,-714),(-510,1))
        rows.append(tuple(digit(a,b,D) for (a,b),D in zip(residuals,NORMS)))
        for r in TORSION:
            assert digit(r[0],r[1], r[2]*r[3]*r[4]) == 0
        assert digit(1,714,MU) == int(p!=863)
    assert rows == [(1,1,1,1), (0,1,1,0), (1,0,1,0), (1,0,0,0)]
    assert [r for r in product((0,1),repeat=4)
            if all(sum(x*y for x,y in zip(r,s))%2 == 0 for s in rows)] == [
                (0,0,0,0)]
    count = 0
    for A,B,C,D in product(range(4),repeat=4):
        a,b,c,d=1+2*A,2*B,2*C,1+2*D
        u,v,w=b//2,(d-a)//2,-c//2
        if not v%2: continue
        det=a*d-b*c
        assert (u*a*a+v*a*b+w*b*b, 2*u*a*c+v*(a*d+b*c)+2*w*b*d,
                u*c*c+v*c*d+w*d*d) == (det*u,det*v,det*w)
        coefficients=(u*u,2*u*v,v*v+2*u*w,2*v*w,w*w)
        for x0,x1,x2,x3,x4 in product((0,4),range(2),(0,2,4,6),range(2),(0,4)):
            z=(x0,x1,x2,x3,x4)
            K=sum(comb(4,j)*x for j,x in enumerate(z))
            assert K%4 == 0
            assert (sum(i*j for i,j in zip(coefficients,z))
                    -2*((x0+x4+K)//4 + (1+u)*x1 + (1+w)*x3))%4 == 0
            count+=1
    print(f"Seven places, four independent Frobenius rows, {count} mixed-digit comparisons verified.")


if __name__ == '__main__':
    check()
