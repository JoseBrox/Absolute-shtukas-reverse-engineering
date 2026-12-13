"""CP-H08 exact diagnostics. The proofs use no numerical period evaluations.
Python 3; SymPy for rational polynomial identities, primality, and number fields.
"""
from fractions import Fraction as Q
from math import gcd, prod
import sympy as s
from sympy.polys.numberfields import round_two

# Actual power-basis trace controls in non-Galois cubic fields.
# For these small cases use exact maximal-order discriminants; do not infer
# the universal short-basis theorem from these tests.
x=s.symbols('x')
for D in (2,3,5,7,10,35):
    F=s.Poly(x**3-D,x)
    assert F.is_irreducible
    ZK,disc=round_two(F)
    # The elements 1,alpha,alpha^2 have maximum house D^(2/3).
    assert D**2<=abs(int(disc))
    C=s.Matrix([[0,0,D],[1,0,0],[0,1,0]])
    R=int(s.prod(list(s.factorint(D))))
    # m=1+alpha reduces to 1 at all residue primes over p|D.
    # The tested basis lies in the maximal order; trace divisibility is exact.
    m=s.eye(3)+C
    for a in range(3):
        y=C**a
        assert int(s.trace((m-s.eye(3))*y))%R==0
    assert 3*s.trace(m*C**2)-s.trace(m)*s.trace(C**2)==9*D
    print('cubic',D,'field discriminant',disc,'tested trace numerator',9*D)

# Pell modular arithmetic avoids factoring large terms. eps=3+2sqrt2.
def mul(a,b,mod):
    v=(a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
    return tuple(c%mod for c in v) if mod else v

def eps(n,mod=0):
    a=(1,0); b=(3,2)
    while n:
        if n&1:a=mul(a,b,mod)
        n//=2
        if n:b=mul(b,b,mod)
    return a

def primitive_at(k,p):
    # For p odd, epsilon^2 belongs to the norm-one group over F_p.
    if p<k-1 or not s.isprime(p):return False
    if eps(2*k,p)!=(1,0):return False
    return all(eps(2*(k//q),p)!=(1,0) for q in s.factorint(k))

# All divisors >30 of these modest indices: explicit order witnesses by
# a bounded prime search, not an asserted algorithmic bound in the theorem.
for n in (105,210,315,945):
    ds=[int(k) for k in s.divisors(2*n) if k>30]
    witnesses={}
    for k in ds:
        # p = +/-1 mod k; test both possibilities.
        for a in range(1,10001):
            for p in (a*k-1,a*k+1):
                if primitive_at(k,p):
                    witnesses[k]=p;break
            if k in witnesses:break
        # A bounded search need not find a witness; the proof uses the
        # classical primitive-divisor theorem, not this cutoff.
    assert len(set(witnesses.values()))==len(witnesses) and witnesses
    for k,p in witnesses.items():
        assert eps(2*n,p)[1]==0
        assert eps(n,p)[0]*eps(n,p)[1]%p==0
    assert prod(witnesses.values())>=prod(k-1 for k in witnesses)
    print('Pell index',n,'distinct primitive witnesses',len(witnesses),'tau(2n)',s.divisor_count(2*n),'searched indices',len(ds),'witnesses',witnesses)

# One explicit step of the recursive low-dyadic construction. No maximal
# factorization of XY is used. Check the power-part divisibility mod p^v.
p0=next(p for a in range(1,10001) for p in (210*a-1,210*a+1) if primitive_at(210,p))
b=105*p0
assert s.isprime(p0) and gcd(105,p0)==1
for n in (b,b*b):
    for p,a in s.factorint(n).items():
        X,Y=eps(n,p**(a+1));assert X*Y%p**(a+1)==0
    for p in (13,31):
        a=s.factorint(n).get(p,0);X,Y=eps(n,p**(a+2));assert X*Y%p**(a+2)==0
    X,Y=eps(n,16);assert Y%4==2
    print('low-dyadic seed extension',n,'new prime',p0,'certified Z multiple',403*n)

# One-boundary rational menu: exact flat-frame connection formula.
z=s.symbols('z'); A=(1+z)**3;B=2*(1+3*z*z)
T=A/B;P=(1+z)/2
assert s.cancel(P-A*(s.diff(A,z)-s.diff(B,z))/(s.diff(A,z)*B-A*s.diff(B,z)))==0
assert s.cancel((P-T)*s.diff(T,z)/(T*(T-1))-s.diff(B,z)/B)==0
assert s.diff(T,z).subs(z,0)==Q(3,2) and s.diff(P,z)==Q(1,2)
assert s.degree(A,z)==3 and s.degree(B,z)==2
print('IR30 one-boundary connection and first orders verified: d=3, e=r=1')
# A second synthetic rational map with both local orders two at z=0.
# Composition by z^2 gives degree six and demonstrates the ramification rule.
A2=A.subs(z,z*z);B2=B.subs(z,z*z);T2=A2/B2;P2=P.subs(z,z*z)
assert s.cancel((P2-T2)*s.diff(T2,z)/(T2*(T2-1))-s.diff(B2,z)/B2)==0
assert s.diff(T2,z).subs(z,0)==0 and s.diff(T2,z,2).subs(z,0)==3
assert s.diff(P2,z).subs(z,0)==0 and s.diff(P2,z,2).subs(z,0)==1
print('composed menu: d=6, e=r=2 (local ramification control only)')
