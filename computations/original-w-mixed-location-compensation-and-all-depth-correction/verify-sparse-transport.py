from fractions import Fraction as F
from itertools import product

B, A, C, D = (1, 2, 0), (1, 1, 1), (1, 0, 3), (1, 0, 0)

def add(*xs):
    return tuple(map(sum, zip(*xs)))

def mul(n, x):
    return tuple(n*a for a in x)

def tensor(*xs):
    out = (1,)
    for x in xs:
        out = tuple(a*b for a in out for b in x)
    return out

def wedge(x, y):
    return add(tensor(x, y), mul(-1, tensor(y, x)))

assert D == add(mul(-3, B), mul(6, A), mul(-2, C))
assert (
    B[0]*(A[1]*C[2]-C[1]*A[2])
    - A[0]*(B[1]*C[2]-C[1]*B[2])
    + C[0]*(B[1]*A[2]-A[1]*B[2])
) == -1
assert tensor(D, wedge(C, A)) == add(
    mul(-3, tensor(B, wedge(C, A))),
    mul(-1, tensor(A, add(wedge(D, C), mul(3, wedge(B, C))))),
    tensor(C, add(wedge(D, A), mul(3, wedge(B, A)))),
)
print("literal W all-row wedge: exact over Z")

# Ordered coordinates x, X, a, u, t.
act2, fill2 = (2, 0, 1, 1, 0), (0, -2, -1, -1, 0)
act3, fill3 = (2, 0, 1, 0, 1), (0, -2, -1, 0, -1)
assert add(act2, fill2) == add(act3, fill3) == (2, -2, 0, 0, 0)
assert 2*(F(95, 100)-F(93, 100)) == F(4, 100)
assert F(4, 100) > 4*F(1, 48000*100000*100)
assert F(79, 1000)-F(1, 48000*100000*100) > 0
assert sorted((1, 2, 3)) == sorted((2, 1, 3)) == sorted((3, 2, 1))
print("branch gains: exact shared 2(x-X) and unchanged pair multiset")

for m in range(3, 7):
    for anchor in range(m):
        for k in range(m):
            if k == anchor:
                continue
            z = tuple(int(j == k)-int(j == anchor) for j in range(m))
            f = {
                (j, l): z[j] if l == anchor else -z[l] if j == anchor else 0
                for j in range(m) for l in range(m) if j != l
            }
            assert tuple(sum(f[j, l] for l in range(m) if j != l) for j in range(m)) == z
            assert all(f[j, l] == -f[l, j] for j, l in f)
            assert sum(v != 0 for v in f.values()) <= 2*(m-1)

            def word(active, **kw):
                ins = {int(j[1:]): v for j, v in kw.items()}
                return tensor(active, *(ins.get(j, A) for j in range(m)))

            terms = []
            target = []
            for j in range(m):
                terms.extend((
                    mul(-3*z[j], word(B, **{f"j{j}": C})),
                    mul(z[j], word(C, **{f"j{j}": D})),
                    mul(3*z[j], word(C, **{f"j{j}": B})),
                ))
                target.append(mul(z[j], word(D, **{f"j{j}": C})))
            for (j, l), value in f.items():
                if value:
                    terms.extend((
                        mul(value, word(A, **{f"j{j}": C, f"j{l}": D})),
                        mul(3*value, word(A, **{f"j{j}": C, f"j{l}": B})),
                    ))
            assert add(*terms) == add(*target)
            assert sum(F(z[k]-z[l], m) for l in range(m) if k != l) == z[k]
    z = (1, 0, -1)+(0,)*(m-3)
    assert F(z[0]-z[1], m).denominator == m
print("sparse original-word transport and equivariant denominators: exact")

for p in (2, 3, 5, 7):
    for q in (p, p*p):
        for m in (2, 3):
            # Directly enumerate one actual marked coefficient per position.
            image = {(6*sum(x)) % q for x in product(range(q), repeat=m)}
            ker = sum((6*sum(x)) % q == 0 for x in product(range(q), repeat=m))
            vp = int(6 % p == 0)
            h = 1 if q == p else 2
            assert len(image) == p**max(h-vp, 0)
            assert ker*len(image) == q**m
print("selected sum quotient: exact all 16 small prime-depth/location checks")
