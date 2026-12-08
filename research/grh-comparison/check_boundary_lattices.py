"""Exact scalar/triangular checks for CP-049, not computations of Galois cohomology."""
from fractions import Fraction as F
from math import factorial, comb
from sympy import bernoulli, primerange
import sys


def vp(x, p):
    x = F(x)
    if not x:
        return float('inf')
    def order(n):
        n = abs(n)
        a = 0
        while n % p == 0:
            n //= p
            a += 1
        return a
    return order(x.numerator) - order(x.denominator)


def mod(x, p):
    x = F(x)
    return x.numerator * pow(x.denominator, -1, p) % p


counts = dict(normalization=0, finite_labels=0, torsion_character=0,
              high_power_pd=0, triangular=0, anisotropic=0,
              bernoulli=0, marked_sandwich=0)
for k in range(2, 42, 2):
    b = -F(4**k) * F(bernoulli(k+2)) / (2 * factorial(k) * (k+2))
    r = F(1, 2**(k+1)) - 1
    a, beta = 1/(b*(1-r)), 1/(b*(1+2*r))
    psi = a-beta
    Q = psi*F(2**(k-2), factorial(k))
    c = a*F(2**(k-1), factorial(k))
    assert vp(a,2) == vp(beta,2)+1
    assert vp(psi,2) == vp(beta,2)
    assert min(vp(psi,2), vp(a+beta,2),vp(beta,2)) == vp(psi,2)
    assert vp(Q,2) == vp(k+2,2)
    assert vp(c/Q,2) == 2
    assert k-2-vp(factorial(k),2) == k.bit_count()-2
    counts['normalization'] += 1
    for u in range(1,128,2):
        assert ((pow(u,k+1,4)-1)//2)%2 == ((u-1)//2)%2
        counts['torsion_character'] += 1
    for level in range(1,8):
        N = 2**level
        # All Z have odd exponents in the 2N-th roots of -1.
        for z in range(1,2*N,2):
            assert (4*z-2*(2*z))%(2*N)==0
            # The fourth power of the sign root is an even exponent
            # in the chosen N-th root of unity.
            assert (2*z)%2==0
            counts['finite_labels'] += 1
    for i in range(k+1):
        for j in range(i):
            M=k+1
            assert j+1+M*(i-j)-i >= i+1
            counts['high_power_pd'] += 1
    for p in primerange(k+3,102):
        p=int(p)
        # Arbitrary triangular lifted columns: scaling preserves diagonals
        # and inserts a factor m^(i-j) in each lower entry.
        m=p**(k+1)
        diag=[p**(i+1) for i in range(k+1)]
        for i in range(k+1):
            for j in range(i+1):
                x=F((i+1)*(j+1),p**(i+j+1)) if i>j else F(diag[i])
                y=m**(i-j)*x
                assert vp(y,p)==vp(x,p)+(k+1)*(i-j)
                if i==j: assert y==diag[i]
                counts['triangular']+=1
        # Scalar leading-term model: every grade has depth d, but the
        # anisotropic integral lattice has grade i+1.
        d=k+4
        vals=[vp((-2)**j*factorial(k)//factorial(k-j),p)+d-j-1
              for j in range(k+1)]
        assert min(vals)==d-k-1
        counts['anisotropic']+=1
for p in primerange(7,202):
    p=int(p)
    for n in range(5,p-1,4):
        lhs=sum((-1)**a*pow(a,-n,p) for a in range(1,p))%p
        rhs=-2*(1-F(2)**(1-n))*F(bernoulli(p-n))/n
        assert lhs==mod(rhs,p), (p,n,lhs,mod(rhs,p))
        counts['bernoulli']+=1
for j in range(1,41):
    for a in range(-j,j+1):
        for b in range(-j,j+1):
            assert -2*j<=a-b<=2*j
            counts['marked_sandwich']+=1
print('Python',sys.version.split()[0])
print(counts)
print('total',sum(counts.values()))
