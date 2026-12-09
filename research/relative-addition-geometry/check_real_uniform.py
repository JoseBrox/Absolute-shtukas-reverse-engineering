"""Exact algebra checks for the top projection and the two cusp series."""
from fractions import Fraction


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def row_coefficient(t_power, epsilon, delta):
    # Positive n, r and 2*n*r=t_power, retaining signs and r^5.
    coef = Fraction(0)
    for n in divisors(t_power):
        twice_r = t_power // n
        if twice_r % 2 == epsilon:
            coef += (-1)**(n * delta) * Fraction(twice_r, 2)**5
    return coef


def check():
    assertions = 0
    alpha, beta = Fraction(-24), Fraction(252, 5)
    psi = alpha - beta
    for power in range(1, 257):
        x = alpha * (row_coefficient(power, 1, 0) - row_coefficient(power, 1, 1))
        z = psi * row_coefficient(power, 0, 1) - (alpha/2 + beta) * (row_coefficient(power, 1, 0) + row_coefficient(power, 1, 1))
        if power % 2:
            assert x == alpha / 16 * sum(d**5 for d in divisors(power))
            assert z == 0
        else:
            assert x == 0
            j = power // 2
            two_factor = j & -j
            assert z == -3 * alpha * two_factor**5 * sum(d**5 for d in divisors(j // two_factor))
        assertions += 2
    for g in range(1, 15):
        for b in range(g + 1, g + 14):
            lhs = sum(Fraction(1, b**(i + 1) * g**(5-i)) for i in range(5))
            rhs = (Fraction(1, b**5) - Fraction(1, g**5)) / (g-b)
            assert lhs == rhs
            assertions += 1
    return assertions


if __name__ == '__main__':
    print(f'{check()} exact top-projection and signed Fourier-row checks passed.')
