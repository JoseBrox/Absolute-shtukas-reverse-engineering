"""Finite exact checks for the tame Frobenius-unit test on the three actual Euler series."""

from math import gcd, isqrt
from check_e15_unit_filtration import multiply_factor

# Unramified quadratic coefficient ring modulo 13^2: w^2=2, with Frobenius w -> -w.
P_ADIC = 13
MOD = P_ADIC**2
ZERO, ONE = (0, 0), (1, 0)


def add(a, b):
    return ((a[0] + b[0]) % MOD, (a[1] + b[1]) % MOD)


def minus(a):
    return ((-a[0]) % MOD, (-a[1]) % MOD)


def times(a, b):
    return ((a[0] * b[0] + 2 * a[1] * b[1]) % MOD, (a[0] * b[1] + a[1] * b[0]) % MOD)


def power(a, n):
    out = ONE
    while n:
        if n % 2:
            out = times(out, a)
        a = times(a, a)
        n //= 2
    return out


def phi(a):
    return (a[0], (-a[1]) % MOD)


def multiply(a, b):
    n = len(a)
    out = [ZERO] * n
    for i, x in enumerate(a):
        if x != ZERO:
            for j, y in enumerate(b[:n-i]):
                if y != ZERO:
                    out[i+j] = add(out[i+j], times(x, y))
    return out


def inverse(a):
    assert a[0] == ONE
    out = [ONE] + [ZERO] * (len(a)-1)
    for i in range(1, len(a)):
        for j in range(1, i+1):
            out[i] = add(out[i], minus(times(a[j], out[i-j])))
    return out


def exponentiate(a, n):
    out = [ONE] + [ZERO] * (len(a)-1)
    while n:
        if n % 2:
            out = multiply(out, a)
        a = multiply(a, a)
        n //= 2
    return out


def chord(integer_series, zeta):
    # Model also a nonrational unramified unit multiplying the root parameter.
    alpha = (4, 3)
    def evaluate(phase):
        center = times(alpha, power(zeta, phase))
        return [times((a % MOD, 0), power(center, j)) for j, a in enumerate(integer_series)]
    return multiply(evaluate(2), inverse(evaluate(1)))


def actual_chords(n):
    series = [[1]+[0]*n for _ in range(3)]
    for j in range(1, n+1):
        if j % 2:
            series[0] = multiply_factor(series[0], j, 8*j**4, -1)
            series[0] = multiply_factor(series[0], j, -8*j**4, 1)
        series[1] = multiply_factor(series[1], 2*j, -384*j**4, -1)
        series[1] = multiply_factor(series[1], 4*j, 192*j**4, -1)
        series[2] = multiply_factor(series[2], 4*j, 126*j**4, -1)
    assert pow(2, (P_ADIC-1)//2, P_ADIC) == P_ADIC-1
    zeta = next(z for a in range(1, P_ADIC) if (z := power((a, 1), P_ADIC*(P_ADIC**2-1)//7)) != ONE)
    assert power(zeta, 7) == ONE and phi(zeta) == power(zeta, P_ADIC) != zeta
    return [chord(s, zeta) for s in series]


def check_frobenius(n=40):
    f, g, h = actual_chords(n)
    tests = [(1, 0, 0), (1, 5, 3), (0, 1, 2), (13, 1, 6),
             (0, 0, 1), (13, 26, 3), (26, 0, 2), (7, 9, 8)]
    checked = 0
    for x, y, z in tests:
        k = next(i for i, a in ((1,x), (2,y), (4,z)) if a % P_ADIC)
        u = multiply(multiply(exponentiate(f,x), exponentiate(g,y)), exponentiate(h,z))
        v = [phi(a) for a in u]
        # Compute V(X)^p/U(X^p) exactly in O_unr[X]/(p²,X^{n+1}).
        substituted = [u[j//P_ADIC] if j % P_ADIC == 0 else ZERO for j in range(n+1)]
        ratio = multiply(exponentiate(v,P_ADIC), inverse(substituted))
        assert ratio[0] == ONE
        assert all(a % P_ADIC == b % P_ADIC == 0 for a,b in ratio[1:])
        assert all(a == ZERO for a in ratio[1:k])
        assert ratio[k] != ZERO
        # Through degree <p the quotient divided by p reduces to log V.
        # Degrees 3, 6, 8 isolate the same primitive label as 1, 2, 4.
        second = {1: 3, 2: 6, 4: 8}[k]
        assert ratio[second] != ZERO
        unramified_lead = phi(u[k])
        assert unramified_lead != ZERO
        assert tuple(a//P_ADIC for a in ratio[k]) == tuple(a % P_ADIC for a in phi(u[k]))
        checked += n
    return checked


def example():
    # Primitive triple a=11^22, b=a+1, c=2a+1, selected place 11 of depth 22.
    p, d, k = 11, 22, 1
    results = []
    for hecke in (113, 127):
        assert all(hecke % q for q in range(2, isqrt(hecke)+1))
        e = hecke**2
        assert gcd(e,d) == 1 and (8*e) % (p-1) != 0
        assert (152*hecke-100) % p and k*d < e
        r = d  # tame ramification e=P²; the nonsplit-torus sign is unramified at 11.
        n = r//p
        residual_depth, second_digit = e + k*n, e + 3*n
        assert residual_depth*(p-1) < p*e
        assert (1+3**5) % p and (152*hecke-100) % p
        assert second_digit*p < e*p + residual_depth
        assert residual_depth % p or second_digit % p
        results.append((hecke, e, r, residual_depth, residual_depth % p, second_digit, second_digit % p))
    assert results == [(113, 12769, 22, 12771, 0, 12775, 4), (127, 16129, 22, 16131, 5, 16135, 9)]
    return results


if __name__ == '__main__':
    print('Quadratic unramified Frobenius coefficient checks:', check_frobenius())
    print('Worked rows (P,e,r,first digit,first mod 11,second digit,second mod 11):', example())
