from itertools import product

e1, e2, e3 = (1, 0, 0), (0, 1, 0), (0, 0, 1)
B, C = (1, 2, 0), (1, 0, 3)

def tensor(x, y):
    return tuple(a*b for a, b in product(x, y))

def add(*xs):
    return tuple(map(sum, zip(*xs)))

def mul(n, x):
    return tuple(n*a for a in x)

I, J2, J3 = tensor(e1, C), tensor(B, C), tensor(C, e1)
V2 = tensor(e2, C)
V3 = add(tensor(e3, e1), mul(-1, tensor(e1, e3)))
assert add(J2, mul(-1, I)) == mul(2, V2)
assert add(J3, mul(-1, I)) == mul(3, V3)
Jstar = add(mul(3, J2), mul(-2, J3))
Xi = add(V2, mul(-1, V3))
assert add(Jstar, mul(-1, I)) == mul(6, Xi)
R = tensor((-2, 1, 1), e3)
read = lambda v: sum(a*b for a, b in zip(R, v))
assert (read(J2), read(J3), read(I), read(Xi)) == (0, 0, -6, 1)
print("same signed strict source: both marked differences and primitive 6-error exact")
n = 0
for p, h in product((2, 3, 5, 7), range(1, 4)):
    q = p**h
    for z in range(q):
        assert all((6*z*c) % q == 0 for c in Xi) == ((6*z) % q == 0)
        n += 1
print(f"identical ordinary correction verified on {n} raw scalar controls")
