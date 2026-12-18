"""Independent integer control of the simplex determinant."""
from itertools import product
from math import factorial, prod

def determinant(rows):
    a = [row[:] for row in rows]
    n = len(a)
    sign, prev = 1, 1
    for k in range(n - 1):
        pivot = next((i for i in range(k, n) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        p = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                val = p*a[i][j]-a[i][k]*a[k][j]
                a[i][j], rem = divmod(val, prev)
                assert rem == 0
            a[i][k] = 0
        prev = p
    return sign * a[-1][-1]

def check(b, shifts, expected, valuation):
    chars = (1, 3, 5, 7)
    d, s = 3, 2
    index = [(j, beta) for j in range(d + 1)
             for beta in sorted((x for x in product(range(d - j + 1), repeat=s)
                                 if sum(x) <= d - j), key=lambda x: (sum(x), x))]
    rows = [(chars[j], tuple(a + (1 << b)*v for a, v in zip(shifts[j], beta)))
            for j, beta in index]
    ev = [[u**j * prod(x**k for x, k in zip(v, beta)) for j, beta in index]
          for u, v in rows]
    diagonal = prod(prod(chars[j] - chars[m] for m in range(j)) *
                    (1 << (b * sum(beta))) * prod(factorial(k) for k in beta)
                    for j, beta in index)
    found = abs(determinant(ev))
    assert len(index) == 20 and found == abs(diagonal) == expected
    assert (found & -found).bit_length()-1 == valuation
    print(f"b={b}: determinant {found}, v2={valuation}")

if __name__ == "__main__":
    check(0, [(0, 0)]*4, 3623878656, 27)
    check(2, [(1, 6), (10, 3), (5, 7), (4, 2)], 4178047632588158427784544256, 87)
