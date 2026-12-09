"""Finite-precision balls in the degree-eight unramified field with pi^8=p."""
import numpy as np
from scipy.signal import convolve2d
from sympy import Poly, symbols
Z = symbols('z')
E = 8
F = 8

class Field:

    def __init__(self, p, N=5):
        self.p = p
        self.N = N
        self.M = p ** N
        self.max = E * N
        self.q = p ** F
        assert N in (4, 5)
        assert E * F * (self.M - 1) ** 2 < 2 ** 63
        self.poly = {3: [1, 0, 2, 2, 2, 0, 0, 0], 5: [3, 1, 0, 2, 0, 0, 0, 0], 7: [2, 2, 2, 0, 0, 1, 1, 1], 17: [5, 0, 0, 0, 1, 0, 0, 1], 43: [32, 1, 2, 0, 2, 2, 0, 1]}[p]
        assert Poly(Z ** 8 + sum((c * Z ** i for i, c in enumerate(self.poly))), Z, modulus=p).is_irreducible
        self.nz = [(i, h) for i, h in enumerate(self.poly) if h]
        self.zero = self.const(0)
        self.one = self.const(1)
        self.x = self.const(0)
        self.x[0, 1] = 1
        nsshift = {3: 2, 5: 0, 7: 2, 17: 0, 43: 0}[p]
        self.ns = (self.x + self.const(nsshift)) % self.M
        assert self.pow(self.ns, (self.q - 1) // 2, True)[0, 0] == p - 1
        self.i8 = self.teich(self.pow(self.ns, (self.q - 1) // 8, True))
        assert np.array_equal(self.pow(self.i8, 4), self.const(-1))
        root = self.pow(self.x, p, True)
        for _ in range(4):
            pol = (self.pow(root, 8) + sum((h * self.pow(root, i) for i, h in self.nz))) % self.M
            der = (8 * self.pow(root, 7) + sum((i * h * self.pow(root, i - 1) for i, h in self.nz if i))) % self.M
            root = (root - self.mul(pol, self.inv(der))) % self.M
        assert not np.any((self.pow(root, 8) + sum((h * self.pow(root, i) for i, h in self.nz))) % self.M)
        self.sigmat = np.stack([self.pow(root, i)[0, :] for i in range(F)])
        self.zpows = [self.pow(self.i8, i) for i in range(E)]

    def const(self, n):
        a = np.zeros((E, F), dtype=np.int64)
        a[0, 0] = n % self.M
        return a

    def mul(self, a, b, res=False):
        """Multiply in the two-variable quotient; res=True returns its residue field."""
        mod = self.p if res else self.M
        c = convolve2d(a, b, mode='full') % mod
        for j in range(2 * F - 2, F - 1, -1):
            for i, h in self.nz:
                c[:, j - F + i] = (c[:, j - F + i] - h * c[:, j]) % mod
        c = c[:, :F]
        if res:
            out = self.const(0)
            out[0, :] = c[0, :]
            return out
        c[:E - 1] = (c[:E - 1] + self.p * c[E:]) % mod
        return c[:E]

    def pow(self, a, n, res=False):
        v = self.one
        while n:
            if n & 1:
                v = self.mul(v, a, res)
            n >>= 1
            if n:
                a = self.mul(a, a, res)
        return v

    def inv(self, a):
        """Invert an integral unit by residue-field inversion and Newton iteration."""
        ap = self.const(0)
        ap[0, :] = a[0, :] % self.p
        assert np.any(ap)
        y = self.pow(ap, self.q - 2, True)
        for _ in range(6):
            y = self.mul(y, (2 * self.one - self.mul(a, y)) % self.M)
        assert np.array_equal(self.mul(a, y), self.one)
        return y

    def teich(self, a):
        return self.pow(a, self.q ** 2)

    def sqrt(self, a):
        """Choose a unit square root by Tonelli-Shanks, followed by Newton iteration."""
        ap = self.const(0)
        ap[0, :] = a[0, :] % self.p
        d = self.q - 1
        s = 0
        while d % 2 == 0:
            d //= 2
            s += 1
        c = self.pow(self.ns, d, True)
        t = self.pow(ap, d, True)
        r = self.pow(ap, (d + 1) // 2, True)
        while not np.array_equal(t, self.one):
            k = 0
            b = t
            while not np.array_equal(b, self.one):
                b = self.mul(b, b, True)
                k += 1
                assert k < s, (self.p, k, s, 'nonsquare')
            z = self.pow(c, 1 << s - k - 1, True)
            s = k
            c = self.mul(z, z, True)
            t = self.mul(t, c, True)
            r = self.mul(r, z, True)
        inv2 = (self.M + 1) // 2
        for _ in range(6):
            r = (r + self.mul(a, self.inv(r))) % self.M * inv2 % self.M
        assert np.array_equal(self.mul(r, r), a % self.M)
        return r

    def shift(self, a, t):
        out = self.const(0)
        for l in range(E):
            d, i = divmod(l + t, E)
            if d >= self.N:
                continue
            if d < 0:
                fac = self.p ** (-d)
                assert np.all(a[l] % fac == 0)
                out[i] = a[l] // fac
            else:
                out[i] = a[l] * self.p ** d % self.M
        return out

    def ord(self, a):
        if not np.any(a):
            return self.max
        for d in range(self.N):
            nz = np.any(a % self.p != 0, axis=1)
            if np.any(nz):
                return E * d + int(np.flatnonzero(nz)[0])
            a = a // self.p
        return self.max

    def ball(self, u, v=0, prec=None):
        return Ball(self, u, v, self.max if prec is None else prec)

    def integer(self, d):
        return self.ball(self.const(d))

    def act(self, a, g):
        if g == 'F':
            return a @ self.sigmat % self.M
        ans = self.const(0)
        for l in range(E):
            v = self.const(0)
            v[0] = a[l]
            ans[l] = self.mul(v, self.zpows[l])[0]
        return ans

class Ball:
    """pi^v times a unit known to prec digits, or the ball O(pi^v)."""

    def __init__(self, K, u, v, prec):
        self.K = K
        t = K.ord(u)
        if t >= prec:
            self.u = K.zero
            self.v = v + prec
            self.z = True
            self.prec = 0
        else:
            self.u = K.shift(u, -t) if t else u
            self.v = v + t
            self.prec = prec - t
            self.z = False

    def __neg__(self):
        return self.K.ball(-self.u % self.K.M, self.v, self.prec)

    def __add__(self, b):
        if isinstance(b, int):
            b = self.K.integer(b)
        if self.v > b.v:
            return b + self
        pp = min(self.v + self.prec, b.v + b.prec) - self.v
        return self.K.ball((self.u + self.K.shift(b.u, b.v - self.v)) % self.K.M, self.v, pp)
    __radd__ = __add__

    def __sub__(self, b):
        return self + -b

    def __rsub__(self, b):
        return -self + b

    def __mul__(self, b):
        if isinstance(b, int):
            b = self.K.integer(b)
        return self.K.ball(self.K.mul(self.u, b.u), self.v + b.v, min(self.prec, b.prec))
    __rmul__ = __mul__

    def inv(self):
        assert not self.z, ('divide by ball at zero', self.v)
        return self.K.ball(self.K.inv(self.u), -self.v, self.prec)

    def __truediv__(self, b):
        if isinstance(b, int):
            b = self.K.integer(b)
        return self * b.inv()

    def __rtruediv__(self, b):
        return self.inv() * b

    def __pow__(self, n):
        if n < 0:
            return self.inv() ** (-n)
        if n == 0:
            return self.K.integer(1)
        return self.K.ball(self.K.pow(self.u, n), self.v * n, self.prec)

    def sqrt(self):
        assert not self.z and self.v % 2 == 0
        return self.K.ball(self.K.sqrt(self.u), self.v // 2, self.prec)

    def act(self, g):
        u = self.K.act(self.u, g)
        if g == 'T':
            u = self.K.mul(u, self.K.zpows[self.v % 8])
        return self.K.ball(u, self.v, self.prec)

    def eq(self, b):
        """Test overlap. Callers establish identity by uniqueness among exact candidates."""
        diff = self - b
        return diff.z
