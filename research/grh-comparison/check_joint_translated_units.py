"""Incidence, content and index certificates for the translated unit family."""
from itertools import product
from math import comb, gcd, prod


def odd_multiple(n, d):
    return int(n % d == 0 and n//d % 2 == 1)


def mobius(n):
    value = 1
    prime = 2
    while prime*prime <= n:
        if n % prime == 0:
            n //= prime
            if n % prime == 0:
                return 0
            value = -value
        prime += 1
    return -value if n > 1 else value


def inverse_entry(i, j, s):
    if j % i or (j//i) % 2 == 0:
        return 0
    q = j//i
    factor, total = 1, 0
    while q % factor == 0:
        total -= factor**2 * mobius(q//factor)
        factor *= s
    return total


def columns(m):
    k = 2*m-2
    return [(-1)**(m-j)*j**k*comb(2*m,m+j) for j in range(1,m+1)]


def determinant(mat):
    a = [row[:] for row in mat]
    last, sign = 1, 1
    for j in range(len(a)-1):
        p = next((k for k in range(j,len(a)) if a[k][j]), None)
        if p is None:
            return 0
        if p != j:
            a[p], a[j] = a[j], a[p]
            sign = -sign
        pivot = a[j][j]
        for k in range(j+1,len(a)):
            for h in range(j+1,len(a)):
                v = a[k][h]*pivot-a[k][j]*a[j][h]
                assert v % last == 0
                a[k][h] = v//last
        last = pivot
    return sign*a[-1][-1]


def main():
    for m in range(2,65):
        k, coeff = 2*m-2, columns(m)
        folded = [sum((-1)**(m-t)*comb(2*m-1,t+m-1)*t**k
                      for t in range(1-m,m+1) if abs(t)==j)
                  for j in range(1,m+1)]
        assert coeff == folded and sum(coeff) == 0
        assert gcd(*coeff) == gcd(coeff[-2],coeff[-1]) == m*gcd(2,m)
    counts = 0
    for M, s in product((2,3,5,8,12,24), (5,7,25,35)):
        mat = [[s*s*odd_multiple(j,s*i)-odd_multiple(j,i) for j in range(1,M+1)]
               for i in range(1,M+1)]
        inv = [[inverse_entry(i,j,s) for j in range(1,M+1)] for i in range(1,M+1)]
        for i,j in product(range(M),repeat=2):
            assert sum(mat[i][k]*inv[k][j] for k in range(M)) == (i==j)
            # Direct test on a cyclic group of order 2*s*(i+1), T its unique 2-torsion.
            order = 2*s*(i+1)
            translate = order//2+j+1
            actual = s*s*int(translate%order==0)-int(s*translate%order==0)
            assert mat[i][j] == actual
            assert abs(inv[i][j])* (s*s-1)*(i+1)**2 <= s*s*(j+1)**2
            counts += 1
    indices = []
    for M in range(2,14):
        rows = []
        for m in range(2,M+1):
            t = m*gcd(2,m)
            rows.append([v//t for v in columns(m)]+[0]*(M-m))
        index = prod(m**(2*m-3)//gcd(2,m) for m in range(2,M+1))
        minors = [determinant([r[:j]+r[j+1:] for r in rows]) for j in range(M)]
        assert all(abs(d)==index for d in minors)
        indices.append(index)
    assert indices[:3] == [1,27,13824]
    print(f"63 folded stencils, {counts} incidence/inverse comparisons and all maximal minors through M=13.")
    print("Individually normalized joint indices per label at M=2,3,4:", indices[:3])


if __name__ == "__main__":
    main()
