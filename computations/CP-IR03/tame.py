"""Exact leading tame monomials for the IR3 Artin evaluation."""

from fractions import Fraction as Q
from functools import cache
from itertools import product


LAMBDA = Q(96, 215)
MU = 1 - LAMBDA
CUSPS = {3: Q(96, 3440), 5: Q(215, 1536), 7: Q(119, 3440),
         17: Q(119, 3440), 43: Q(215, 1536)}
ONE = (Q(0), Q(0))


def multiply(*monomials):
    values, logs = zip(*monomials) if monomials else ((), ())
    return sum(values, Q(0)), sum(logs, Q(0))


def power(monomial, exponent):
    return tuple(value*exponent for value in monomial)


def divide(left, right):
    return multiply(left, power(right, -1))


def valuation_unit(value, p):
    value = Q(value)
    assert value
    order = 0
    while value.numerator % p == 0:
        value /= p
        order += 1
    while value.denominator % p == 0:
        value *= p
        order -= 1
    return order, value


def residue(unit, modulus):
    return unit.numerator * pow(unit.denominator, -1, modulus) % modulus


@cache
def rational_logs(p):
    for candidate in range(2, p):
        values = {pow(candidate, j, p): j for j in range(p - 1)}
        if len(values) == p - 1:
            return candidate, values
    raise AssertionError(p)


def tame_log(value, p):
    valuation, unit = valuation_unit(value, p)
    _, cusp_unit = valuation_unit(CUSPS[p], p)
    _, logs = rational_logs(p)
    return logs[residue(unit/cusp_unit**valuation, p)], valuation


class TameField:
    """Monomial t^v H^ell, with H of order p^2-1 in the residue field.

    Equal-leading-term differences for eighth roots use F_(p^16), with
    X^8=H. Only the 2-primary part of the resulting unit log is needed.
    """

    def __init__(self, p):
        self.p = p
        self.order = p*p - 1
        self.two_part = self.order & -self.order
        self.base_generator, _ = rational_logs(p)
        self.nonsquare = next(n for n in range(2, p) if pow(n, (p - 1)//2, p) == p - 1)
        self.generator, self.logs = self.find_generator()
        self.residue_one = (1,) + (0,) * 15
        self.residue_x = (0, 1) + (0,) * 14
        self.odd_part = (p**16 - 1)//(self.two_part*8)
        self.logs16 = {self.power16(self.residue_x, (i*self.odd_part) % (8*self.order)): Q(i, 8)
                       for i in range(8*self.two_part)}
        assert self.power16(self.residue_x, 8*self.order) == self.residue_one
        assert len(self.logs16) == 8*self.two_part

    def multiply2(self, left, right):
        a, b = left
        c, d = right
        return (a*c + self.nonsquare*b*d) % self.p, (a*d + b*c) % self.p

    def power2(self, element, exponent):
        exponent %= self.order
        value = (1, 0)
        while exponent:
            if exponent & 1:
                value = self.multiply2(value, element)
            element = self.multiply2(element, element)
            exponent >>= 1
        return value

    def find_generator(self):
        for candidate in product(range(self.p), repeat=2):
            if candidate == (0, 0) or self.power2(candidate, self.p + 1) != (self.base_generator, 0):
                continue
            powers = {self.power2(candidate, i): i for i in range(self.order)}
            if len(powers) == self.order:
                return candidate, powers
        raise AssertionError(self.p)

    def multiply16(self, left, right):
        polynomial = [0] * 31
        for i, a in enumerate(left):
            if a:
                for j, b in enumerate(right):
                    polynomial[i+j] += a*b
        a = self.generator[0]
        for degree in range(30, 15, -1):
            coefficient = polynomial[degree]
            polynomial[degree-8] += 2*a*coefficient
            polynomial[degree-16] -= self.base_generator*coefficient
        return tuple(x % self.p for x in polynomial[:16])

    def power16(self, element, exponent):
        value = self.residue_one
        while exponent:
            if exponent & 1:
                value = self.multiply16(value, element)
            element = self.multiply16(element, element)
            exponent >>= 1
        return value

    @cache
    def rational(self, value):
        log, valuation = tame_log(value, self.p)
        return Q(valuation), Q(log*(self.p + 1))

    def unit(self, log):
        return Q(0), Q(log)

    def negate(self, monomial):
        return multiply(monomial, self.unit(self.order//2))

    def equal(self, left, right, order=None):
        return left[0] == right[0] and (left[1] - right[1]) % (order or self.order) == 0

    def add(self, left, right):
        if left[0] != right[0]:
            return min(left, right, key=lambda x: x[0])
        assert left[1].denominator == right[1].denominator == 1
        a = self.power2(self.generator, int(left[1]))
        b = self.power2(self.generator, int(right[1]))
        total = tuple((x + y) % self.p for x, y in zip(a, b))
        return None if total == (0, 0) else (left[0], Q(self.logs[total]))

    def zeta(self, degree, orientation):
        return self.unit(Q(self.order*pow(orientation, -1, degree), degree))

    @cache
    def sqrt_two(self, orientation):
        zeta = self.zeta(8, orientation)
        value = self.add(zeta, power(zeta, -1))
        assert self.equal(power(value, 2), self.rational(2))
        return value

    @cache
    def marked_leads(self, orientation):
        # A43/CP-A43/artin.py, Tame.leads, with the exact marked cusp t.
        sqrt_two = self.sqrt_two(orientation)
        if self.p in (7, 17):
            r = self.rational(-1)
            s = multiply(self.rational(4), (Q(1, 2), Q(0)))
            w = self.rational(-1 if self.equal(sqrt_two, self.sqrt_two(1)) else 1)
        else:
            assert self.p in (5, 43)
            r = multiply(self.rational(Q(-1, 4)), (Q(-1, 2), Q(0)))
            s = multiply(self.rational(Q(1, 4)), (Q(-1, 2), Q(self.order//4)))
            w = multiply(self.rational(-1), (Q(-1, 8), -sqrt_two[1]))
        assert self.equal(power(r, 2), self.rational(LAMBDA))
        assert self.equal(power(s, 2), self.rational(MU))
        assert self.equal(power(w, 8), self.rational(LAMBDA))
        lambda_inverse = divide(power(self.zeta(8, orientation), 3), w)
        return r, s, lambda_inverse

    def exact_offset(self, actual, value, degree, orientation):
        standard = power(self.rational(value), Q(1, degree))
        return next(i for i in range(degree) if self.equal(
            actual, multiply(standard, power(self.zeta(degree, orientation), i))))

    def action(self, monomial, frobenius, inertia):
        valuation, log = monomial
        log += inertia*self.order*valuation
        assert log.denominator & (log.denominator - 1) == 0
        return valuation, log*pow(self.p, frobenius, self.order*log.denominator)

    def offset(self, actual, standard, degree, orientation):
        assert actual[0] == standard[0]
        exponent = (actual[1] - standard[1])*degree/self.two_part
        assert exponent.denominator == 1
        return int(exponent)*pow(self.order//self.two_part, -1, degree)*orientation % degree

    def kappa(self, root, degree, v, k, orientation):
        return self.offset(self.action(root, v, k), root, degree, orientation)

    def artin(self, monomial):
        # K/Q is ramified of degree two at 5 and 43 and split at 7 and 17.
        ramification = 2 if self.p in (5, 43) else 1
        v = ramification*monomial[0]
        unit = monomial[1]/(self.p + 1)
        assert v.denominator == unit.denominator == 1
        return int(v), int(ramification*(v*(self.p - 1)//2 - unit))

    @cache
    def unit_difference(self, exponent):
        term = self.power16(self.residue_x, exponent)
        difference = tuple(a-b for a, b in zip(self.residue_one, term))
        return self.unit(self.logs16[self.power16(difference, self.odd_part)])

    def one_minus(self, monomial, product_value):
        if monomial[0] < 0:
            return self.negate(monomial)
        if monomial[0] > 0:
            return ONE
        exponent = 8*monomial[1] % (8*self.order)
        assert exponent.denominator == 1
        # If the leading term cancels, the other seven factors multiply to 8.
        if exponent == 0:
            return divide(product_value, self.rational(8))
        return self.unit_difference(int(exponent))

    def steinberg(self, a, b, v, k, orientation):
        unity = self.zeta(8, orientation)
        phase_a = self.kappa(a, 8, v, k, orientation)
        phase_b = self.kappa(b, 8, v, k, orientation)
        chi = pow(self.p, v, 8)
        roots = [power(self.one_minus(multiply(a, power(unity, j)), power(b, 8)), Q(1, 8))
                 for j in range(8)]
        assert self.equal(power(multiply(*roots), 8), power(b, 8), self.two_part)
        roots[0] = divide(b, multiply(*roots[1:]))
        phases = [self.offset(self.action(root, v, k), roots[(chi*j + phase_a) % 8], 8, orientation)
                  for j, root in enumerate(roots)]
        assert sum(phases) % 8 == phase_b
        return (chi*sum(j*phase for j, phase in enumerate(phases)) + phase_a*phase_b) % 8

    @cache
    def argument(self, r):
        plus, minus = self.one_plus_minus(r, MU)
        scaled = multiply(self.rational(Q(5, 12)), r)
        first, second = self.one_plus_minus(scaled, Q(119, 129))
        argument = multiply(plus, power(divide(second, first), 10), power(self.rational(5), -20))
        return minus, argument

    def one_plus_minus(self, root, norm):
        plus = self.add(ONE, root)
        minus = self.add(ONE, self.negate(root))
        assert plus is not None or minus is not None
        if plus is None:
            plus = divide(self.rational(norm), minus)
        if minus is None:
            minus = divide(self.rational(norm), plus)
        return plus, minus
