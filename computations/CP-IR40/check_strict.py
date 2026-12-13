"""Independent finite ring checks for the weight p-1 calculation in IR40."""

from fractions import Fraction
from math import comb, factorial


class CyclotomicTest:
    """K=Q_p(zeta_p,w), w^p=p/c. Basis lambda^a*pi^b with pi=lambda/w.

    Store sparse coefficients modulo p^2 and compare through uniformizer
    order p^2. The basis weights p*a+b are all distinct below e=p(p-1).
    """

    def __init__(self, p, c):
        self.p, self.c, self.mod = p, c, p*p
        self.one = {(0, 0): 1}
        self.lam = {(1, 0): 1}
        self.pi = {(0, 1): 1}
        self.zeta = self.add(self.one, self.lam)
        self.x = {(a-1, 1): -comb(p, a+1) % (p*p) for a in range(1, p)}
        self.memo = {}

    def add(self, *terms):
        out = {}
        for term in terms:
            for k, x in term.items():
                out[k] = (out.get(k, 0)+x) % self.mod
        return {k: x for k, x in out.items() if x}

    def scale(self, y, term):
        return {k: y*x % self.mod for k, x in term.items() if y*x % self.mod}

    def monomial(self, a, b):
        p = self.p
        if (a, b) not in self.memo:
            if b >= p:
                # pi^p=(c/p)lambda^p.
                result = self.add(*(self.scale(-self.c*(comb(p, j+1)//p),
                                               self.monomial(a+j+1, b-p))
                                    for j in range(p-1)))
            elif a >= p-1:
                result = self.add(*(self.scale(-comb(p, j+1),
                                               self.monomial(a-p+1+j, b))
                                    for j in range(p-1)))
            else:
                result = {(a, b): 1}
            self.memo[a, b] = result
        return self.memo[a, b]

    def mul(self, left, right):
        terms = {}
        for (a, b), u in left.items():
            for (i, j), v in right.items():
                idx = (a+i, b+j)
                terms[idx] = terms.get(idx, 0) + u*v
        return self.add(*(self.scale(t, self.monomial(a, b))
                          for (a, b), t in terms.items() if t % self.mod))

    def power(self, x, r):
        y = self.one
        while r:
            if r & 1:
                y = self.mul(y, x)
            x = self.mul(x, x)
            r //= 2
        return y

    def order(self, x, y):
        p = self.p
        residual = self.add(x, self.scale(-1, y))
        return min([p*a+b+p*(p-1)*(u % p == 0) for (a, b), u in residual.items()]
                   + [2*p*(p-1)])

    def test(self):
        p, c = self.p, self.c
        assert self.power(self.zeta, p) == self.one
        assert self.mul(self.x, self.lam) == self.scale(p, self.pi)
        prod = self.one
        for b in range(1, p):
            term = self.add(self.one, self.scale(-1, self.mul(self.x, self.power(self.zeta, b))))
            prod = self.mul(prod, self.power(term, b**(p-2)))
        assert self.order(prod, self.one) == p*(p-1)+1
        assert self.order(prod, self.add(self.one, self.scale(p, self.pi))) > p*p
        # Power p of the Artin-Hasse series. Terms of order p+1 and up
        # disappear after the p-th power through the required cutoff.
        ah = {}
        for i in range(p+1):
            t = Fraction(1, factorial(i)) + (Fraction(1, p) if i == p else 0)
            s = (t.numerator * pow(t.denominator, -1, p*p)) % (p*p)
            ah = self.add(ah, self.scale(s, self.monomial(0, i)))
        omega = pow(c, p, p*p)
        d_omega = (c-omega)//p
        zpart = self.power(self.zeta, (-c) % p)
        leading = self.mul(zpart, prod)
        correction = self.add(self.one, self.scale(d_omega, self.power(self.lam, p)))
        actual = self.power(ah, p)
        assert self.order(actual, self.mul(leading, correction)) > p*p
        delta = self.order(actual, leading)
        assert delta >= p*p and (delta == p*p) == (d_omega % p != 0)
        return delta == p*p


def thresholds():
    count = 0
    for p in (5, 7, 11, 13, 17, 19, 23, 29, 31):
        for j in range(1, p-1):
            for m in range(1, p):
                v = next(a for a in range(p) if sum(pow(b, j, p)*comb((m*b) % p, a)
                                                    for b in range(p)) % p)
                assert v == p-1-j
                count += 1
            i = j+1
            assert p*(p-1-j)+i*(p-1) == p*p-i
            assert p*(p-1-j)+(i+1)*(p-1)-p*p == p-i-1
    return count


if __name__ == "__main__":
    print("first-coefficient tests", thresholds())
    for p in (5, 7, 11, 13):
        units = list(range(1, p*p)) if p <= 7 else [1, 2, 1+p, p*p-1]
        cases = [CyclotomicTest(p, c).test() for c in units if c % p]
        print("p", p, "ring tests", len(cases), "nonzero remainder", sum(cases))
