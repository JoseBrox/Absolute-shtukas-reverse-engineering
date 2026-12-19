"""CP405: named carry, eligible quadratic products and exact cap controls."""
from itertools import product

from check_literal_bit_pasting import W, P, E, word

decode = dict(zip((3, 5, 6, 9, 10, 12), "abcdef"))
names = {''.join(sorted(decode[x] for x in t)): j for j, t in enumerate(E)}
p, q = (0, 1, 2, 3), (0, 2, 1, 3)
initial = tuple(names[x] for x in ("cd", "be", "af"))
labels = initial
for g in ((0, 2, 1, 3), (0, 1, 3, 2), (0, 3, 2, 1)):
    p, q = tuple(g[i] for i in p), tuple(g[i] for i in q)
    labels = tuple(next(j for j, pair in enumerate(E)
                        if pair == {word(g, x) for x in E[l]}) for l in labels)
assert (p, q) == ((0, 1, 3, 2), (0, 3, 1, 2))
assert labels == (initial[1], initial[0], initial[2])
for chart, label, k, slots in (
    (p, labels[0], 4, (1, 2)), (q, labels[0], 4, (1, 2)),
    (p, labels[1], 5, (0, 3)), (q, labels[2], 5, (0, 3)),
):
    assert tuple(W[chart].index(i) for i in P[chart][(label, k)]) == slots

# Modular analogues of C -> D with nilpotent w. The calculation does
# not assume that C, D or their common coefficient ring is a field.
for prime, exponent in product((2, 3), (1, 2, 3)):
    n = prime**exponent
    for coarse in (1, prime**(exponent-1), n):
        for x,l,r in product(range(n),repeat=3):
            old = (x-r)%coarse == (prime*l-r)%coarse == 0
            new = (l-r)%coarse == (prime*x-r)%coarse == 0
            same = x%coarse == l%coarse == r%coarse == 0
            assert (old and new) == same
            assert (old and new and (prime*l-r)%n == (prime*x-r)%n == 0
                    ) == (same and (prime*l-r)%n == (prime*x-r)%n == 0)

E_PHASE = {
    (2, 'old'): ({},{}),
    (2, 'embedded'): ({23:11,25:13},{25:9}),
    (2, 'saturated'): ({23:11},{}),
    (3, 'old'): ({8:6,9:7},{9:5}),
    (3, 'embedded'): ({24:16,27:19,31:23,34:26,38:30,41:33},
                       {27:13,34:20,41:27}),
    (3, 'saturated'): ({x:x-8 for x in range(24,30)},
                        {27:13,28:14,29:15}),
}
# e : (output depth, minimum input depth). H uses old-long physical record;
# W uses old-short physical record. These are native O[V] depths.
E_NATIVE = {
    2: ({23:(4,1),25:(4,1)},{25:(4,1)}),
    3: ({24:(4,1),27:(4,1),31:(5,2),34:(5,2),38:(6,3),41:(6,3)},
        {27:(4,1),34:(5,2),41:(6,3)}),
}
limit = 70
def prodmask(A, B):
    return {a+b for a in A for b in B if a+b<limit}

phase_cases = native_cases = 0
for (prime,kind),(eh,ew) in E_PHASE.items():
    s = 1 if kind == 'old' else prime
    v = 7 if prime == 2 else 0
    mono = {s*j+7*d: (j,d) for j in range(7) for d in range(12)}
    supp = set(mono) if kind == 'embedded' else set(range(limit))
    I = lambda k: {x+s*k for x in supp if x+s*k<limit}
    J4 = {x+v for x in I(8) if x+v<limit} | I(11)
    J5 = {x+v for x in I(10) if x+v<limit} | I(12)
    H = ({x+v for x in I(8)} & set(range(limit))) - J5
    W0 = {x+s for x in H if x+s<limit} - J5
    assert H == set(eh) and W0 == set(ew)
    assert prodmask(I(4),J4) <= J5 and {e+2*s for e in H}-J5 == set()
    for M in range(46):
        LL = {x for x in I(4) if x+s>=M}
        AA = {x for x in I(4) if x>=M}
        blindH = H & {e+v for e in prodmask(I(4), LL)}
        blindW = W0 & {e+s+v for e in prodmask(I(4), AA)}
        for N in range(1,46):
            assert {e for e in blindH if e<N} == {e for e in eh if e<N and M<eh[e]}
            assert {e for e in blindW if e<N} == {e for e in ew if e<N and M<ew[e]}
            phase_cases += 1
        assert {e+s for e in H if e>=M and e+s in W0} == {
            e for e in W0 if e>=M+s}
    if kind == 'embedded':
        hn,wn = E_NATIVE[prime]
        for M,N in product(range(8),repeat=2):
            LL = {x for x in I(4) if mono[x+s][1]>=M}
            AA = {x for x in I(4) if mono[x][1]>=M}
            blindH = H & {e+v for e in prodmask(I(4),LL)}
            blindW = W0 & {e+s+v for e in prodmask(I(4),AA)}
            assert {e for e in blindH if mono[e][1]<N} == {
                e for e,(o,i) in hn.items() if N>=o and M<i}
            assert {e for e in blindW if mono[e][1]<N} == {
                e for e,(o,i) in wn.items() if N>=o and M<i}
            native_cases += 1

# Test both distinct unequal-cap observations on exact finite additive
# chains. Here w is multiplication by p, H=Z/p^h, W=wH.
cap_cases=0
for p,h in product((2,3),(1,2,3)):
    n=p**h
    HA=range(n)
    WA=range(0,n,p)
    for a,b,c,d in product([p**j for j in range(h+1)],repeat=4):
        # Common-cap discrepancy. No splitting hypothesis in the count.
        disp = {((g+k)%a,k%b,g%c) for g,k in product(HA,WA)}
        extra = {(g+k)%a for g,k in product(HA,WA) if g%c==k%b==0}
        assert len(disp) == len({g%c for g in HA})*len({k%b for k in WA})*len(extra)
        # Separate once- and two-route reports, d is the high two-route cap.
        actual = {((k-p*g)%a,k%b,(-p*g)%c,g%d) for g,k in product(HA,WA)}
        u,v = max(a,b),max(min(a,b),c)
        exact = {(k%u,g%d,(p*g)%v) for g,k in product(HA,WA)}
        assert len(actual) == len(exact)
        for g,k in product(HA,WA):
            z=p*g
            first = (k if a<=b else k-z)%u
            expected=(first,g%d,z%v)
            old=((k-z)%a,k%b,(-z)%c,g%d)
            if a<=b:
                new=(expected[0]%b-expected[2])%a,expected[0],(-expected[2])%c,expected[1]
            else:
                new=expected[0],(expected[0]+expected[2])%b,(-expected[2])%c,expected[1]
            assert old == new
        cap_cases += 1

# Integral wordwise product witnesses in the seven-slot U-order. Set the
# other two full physical pairs to zero; then each factor is an actual E
# section before/after reset. Supports below are the first nonzero phases.
def eigen(p,h):
    q=p**h
    def mono(k,c=1):
        m,j=divmod(k,7)
        return tuple(c*6**m%q if r==j else 0 for r in range(7))
    def add(a,b):
        return tuple((x+y)%q for x,y in zip(a,b))
    def sc(k,a):
        return tuple(k*x%q for x in a)
    def mul(a,b):
        d=[0]*7
        for i,j in product(range(7),repeat=2):
            m,k=divmod(i+j,7)
            d[k] += a[i]*b[j]*6**m
        return tuple(x%q for x in d)
    def lead(a):
        s=[]
        for j,c in enumerate(a):
            if c==0:
                continue
            d=0
            while c%p==0:
                c//=p
                d+=1
            s.append(j+7*d)
        return min(s,default=None)
    return mono, add, sc, mul, lead

def check_actual(prime,s,c,e0,e1):
    m,add,sc,mul,lead=eigen(prime,8)
    w=m(s)
    a=m(4*s)
    b=m(4*s,c)
    signedA=(a,sc(-1,a))
    signedB=(b,sc(-1,b))
    raw=tuple(mul(i,j) for i,j in zip(signedA,signedB))
    up=tuple(mul(w,i) for i in raw)
    up2=tuple(mul(w,i) for i in up)
    assert lead(add(*raw))==e0 and lead(add(*up))==e1
    # Degree-two conversion of the actual old left product returns raw.
    source=tuple(mul(mul(w,i),mul(w,j)) for i,j in zip(signedA,signedB))
    assert up2==source
    # Single-tick vs double-tick raw and tag discrepancies.
    assert lead(add(raw[0],sc(-1,up[0])))==lead(raw[0])
    assert lead(add(up[0],sc(-1,up2[0])))==lead(up[0])
    return e0,e1

assert check_actual(2,2,1,23,25)==(23,25)
assert check_actual(3,3,9,38,41)==(38,41)
print(f'CP405: actual named carry, {phase_cases} physical and {native_cases} '
      f'native phase cases, {cap_cases} unequal joint receivers, and '
      'actual signed quadratic witnesses passed.')
