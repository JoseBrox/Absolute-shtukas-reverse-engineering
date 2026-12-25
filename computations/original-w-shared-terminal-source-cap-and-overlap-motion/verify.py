from fractions import Fraction as F
from itertools import product

# Exact normalized physical margins, no sampled Gaussian transition.
sigma = F(1)
Delta = F(1, 48000)
eps = Delta / 1000
r = eps / 4
assert 2 * F(157, 50) > F(25, 4)
assert 1 / (2 * F(22, 7) * F(11, 4)) > F(23, 100)**2
assert F(4, 5) * F(23, 100) > F(1, 6)
assert F(5, 12) - Delta/2 > F(1, 3)
assert F(23, 100) > 4*F(9, 160)
assert F(1, 45) == F(1, 3) / 15
assert F(2, 3) == 2 / F(3)
assert (F(2, 3)*7+2)/F(2, 3) == 10
assert 2*45*20 == 1800 < 2000

guards = 0
for ratio in (F(1, 65), F(1, 80), F(1, 128), F(1, 500), F(1, 1000)):
    delta = ratio*r
    d = delta/32
    theta_grid = d/4
    sstar = delta/16
    a1,a2,a3,a4 = -5*r/2,r/2,-3*r/2-delta,r/2+delta
    assert a1<a3<a2<a4
    assert sstar/4+3*r/8 < Delta/2
    assert theta_grid < F(1,100)
    for eta in (delta/17, delta/32, delta/100):
        assert r-sstar > eta/8
        assert eta < delta/16 and eta/8 < delta/128
        for sign in (-1, 0, 1):
            tau = -sstar + sign*eta/8
            Apl, Apr = a1-tau, a2+tau
            Al, Ar = a3-tau, a4+tau
            assert Apl<Al<Apr<Ar
            assert Al-Apl == r-delta > delta
            assert Ar-Apr == delta and Apr-Al == 2*r+delta+2*tau
            assert Al < -r/2-r/8 < -r/2+r/8 < Apr
            assert tau < -sstar/4 < sstar/4 < -tau
            assert -2*tau <= 9*delta/64
            assert (F(2, 5)*(-2*tau)) <= 9*delta/160
            assert F(4, 5)+max(abs(Apl),abs(Ar))<1
            guards += 1

# Small independent controls of both quotient presentations and layer shift.
# These integer matrices are ONLY algebra tests, not the native projection.
cases = 0
for (prime, depth) in ((2,1),(2,2),(2,3),(3,1),(3,2),(3,3),(7,1),(7,2)):
    m = prime**depth
    j = depth - (prime == 3)
    q = prime**j
    for blocks in (
        ((1,0),(0,1),(1,0)),
        ((1,1),(0,1),(1,2)),
        ((3,2),(3,6),(4,1)),
        ((0,1),(1,2),(0,1)),
    ):
        def value(z, row, mod):
            return sum(a*b for a,b in zip(z,row)) % mod
        forms = lambda z,mod: tuple(value(z, row, mod) for row in blocks)
        actual = {tuple(3*t % m for t in forms(z,m)) for z in product(range(m), repeat=2)}
        o = {b for a,b,c in actual}
        left = {(a,b) for a,b,c in actual}
        right = {(b,c) for a,b,c in actual}
        counts = sum(sum(b0==b for a,b0 in left)*sum(b0==b for b0,c in right) for b in o)
        S = list(product(range(q),repeat=2))
        ka, kb, ko = set(),set(),set()
        for z in S:
            a,b,c = forms(z,q)
            if not b:
                ko.add(z)
                if not a:
                    kb.add(z)
                if not c:
                    ka.add(z)
        ksum = {((x+u)%q,(y+v)%q) for x,y in ka for u,v in kb}
        assert counts * len(ksum) == len(actual)*len(ko)
        assert len(ko)*len(o)==len(S)
        assert counts >= len(actual) and counts <= len(actual)*len(S)//len(o)
        if j==0:
            assert counts==len(actual)==1
        cases += 1
print(f"EE actual same-selector shifted-X rational guards: {guards}")
print("EE true width upper 9/64; capacity 9/160 < (23/100)/4")
print("EE common native overlap seed: 1/45 <= lambda <= 2/3; standardized argument <= 10")
print(f"EE independent paid/kernel-sum algebra controls: {cases}")
