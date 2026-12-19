"""CP404: actual masks, full fixed-fibre read, physical and native clocks."""
from itertools import product
from random import Random

from check_literal_bit_pasting import W, P, E, word

decode = dict(zip((3, 5, 6, 9, 10, 12), "abcdef"))
names = {''.join(sorted(decode[x] for x in t)): j for j, t in enumerate(E)}
p, q = (0, 1, 2, 3), (0, 2, 1, 3)
labels = tuple(names[x] for x in ("cd", "be", "af"))
for g in ((0, 2, 1, 3), (0, 1, 3, 2), (0, 3, 2, 1)):
    p, q = tuple(g[i] for i in p), tuple(g[i] for i in q)
    labels = tuple(next(j for j, t in enumerate(E)
                        if t == {word(g, x) for x in E[l]}) for l in labels)
assert (p, q) == ((0, 1, 3, 2), (0, 3, 1, 2))
assert labels == tuple(names[x] for x in ("be", "cd", "af"))
for chart, label, k, slots in (
    (p, labels[0], 4, (1, 2)), (q, labels[0], 4, (1, 2)),
    (p, labels[1], 5, (0, 3)), (q, labels[2], 5, (0, 3)),
):
    assert tuple(W[chart].index(i) for i in P[chart][(label, k)]) == slots

def positive(i, label):
    return ''.join(sorted(decode[v] for v in E[label] if v & (8 >> i)))

assert [positive(2, j) for j in labels] == ['e', 'c', 'a']
assert [positive(3, j) for j in labels] == ['b', 'd', 'a']

EXPECT = {
    (2, 'old'): {11: (5, 8)},
    (2, 'embedded'): {22: (9, 15), 23: (9, 0), 25: (11, 0)},
    (2, 'saturated'): {22: (9, 15), 23: (10, 16)},
    (3, 'old'): {8: (5, 0), 9: (6, 0)},
    (3, 'embedded'): dict(zip((24, 27, 31, 34, 38, 41),
                             zip((13, 16, 20, 23, 27, 30), (0,)*6))),
    (3, 'saturated'): {e: (e-11, 0) for e in range(24, 30)},
}
NATIVE = {
    2: {22: (3, 1, 3), 23: (4, 1, 0), 25: (4, 1, 0)},
    3: dict(zip((24, 27, 31, 34, 38, 41),
                zip((4, 4, 5, 5, 6, 6), (1, 1, 2, 2, 3, 3), (0,)*6))),
}
LIMIT = 60

def ring_masks(p, kind):
    s = 1 if kind == 'old' else p
    if kind == 'embedded':
        # The unique monic V-coordinate index and its p-adic level.
        monic = {s*j+7*d: (j, d) for j in range(7) for d in range(10)}
        allows = lambda e: e in monic
    else:
        monic = {}
        allows = lambda e: e >= 0
    I = lambda k: {e for e in range(s*k, LIMIT) if allows(e-s*k)}
    v = 7 if p == 2 else 0
    J4 = {x+v for x in I(8) if x+v < LIMIT} | I(11)
    J5 = {x+v for x in I(10) if x+v < LIMIT} | I(12)
    return I, J4, J5, v, monic

def idealprod(A, B):
    return {a+b for a in A for b in B if a+b < LIMIT}

phase_tests = native_tests = 0
for (prime, kind), expected in EXPECT.items():
    I, J4, J5, v, monic = ring_masks(prime, kind)
    K = J4-J5
    assert set(expected) == K
    assert idealprod(I(4), J4) <= J5
    multiplier = I(7) | {u+v for u in I(4) if u+v < LIMIT}
    for clock in range(45):
        GW = {x for x in I(4) if x >= clock}
        GH = {x for x in I(7) if x >= clock}
        eW = K & idealprod(multiplier, GW)
        eH = K & idealprod(I(4), GH)
        for N in range(1, 45):
            assert eW & set(range(N)) == {e for e in K if e < N and
                                         clock < expected[e][0]}
            assert eH & set(range(N)) == {e for e in K if e < N and
                                         clock < expected[e][1]}
            phase_tests += 1
    if kind != 'embedded':
        continue
    for hw, ht, ho in product(range(8), repeat=3):
        GW = {x for x in I(4) if monic[x][1] >= hw}
        GH = {x for x in I(7) if monic[x][1] >= ht}
        out = {x for x in K if monic[x][1] < ho}
        eW = out & idealprod(multiplier, GW)
        eH = out & idealprod(I(4), GH)
        assert eW == {e for e in K if ho >= NATIVE[prime][e][0] and
                                     hw < NATIVE[prime][e][1]}
        assert eH == {e for e in K if ho >= NATIVE[prime][e][0] and
                                     ht < NATIVE[prime][e][2]}
        native_tests += 1

# Exhaust each sampled affine fibre of the polynomial in independently
# varied singles/tag tails. This scalar control tests the general algebra;
# the separate monic test above determines the actual ideal images.
rng = Random(404)
for m in (4, 8, 9):
    divisors = [d for d in range(1, m+1) if m % d == 0]
    for _ in range(144):
        a,b,T,S = [rng.randrange(m) for __ in range(4)]
        ps = [range(0,m,rng.choice(divisors)) for __ in range(4)]
        k = rng.choice(divisors)
        P0 = a*S+b*T-2*a*b
        direct = {((a+u)*(S+s)+(b+v)*(T+t)-2*(a+u)*(b+v)-P0) % k
                  for u,v,t,s in product(*ps)}
        expanded = {((S-2*b)*u+(T-2*a)*v-2*u*v+(a+u)*s+(b+v)*t) % k
                    for u,v,t,s in product(*ps)}
        c0,c1,c2,c3 = (not any((coef*t) % k for t in V)
                       for coef,V in zip((S-2*b,T-2*a,b,a),ps))
        c4,c5,c6 = (not any(coef*x*y % k for x,y in product(ps[i],ps[j]))
                    for coef,i,j in ((1,0,3),(1,1,2),(-2,0,1)))
        assert direct == expanded and (direct == {0}) == (
            c0 and c1 and c2 and c3 and c4 and c5 and c6)

# Actual dyadic coefficient CRT and the nonsubgroup fibre. One factor
# with irreducible z^4+z+1 suffices for the count, since the two CRT factors
# are independently read and are isomorphic copies of F_16.
def poly2(a,b):
    v = 0
    for i in range(b.bit_length()):
        if b >> i & 1:
            v ^= a << i
    return v

assert poly2(0b10011,0b11001) == sum(1 << i for i in (0,1,3,4,5,7,8))

def mul16(a,b):
    v = poly2(a,b)
    for i in range(v.bit_length()-1,3,-1):
        if v >> i & 1:
            v ^= 0b10011 << (i-4)
    return v

A16 = range(16)
two = {(a,mul16(a,b)) for a,b in product(A16,repeat=2)}
three = {(a,mul16(a,b),mul16(a,b1)^mul16(a1,b))
         for a,b,a1,b1 in product(A16,repeat=4)}
assert len(two) == 1+15*16 and {(1,0),(1,1)} <= two and (0,1) not in two
assert three == {(a,u,v) for (a,u),v in product(two,A16)}

# Check literal products in U^7=6 with full cyclotomic coefficients. Use
# Phi_15=z^8-z^7+z^5-z^4+z^3-z+1, represented in the seven U slots.
PHI = (1,-1,0,1,-1,1,0,-1)
def physical(p, h):
    q = p**h
    def add(a,b):
        return tuple(tuple((a[i][j]+b[i][j])%q for j in range(8)) for i in range(7))
    def sc(k,a):
        return tuple(tuple(k*x%q for x in lane) for lane in a)
    def term(u,z=0,c=1):
        n,j = divmod(u,7)
        assert 0<=z<8
        return tuple(tuple(c*6**n%q if (i,k)==(j,z) else 0 for k in range(8))
                     for i in range(7))
    def mul(a,b):
        rows = [[0]*15 for _ in range(7)]
        for i,j in product(range(7),repeat=2):
            c,r = divmod(i+j,7)
            for x,y in product(range(8),repeat=2):
                rows[r][x+y] += 6**c*a[i][x]*b[j][y]
        for row in rows:
            for d in range(14,7,-1):
                for k,v in enumerate(PHI):
                    row[d+k-8] -= row[d]*v
        return tuple(tuple(c%q for c in r[:8]) for r in rows)
    def phi(a,b,T,S):
        return add(mul(a,S),add(mul(b,T),sc(-2,mul(a,b))))
    def support(a):
        live = set()
        for j,row in enumerate(a):
            for c in row:
                while c:
                    v=0
                    while c%p==0:
                        c//=p
                        v+=1
                    # only leading position of this individual coefficient
                    live.add(j+7*v)
                    break
        return live
    return add,sc,term,mul,phi,support

# Sat allows phase 9 of a and phase 15 of T, both absent in the embedded
# shifted dyadic rails. Highest triadic coefficient is genuinely nonreduced.
add,sc,term,mul,poly,support = physical(2,6)
zero = term(0,c=0)
assert support(poly(term(9),zero,zero,term(14))) == {23}
assert support(poly(zero,term(8),term(15),zero)) == {23}
assert support(poly(zero,term(8),term(14),zero)) == {22}
assert support(poly(term(8),term(8),zero,term(14))) == {22,23}
add,sc,term,mul,poly,support = physical(3,7)
zero = term(0,c=0)
eps = add(term(0,5),term(0,0,-1))
assert support(eps) == {0} and all(e>=7 for e in support(mul(eps,eps)))
hidden = mul(eps,term(15,c=9))
assert support(hidden) == {29}
assert support(poly(hidden,term(12),zero,zero)) == {41}
assert 41 not in EXPECT[3,'saturated']
print(f'CP404: actual carried masks, {phase_tests} inherited and {native_tests} '
      'native clocks, 432 exact fixed fibres, CRT image, and actual monic '
      'dyadic/triadic product witnesses passed.')
