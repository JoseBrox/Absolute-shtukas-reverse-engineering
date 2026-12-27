#!/usr/bin/env python3
"""Replay the AP-007.26b.2 labelled two-seven overlap, pure Python."""
from itertools import permutations
from math import gcd

q, b = 14, -4441
names = "LL LK MM MH HL HK KM KH".split()
v = {"L": (1, 0), "M": (0, 1), "H": (7, 2)}
A, B = dict(v, K=(2, 7)), dict(v, K=(2, 7 * b))

def expect(ok, context):
    if not ok:
        raise AssertionError(context)

def tensor(x, y):
    return tuple(a * b for a in x for b in y)

cols = []
for k in range(2):
    bank = {}
    for i, j in names:
        scale = q ** ((i in "LM") + (j in "LM"))
        vec = tensor(A[i], B[j]) if k == 0 else tensor(A[j], B[i])
        bank[i+j] = tuple(scale*z for z in vec)
    cols.append(bank)

def det(columns):
    ans = 0
    for p in permutations(range(4)):
        sign = (-1)**sum(p[i] > p[j] for i in range(4) for j in range(i+1, 4))
        prod = 1
        for j in range(4):
            prod *= columns[j][p[j]]
        ans += sign * prod
    return ans

def scaled_basis_coord(k, x):
    a, c, d, e = x
    return (14*a, 14*c-4*e, 14*d-7*e, 14*e) if k == 0 else (a-28*c-14*d, 98*c, 28*d, 14*e)

pure = [("LK","HL","KH"), ("MH","HK","KM")]
det_pairs = []
for k, C in enumerate(cols):
    expect(C["LL"] == (q*q, 0, 0, 0) and C["MM"] == (0, 0, 0, q*q), ("pure marks", k))
    expect(all(z % (q*q) == 0 for w in ("LL","MM") + pure[k] for z in scaled_basis_coord(k,C[w])), ("containment of the two literal split selections", k))
    aa, bb = [det([C[w]]+[C[v] for v in pure[k]]) for w in ("LL","MM")]
    expect(aa % q**4 == bb % q**4 == 0, ("relative integral minors",k))
    pair = aa//q**4, bb//q**4
    expect(gcd(*pair) == 1, ("raw generation without saturation",k))
    det_pairs.append(pair)
expect(det_pairs == [(-870436,-9792389), (-10663021,196)], "original minor values")

u0 = (14, 4, 49, 14)
diags = ((q,q,q,q*q),(q*q,q,q,q))
expect(all(L * M == q**3 for L, _, _, M in diags), "common covolume multiplier")
expect(q**4 // q**3 == q, "relative total log-covolume debt")
print(f"original relative determinant pairs: {det_pairs[0]}, {det_pairs[1]}")

for p, last in ((2,5),(7,4)):
    axis_sizes=[]
    for h in range(1,last+1):
        m=p**h
        views=[]
        for k, diag in enumerate(diags):
            g=tuple(gcd(m,d) for d in diag)
            # Work with every raw coset from the actual original u0. A coset
            # meets the two-row plane iff the second and third axes can vanish.
            corner={(z*u0[0] % g[0], z*u0[3] % g[3]) for z in range(m)
                    if z*u0[1] % g[1] == z*u0[2] % g[2] == 0}
            expect(corner == {(0,0)}, ("absolute raw intersection",p,h,k))
            views.append((m//g[0],m//g[3]))
            if h == 2:
                directions = (q % g[0] == 0, q % g[3] == 0)
                expect(directions == ((True,False) if k == 0 else (False,True)), ("held ordinary residue",p,k))
                expect(q*q % m == 0, ("old paid offers vanish in absolute cap",p,k))
            # Different computation and ring interpretation: relative basis
            # LL, MM of D and their respective basis vectors of L_epsilon.
            a, d = q*q//diag[0], q*q//diag[3]
            expect((a,d) == ((q,1) if k == 0 else (1,q)), ("relative matrix",k))
            for idx, coeff in enumerate((a,d)):
                zeros = {j for j in range(m) if coeff*j % m == 0}
                expect(zeros == set(range(0,m,m//gcd(m,coeff))), ("fresh last layer",p,h,k,idx))
            expect(gcd(m,a)*gcd(m,d)==p, ("whole Smith loss",p,h,k))
        expect(views[1] == views[0][::-1], ("same total cap",p,h))
        axis_sizes.append(views[0])
    print(f"p={p} A-axis cardinalities (LL, MM): {axis_sizes}; B reversed")
print("ambient cap p^2: A sees only q*LL; B only q*MM; q^2 offers vanish")
print("relative LL fresh excess (A,B)=(1,0) digits; MM reverses")
print("whole relative Smith invariants (1,14); total real covolume multipliers q^3,q^3")
