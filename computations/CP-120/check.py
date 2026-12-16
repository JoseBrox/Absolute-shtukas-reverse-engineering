"""CP-120. Python 3.12.16 standard library. Run with assertions enabled."""
from fractions import Fraction as Q
from itertools import product
from random import Random
from math import comb, factorial as fac


def atan(k, n):
    return sum(Q((-1)**i, (2*i+1)*k**(2*i+1)) for i in range(n+1))


pi0 = 16*atan(5, 17)-4*atan(239, 8)
pi1 = 16*atan(5, 18)-4*atan(239, 7)
lo, hi = Q("0.39894228040143"), Q("0.39894228040144")
assert 2*pi1*lo**2 < 1 < 2*pi0*hi**2


def integral(x, n):
    return sum(x*(-x*x/2)**j/((2*j+1)*fac(j)) for j in range(n+1))


def expneg(x, n):
    # Even n upper, odd n lower, for every x >= 0.
    assert x >= 0
    return sum((-x)**j/fac(j) for j in range(n+1))


def log_upper(p):
    t = Q(p-1, p+1)
    return 2*(sum(t**(2*i+1)/(2*i+1) for i in range(80)) +
              t**161/(161*(1-t*t)))


a0, a1 = Q("0.43072729929"), Q("0.43072729930")
assert hi*integral(a0, 20) < Q(1, 6) < lo*integral(a1, 21)


def rootlo(x, n):
    scale = 10**20
    a, b = 0, (int(x)+1)*scale
    while b-a > 1:
        c = (a+b)//2
        if Q(c, scale)**n <= x:
            a = c
        else:
            b = c
    return Q(a, scale)


def radial():
    for p, k, angle, target in [(2, 3, "0.06658", "0.0185"),
                                 (3, 11, "0.02883", "0.0109"),
                                 (5, 25, "0.01859", "0.0073"),
                                 (7, 41, "0.01371", "0.0060")]:
        angle = Q(angle)
        y = rootlo(p, k)
        assert (1-angle**2/2+angle**4/24)**2 < 2*(y-1)*k/((y+1)*log_upper(p))
        m, T = (3*k-1)//2, 3*k-Q(3, 2)
        z = rootlo(T, 2)
        elo = expneg(T/128, 23)**64
        ehi = expneg(T/128, 24)**64
        # F(sqrt(T)) by the lower Mills bound, then gamma recurrence.
        positive = z/(1+T)
        negative = 0
        den = 1
        for j in range(m):
            den *= 2*j+1
            positive += z*T**j/den
            negative += sum(comb(j, l)*T**(j-l)*(-1)**l*a1**(2*l+1)/(2*l+1)
                            for l in range(j+1))/(2**j*fac(j))
        loss = 3*angle*expneg(a0*a0/2, 16)/(2*pi0)
        lower = lo*elo*positive-3*hi*ehi*negative-loss
        print("p, bins, certified lower millionths", p, k, int(lower*10**6))
        assert lower > Q(target)


def test_shift():
    # m=4 scores in units sqrt(2). Three test directions on one lattice.
    L, m = 5, 4
    directions = [(0, 0, 2), (0, 1, 3), (0, 2, 0)]
    coords = list(product(range(L), repeat=len(directions)))
    t = [1, 0, -1, 0]
    count = 0
    for i in range(3):
        cols = []
        for x in coords:
            for j in range(m):
                v = {(x, j): 1}
                for u, d in enumerate(directions):
                    if x[u]+1 < L:
                        y = x[:u]+(x[u]+1,)+x[u+1:]
                        v[(y, (j+d[i])%m)] = 1
                cols.append((t[j], v))
        for u, d in enumerate(directions):
            for p in (2, 3, 5, 17):
                table, pivots = {}, {}
                # Decreasing input scores. The last nonzero row gives
                # the new quotient in the auxiliary ordering.
                for s, w in sorted(cols, key=lambda a: -a[0]):
                    v = w.copy()
                    while v:
                        k = max(v, key=lambda z: (z[0][u], z))
                        if k not in pivots:
                            inv = pow(v[k], -1, p)
                            pivots[k] = {l:inv*a%p for l,a in v.items()}
                            table[k] = s
                            break
                        c = v[k]
                        for l, b in pivots[k].items():
                            a = (v.get(l,0)-c*b)%p
                            if a:
                                v[l] = a
                            else:
                                v.pop(l, None)
                    assert v
                assert len(table) == len(cols)
                error = 0
                for (x, j), y in table.items():
                    a = t[(j-d[i])%m]
                    assert x[u] == 0 or y >= a
                    error += 2*(y-a)**2
                assert L*error <= 16*len(cols)
                count += 1
    print("Shift basis dimension and pivot tables verified", len(cols), count)


def scalar_paths():
    # Verify the selection lemma using all subspaces of three-space.
    rng = Random(120)
    count = split = 0
    for p in (2, 3):
        zero = frozenset({(0,0,0)})
        space = frozenset(product(range(p), repeat=3))
        vectors = sorted(space-zero)
        def add(U, v):
            if v in U:
                return U
            return frozenset(tuple((a+t*b)%p for a,b in zip(u,v))
                             for u in U for t in range(p))
        subspaces = {zero, space}
        for v in vectors:
            line = add(zero, v)
            subspaces.add(line)
            for w in vectors:
                subspaces.add(add(line, w))
        def dim(U):
            return {1:0, p:1, p*p:2, p**3:3}[len(U)]
        def out(U, W):
            return dim(U)-dim(U&W)
        for rep in range(40):
            atoms = rng.randrange(3, 8)
            masses = [rng.randrange(1, 6) for _ in range(atoms)]
            # Three colors. Each atom in a color is eventually given
            # every column of that color, so the final rank is three.
            groups = [[rng.choice(vectors) for _ in range(3)] for i in range(3)]
            groups[0] += [(1,0,0),(0,1,0),(0,0,1)]
            mu = [Q(m, sum(masses[i%3::3])) for i,m in enumerate(masses)]
            path = [(i,v) for i in range(atoms) for v in groups[i%3]]
            rng.shuffle(path)
            V = [zero]*atoms
            pieces = [[(mu[i],zero)] for i in range(atoms)]
            total = 0
            for i, v in path:
                U = add(V[i],v)
                prev = [(dim(W)+sum(t*out(A,W) for t,A in zip(mu,V)),
                         out(U,W)-out(V[i],W), W) for W in subspaces]
                # Each slope is 1 or 0. Check the selection and its
                # independence in the first part of this atom.
                a = min(x for x,b,W in prev)
                taken = min(x+mu[i]*b for x,b,W in prev)-a
                if 0 < taken < mu[i]:
                    split += 1
                total += taken
                rest = taken
                new = []
                for length, A in pieces[i]:
                    part = min(length,rest)
                    if part:
                        assert v not in A
                        new.append((part,add(A,v)))
                    if length > part:
                        new.append((length-part,A))
                    rest -= part
                assert rest == 0
                pieces[i] = new
                V[i] = U
            assert total == 3
            for W in subspaces:
                assert sum(t*dim(A&W) for pieces_i in pieces for t,A in pieces_i) <= dim(W)
            count += 1
    assert split > 0
    print("Scalar paths and fractional interval entries verified", count, split)


def directions():
    # Direct lattice minimum by determinant gcds of generators.
    from math import gcd
    rng = Random(12007)
    cnt = 0

    def det(v, w):
        return v[0]*w[1]-v[1]*w[0]

    for p in (2, 3, 5, 7):
        def val(s):
            assert s
            a = 0
            while not s%p:
                s //= p
                a += 1
            return a

        def candidates(h):
            # All index-p^j sublattices of Z_p^2 containing p^h Z_p^2.
            # Multiply the target lattice by p^h first.
            for a in range(h+1):
                for b in range(h+1):
                    for z in range(p**a):
                        if z*p**(h-b) % p**a == 0:
                            yield (p**a,0), (z,p**b), 2*h-a-b

        for h in range(1, 4):
            choices = list(candidates(h))
            for n in range(12):
                if not n:
                    cols = [(1,0),(1,12),(1,30)]
                    D = [7,6,5]
                else:
                    cols = [(1, rng.randrange(9)) for _ in range(5)]+[(0,1)]
                    D = [rng.randrange(11) for _ in cols]
                U = sum(D)

                def mass(m):
                    return max(sum(d for d,w in zip(D, cols) if
                                   (det(w,v)%m == 0 if m else det(w,v) == 0))
                               for v in cols)
                tau = max(10, U-10, mass(0))
                R = 10+U-tau
                expected = sum(max(0,mass(p**l)-tau) for l in range(1,h+1))
                if not n:
                    assert expected == {2:8+3*(h>1),3:8+(h>1),5:2,7:0}[p]
                def price(u,v,z):
                    A = abs(det(u,v))
                    return 10*z+sum(d*val(A//gcd(A,det(u,w),det(w,v)))
                                    for d,w in zip(D,cols))
                assert h*R-min(price(*c) for c in choices) == expected
                cnt += 1
    print("Two-row primary prices by independent lattice enumeration", cnt)


if __name__ == "__main__":
    assert __debug__
    radial()
    test_shift()
    scalar_paths()
    directions()
