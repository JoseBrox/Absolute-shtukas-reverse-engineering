"""Exact checks for the six-node torsion shear, with SymPy integer Smith forms."""
from fractions import Fraction as Q
from math import comb
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form


def divisor_sum(n, power):
    return sum(Q(d) ** power for d in range(1, n + 1) if n % d == 0)


def real_rows():
    alpha, beta = -24, Q(252, 5)
    psi = alpha - beta
    coefficients = [(-1) ** (3 - m) * comb(5, m + 2) for m in range(-2, 4)]
    for parity, x_expected, z_expected in [(0, -4, -16), (1, 4, 16)]:
        tags = [(m, c) for m, c in zip(range(-2, 4), coefficients) if m % 2 == parity]
        assert sum(c for m, c in tags) == z_expected
        assert sum(c * (-1 if ((m - parity) // 2) % 2 else 1) for m, c in tags) == x_expected
    phase = [complex(1, 0), complex(0, 1), complex(-1, 0), complex(0, -1)]
    for n in range(90):
        raw = sum(c * phase[(n * m) % 4] for m, c in zip(range(-2, 4), coefficients))
        assert raw.real == (0, -4, -32, -4)[n % 4]
    for n in range(1, 160, 2):
        sx = sum(Q(2 * alpha, b**5) for b in range(1, n + 1, 2)
                 if n % b == 0 and n // b % 2)
        sz = sum(Q(psi * (-1)**b, b**5) for b in range(1, n + 1) if n % b == 0)
        sz -= sum(2 * (Q(alpha, 2) + beta) / b**5 for b in range(2, 2*n+1, 2)
                  if 2*n % b == 0 and (2*n // b) % 2)
        assert sx == 2 * alpha * divisor_sum(n, -5)
        assert sz == 72 * divisor_sum(n, -5)
    assert 2*Q(18, 400)/(1-Q(18, 400)) < Q(1, 10)
    print("Signed node weights X=(-4,4), Z=(-16,16); real rows through n=159 verified.")


def smith(matrix):
    diagonal = smith_normal_form(matrix, domain=ZZ)
    return [abs(int(x)) for x in diagonal.diagonal() if x]


def integral_nodes():
    # Physical coordinates (a,e). Root lattice and shifted lattice in units 1/16.
    shear = Matrix(5, 5, lambda i, j: 2**(4-j+i)*comb(j, i) if i <= j else 0)
    assert smith(shear) == [1, 4, 16, 64, 256]
    assert smith((16*Matrix.eye(5)).row_join(shear)) == [1, 4, 16, 16, 16]
    assert smith(Matrix.diag(*(2**j for j in range(5)))) == [1, 2, 4, 8, 16]
    monomials = [(u, v) for u in range(5) for v in range(5-u)]
    nodes = Matrix(15, 30, lambda k, l: comb(l % 5, monomials[k][1]) *
                   ((l//5)-2)**monomials[k][1] if sum(monomials[k]) == l%5 else 0)
    factors = smith(nodes)
    from math import prod
    assert prod(factors) == 2**14 * 3**6
    print("Full and projected tagged lattice Smith forms verified:", factors)


def valuation(a, p):
    if not a:
        return 10**6
    count = 0
    while a % p == 0:
        a //= p
        count += 1
    return count


def modular_fraction(number, modulus):
    return number.numerator * pow(number.denominator, -1, modulus) % modulus


def lambda_from_t(t, p, prec):
    # theta2(t)^4/theta3(t)^4, t=exp(pi i tau); works on p Z_p for odd p.
    mod = p**prec
    theta3 = 1 + 2*sum(pow(t, n*n, mod) for n in range(1, prec) if n*n < prec)
    numerator_unit = sum(pow(t, n*(n+1), mod) for n in range(prec) if n*(n+1) < prec)
    return 16*t*pow(numerator_unit, 4, mod)*pow(theta3, -4, mod) % mod


def selected_root(lam, p, prec):
    t = 0
    for level in range(1, prec):
        mod = p**(level+1)
        possibilities = [t+j*p**level for j in range(p)]
        solutions = [s for s in possibilities if
                     lambda_from_t(s, p, level+1) == modular_fraction(lam, mod)]
        assert len(solutions) == 1
        t = solutions[0]
    return t


def odd_moment(t, p, prec, imaginary=False):
    mod = p**prec
    total = 0
    for n in range(1, 2*prec+1, 2):
        den_exp = valuation(n, p)
        # t^n/n mod p^prec via lifting before the exact p-power division.
        term = pow(t, n, p**(prec+den_exp)) // p**den_exp
        coeff = int(divisor_sum(n, 5))*pow(n//p**den_exp, -1, mod)
        sign = -1 if imaginary and n % 4 == 3 else 1
        total += sign * term * coeff
    # n>2*prec implies n-v_p(n)>prec, including p=3.
    return total % mod


def finite_test(a, c, p, prec):
    t = selected_root(Q(a, c), p, prec)
    d = valuation(t, p)
    mod = p**prec
    # Choose the displayed orientations. Flipping them preserves both Smith exponents.
    first_real = 64*odd_moment(t, p, prec) % mod
    first_imag = -64*odd_moment(t, p, prec, True) % mod
    second_real = -12288*odd_moment(t*t, p, prec) % mod
    expected = [d-1, 2*d-1+valuation(3, p)]
    assert valuation(first_real, p) == valuation(first_imag, p) == d
    assert valuation(second_real, p) == 2*d+valuation(3, p)
    normalized_det = (-first_imag//p)*(second_real//p)
    assert valuation(normalized_det, p) == sum(expected)
    # Independent finite double sum for F, from odd-odd AP35 finite norm indices.
    for value, imag in ((t, False), (t, True), (t*t, False)):
        independent = 0
        for ell in range(1, 2*prec+1, 2):
            for m in range(1, (2*prec)//ell+1, 2):
                count = valuation(m, p)
                num = pow(value, ell*m, p**(prec+count))//p**count
                sign = -1 if imag and (ell*m) % 4 == 3 else 1
                independent += sign*ell**4*num*pow(m//p**count, -1, mod)
        assert independent % mod == odd_moment(value, p, prec, imag)
    print(f"lambda={a}/{c}, p={p}, t mod p^{prec}={t}, depth={d}, "
          f"log rows mod p^{prec}=({first_real},{first_imag}),({second_real},0), "
          f"unit-lattice Smith exponents={expected}.")


def quartic_branches():
    alpha, beta = -24, Q(252, 5)
    psi = alpha-beta
    half_moving = Q(alpha, 2)+beta
    assert psi+Q(31, 16)*half_moving == 0
    assert (-31*psi-half_moving)/32 == Q(567, 8)
    assert 516096 == 2*256*1008
    assert 2016 == 4*504 and 4032 == 4*1008
    from sympy import symbols, expand
    g, z = symbols("g z")
    r, high = (1-g)**2, (1+g)**2
    assert expand(r+high-2*(1+g*g)) == 0
    assert expand(r*high-(1-g*g)**2) == 0
    assert expand((z-r)*(z-high) - ((z-r)**2-4*g*(z-r))) == 0
    # Compare unsummed theta preimage counts on E_L[4] = (Z/4)^2.
    torsion = [(i,j) for i in range(4) for j in range(4)]
    ks = [(2,0),(0,2),(2,2)]
    def preimage(q, k):
        doubled = tuple(2*i%4 for i in q)
        return int(doubled in ((0,0),k) and q not in ((0,0),k))
    for q in torsion:
        doubled = tuple(2*i%4 for i in q)
        n = sum(c*preimage(q,k) for c,k in zip((-2,1,1),ks))
        target = (2,-1,-1)[ks.index(q)] if q in ks else (
            (-2,1,1)[ks.index(doubled)] if doubled in ks else 0)
        assert n == target
        imbalance = preimage(q,ks[1])-preimage(q,ks[2])
        sign_target = (0,-1,1)[ks.index(q)] if q in ks else (
            (0,1,-1)[ks.index(doubled)] if doubled in ks else 0)
        assert imbalance == sign_target
    # Separate direct arithmetic calculation of the resulting AP19 residues.
    raw_b = (Q(2,alpha)+1/beta)/3
    raw_br = raw_b-Q(1,alpha)
    assert 240-Q(495,2)*beta*raw_b == 504
    assert 240-Q(495,2)*beta*raw_br == Q(-63,4)
    for n in range(1, 25):
        p = 11
        u = p**(2*n)+1
        v = u+p**n
        a, b, c = v**4-u**4, u**4, v**4
        assert valuation(a,p) == n and a+b == c and 2*a < c
    from math import isqrt
    u, v = 122, 133
    a, b, c = v**4-u**4, u**4, v**4
    witnesses = (11,u*u+v*v,61,7)
    assert all(all(x % j for j in range(2,isqrt(x)+1)) for x in witnesses)
    depths = tuple(valuation(x,p) for x,p in zip((a,a,b,c),witnesses))
    assert depths == (1,1,4,4)
    for p, sign in ((witnesses[0],1),(witnesses[1],-1)):
        assert (u**2-sign*v**2) % p == 0
    assert 1008 * 4 * 4 == 16128
    print(f"Four-column Q witness {(a,b,c)}: primes {witnesses}, "
          f"depths {depths}, Kummer valuation determinant 16128.")
    print("Explicit quartic, opposite-label residues, 16 isogeny-fiber coefficients,"
          " and 24 members of the fixed Q(i) family checked.")


if __name__ == "__main__":
    quartic_branches()
    real_rows()
    integral_nodes()
    finite_test(96, 215, 3, 10)
    for n in (1, 2, 3):
        a = 11**(2*n)
        finite_test(a, 2*a+1, 11, 17)
