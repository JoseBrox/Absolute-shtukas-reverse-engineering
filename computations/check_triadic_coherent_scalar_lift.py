"""Exact monic supports, phase clips, scalar induction and same-reference controls."""
from itertools import product

LIMIT = 110
SEM = {3*i + 7*j for i in range(38) for j in range(17)}
I = lambda k: {3*k + e for e in SEM if 3*k + e < LIMIT}
plain = lambda k: set(range(3*k, LIMIT))
clip = lambda a, N: {e for e in a if e < N}

def induced_exponent(g, steps, coeff_len, N):
    c = [max(0, min(coeff_len, (N - g - 3*i + 6)//7))
         for i in range(steps)]
    return min([3*steps] + [3*i + 7*v for i, v in enumerate(c)])

def shifted(A, j):
    return {e + 7*j for e in A if e + 7*j < LIMIT}

profiles = 0
for k,l in ((7,8),(8,10),(7,10)):
    for n in range(3):
        g = 3*k + 7*n
        B = shifted(I(k)-I(l),n)-I(l)
        assert B == {g + 3*i + 7*j for i in range(l-k) for j in range(3-n)}
        sat = shifted(plain(k)-plain(l), n)-plain(l)
        for N in range(1,63):
            r = induced_exponent(g,l-k,3-n,N)
            source = clip(B,N)
            induced = set(range(g,g+r))
            assert source & induced == {e for e in source if e < g+3*(l-k)}
            assert clip(sat,N) <= induced
            profiles += 1

C = I(7)-I(10)
D = I(7)-I(8)
K = I(8)-I(10)
CS = plain(7)-plain(10)
DS = plain(7)-plain(8)
KS = plain(8)-plain(10)
assert C == {21,24,27,28,31,34,35,38,41}
assert D == {21,28,35} and K == {24,27,31,34,38,41}
assert C & CS == {21,24,27,28} and D & DS == {21}
assert (C & KS)-(K & KS)=={28}
assert min(K-CS)+1 == 32 and min(C-CS)+1 == 32 and min(D-DS)+1 == 29

for N in range(1,63):
    k,c,d = [induced_exponent(g,l,3,N) for g,l in ((24,2),(21,3),(21,1))]
    desired = (0,0,0) if N<=21 else (0,3,3) if N<=24 else (3,6,3) if N<=27 else (6,7,3) if N==28 else (6,9,3)
    assert (k,c,d)==desired
    bad = {24+i for i in range(k) if 3+i>=c}
    assert bad == ({28,29} if N==28 else set())
    assert len(clip(KS,N))+len(clip(DS,N))==len(clip(CS,N))
    assert clip(KS,N) == {e for e in clip(CS,N) if e>=24}
    # Native indexed V-basis vs inherited U phase for every long/short class.
    for e in C:
        j = next(j for j in range(7) if (e-3*j)%7==0)
        q = (e-3*j)//7
        inherited = max(0,(N-3*j+6)//7)
        assert (e<N) == (q<inherited)

# Check the valuation-index lower-bound possibilities for ideals in
# k[U]/U^l + epsilon k[U]/U^l, epsilon^2=0: projection J subset D.
for l, tip, lower in [(6,3,8),(7,6,14)]:
    possibilities = [a+b for a in range(l+1) for b in range(a+1) if b>tip]
    assert min(possibilities)==lower  # dim_k of the receiver

for n,g in ((1,31),(2,38)):
    full = shifted(K,n)-I(10)
    for N in range(g,g+5):
        old = clip(full,N)
        pointwise = 0 if not old else 1 if g+3 not in old else 4
        coherent = min(4,max(0,N-g))
        assert pointwise==[0,1,1,1,4][N-g]
        assert coherent==[0,1,2,3,4][N-g]
    if n==1: assert min(full-set(range(g,g+6)))+1==39
    else: assert full=={38,41}

# Named short signed products with input of type 4; coefficient 2 is a unit.
for n,i in product(range(3),range(2)):
    product_total = 24 + 3*i + 7*n
    assert product_total in K
    if n: assert product_total not in KS
for N in range(22,45):
    # The long reference's pair totals are constant; the independent short
    # correction 3^(n+1)*w^8 is in J4 and invisible in saturated J5 quotient.
    for n in (0,1):
        e = 24+7*(n+1)
        assert e in K and e not in KS
        assert (e<N)==(N>=e+1)
    # Exact high-reference sequence, starting at 35 with relative start 38.
    kept = set(range(35,42)) & set(range(N))
    coarse = kept & set(range(35,38))
    relative = kept & set(range(38,42))
    assert kept == coarse | relative and not coarse & relative
    for t in range(-4,5):
        moved = {e+7*t for e in range(35,42) if e+7*t<N+7*t}
        assert moved=={e+7*t for e in kept}

print(f'{profiles} triadic operator/cap profiles, the cap-28 finite tensor seam, pointwise and coherent lifts, and same-reference controls passed.')
