"""Independent exact interface tests for IR77 (not a proof of the external inputs).
Python 3 + SymPy. Deterministic. Run with assertions enabled.
"""
from fractions import Fraction as F
from itertools import product
from math import comb, isqrt
from random import Random
import sympy as sp


def profiles():
    rng = Random(77)
    tests = offsets = 0
    # Independently generate balanced profiles, arbitrary intervals and allowed monomials.
    for _ in range(24000):
        s = rng.randrange(2, 10)
        u = rng.randrange(1, 15)
        cap = rng.randrange(1, 12)
        old = [1] * s
        k = rng.randrange(s * (u * cap - 1) + 1)
        for i in range(k):
            old[i % s] += 1
        if k == s * (u * cap - 1):
            continue
        new = old[:]
        new[k % s] += 1
        lo = rng.randrange(s)
        hi = rng.randrange(lo + 1, s + 1)
        w = hi - lo
        ordered = sorted(range(lo, hi), key=lambda j: (-new[j], j))
        total = min(sum(new[lo:hi]), rng.randrange(w * cap * u + 1))
        # Randomize the distribution over variables, then use a different deterministic factorization.
        exps = [0] * u
        for _ in range(total):
            j = rng.choice([j for j in range(u) if exps[j] < w * cap])
            exps[j] += 1
        factors = [[0] * u for _ in range(w)]
        pos = 0
        for i, exponent in enumerate(exps):
            for k0 in range(exponent):
                factors[(pos + k0) % w][i] += 1
            pos += exponent
        assert [sum(f[i] for f in factors) for i in range(u)] == exps
        for idx, f in zip(ordered, factors):
            assert sum(f) <= new[idx]
            assert max(f) <= cap
        tests += 1
        # Any path in a conjugated offset omits the root of the matrix unit.
        # Check arbitrary subintervals (including the old positive prefix in multiplication).
        for start in range(lo, hi):
            for end in range(start + 1, hi + 1):
                for missing in range(start, end):
                    assert sum(new[start:end]) - new[missing] <= sum(old[start:end])
                    offsets += 1
                for cut in range(start, end):
                    for missing in range(cut, end):
                        assert sum(old[start:cut]) + sum(new[cut:end]) - new[missing] <= sum(old[start:end])
                        offsets += 1
    return tests, offsets


def rank(mat, p):
    A = [[int(a) % p for a in row] for row in mat]
    if not A: return 0
    r = 0
    for j in range(len(A[0])):
        k = next((k for k in range(r, len(A)) if A[k][j]), None)
        if k is None: continue
        A[r], A[k] = A[k], A[r]
        inv = pow(A[r][j], -1, p)
        A[r] = [x * inv % p for x in A[r]]
        for k in range(r + 1, len(A)):
            a = A[k][j]
            if a:
                A[k] = [(x-a*y) % p for x,y in zip(A[k],A[r])]
        r += 1
        if r == len(A): break
    return r


def matmul(A,B,p):
    return [[sum(a*b for a,b in zip(row,col)) % p for col in zip(*B)] for row in A]


def kron(A,B,p):
    return [[a*b % p for a in row for b in row2] for row in A for row2 in B]


def rank_tests():
    rng = Random(813)
    p = 101
    tests = 0
    for n,dim,outdim,labels in [(2,4,3,5),(3,3,2,4),(4,2,3,3)]:
        for rep in range(4):
            def mat(a,b): return [[rng.randrange(p) for _ in range(b)] for _ in range(a)]
            qdims = [rng.randrange(1,dim+1) for _ in range(n)]
            idims = [rng.randrange(1,min(outdim,dim)+1) for _ in range(n)]
            quot = [mat(q,dim) for q in qdims]
            allblocks=[]
            for i in range(labels):
                allblocks.append([(mat(outdim,dim),matmul(mat(outdim,qdims[j]),quot[j],p),matmul(mat(outdim,idims[j]),mat(idims[j],dim),p)) for j in range(n)])
            for pat in product(range(3),repeat=n):
                stack=[]
                for i in range(labels):
                    A=[[1]]
                    for j,k in enumerate(pat): A=kron(A,allblocks[i][j][k],p)
                    stack.extend(A)
                qbound=1
                ibound=1
                for j,k in enumerate(pat):
                    qbound*=qdims[j] if k==1 else dim
                    ibound*=idims[j] if k==2 else dim
                # The sharper bound pays the common quotient also inside each label.
                joint=1
                for j,k in enumerate(pat): joint*=qdims[j] if k==1 else idims[j] if k==2 else dim
                assert rank(stack,p)<=min(qbound,labels*joint)
                tests+=1
    return tests


def hermite_tests():
    x,z=sp.symbols('x z')
    cases = cleared = row_checks = congruences = 0
    for b,nu in product(range(2,5),range(1,4)):
        N=b*nu
        # Sampling matrix for divided Taylor coefficients at integer nodes.
        Phi=sp.Matrix([[comb(i,h)*j**(i-h) if i>=h else 0 for i in range(N)] for j in range(b) for h in range(nu)])
        inv=Phi.inv()
        shift=sp.Matrix([[comb(i,j)*z**(i-j) if i>=j else 0 for i in range(N)] for j in range(N)])
        R=(Phi*shift*inv).applyfunc(sp.expand)
        assert R.subs(z,0)==sp.eye(N)
        cases+=1
        for tau,t in [(2,7),(5,11),(12,-4),(-7,3)]:
            A=R.subs(z,sp.Rational(t,tau))*tau**(N-1)
            B=R.subs(z,-sp.Rational(t,tau))*tau**(N-1)
            assert A*B==sp.eye(N)*tau**(2*(N-1))
            for val in A:
                assert (sp.factorial(b)**(2*nu)*val).q==1
            cleared+=1
        # At ordinary node j, coefficient [Z^a] of the shifted row agrees
        # with binom(h+a,a) times the next row while h+a < nu.
        for j in range(b):
            for h in range(nu):
                for a in range(nu-h):
                    row=R.row(j*nu+h)
                    deriv=row.applyfunc(lambda y:sp.diff(y,z,a)/sp.factorial(a))
                    assert (deriv-comb(h+a,a)*R.row(j*nu+h+a)).applyfunc(sp.expand)==sp.zeros(1,N)
                    row_checks+=1
        for ell in [5,7]:
            if ell<=b: continue
            modulus=ell**3
            t=2; t0=t+ell*9
            A=sp.zeros(N)
            for a in range(3):
                A+=pow(t0-t,a,modulus)*R.applyfunc(lambda y:sp.diff(y,z,a).subs(z,t)/sp.factorial(a))
            diff=A-R.subs(z,t0)
            for val in diff:
                num,den=sp.fraction(val)
                assert int(den)%ell and int(num)%modulus==0
            assert A.det()==1
            # A common nonunit scaling on either side keeps congruence.
            for val in (ell**(N-1)*diff):
                num,den=sp.fraction(val)
                assert int(den)%ell and int(num)%modulus==0
            congruences+=1
    return cases, cleared, row_checks, congruences


def sqrt_interval(a):
    scale=10**100
    m=isqrt(a.numerator*scale**2//a.denominator)
    return F(m,scale),F(m+1,scale)


def geometry_tests():
    checks=0
    # Stronger curvature bound t^2/2, with rational outward rounding.
    for G in [2,3,11,101,10**9]:
        for t2 in [F(1),F(1,2),F(1,7),F(1,10**9),F(1,10**40)]:
            a=F(1,100)
            l,lh=sqrt_interval(1+t2)
            m,mh=sqrt_interval(G**2+t2)
            am,amh=sqrt_interval((1+a)**2+t2)
            z2,z2h=sqrt_interval(1+4*t2)
            gap=(l-1+m-G)/2
            gap_hi=(lh-1+mh-G)/2
            assert gap>=t2/6 and gap_hi<=t2/2
            assert lh-1+F(G,2)*(mh-G)<=5*gap
            assert lh+a-am<=gap/10
            assert (1+z2h)/2-l<=t2/2
            checks+=1
    return checks


if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    print('Balanced profile factorizations and omitted-root bounds:', profiles())
    print('Shared-quotient stacked rank cases:',rank_tests())
    print('Hermite cases, cleared inverse cases, row identities, Taylor congruences:',hermite_tests())
    print('Certified geometric comparisons:',geometry_tests())
    print('All checks passed; no external comparison theorem or asymptotic height inequality tested.')
