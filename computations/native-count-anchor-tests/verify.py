"""Exact arithmetic controls for the native count and literal section proof.

No finite sample of a Gaussian law is used. The analytic text proves the
actual score and positive-band assertions; this checker checks the rational
guards, the finite named-sign masks and concrete integer coefficient identities.
"""
from functools import reduce
from itertools import combinations, product
from fractions import Fraction as Q
from random import Random


def kron(u, v):
    return tuple(a*b for a in u for b in v)


def slack(sign, first, second, reading):
    j = len(first)
    x, y, l = reading
    return (sum(a*b for a,b in zip(sign, first+second))
            + x*sum(sign[:j]) + y*sum(sign[j:]) - l)


def count(sign, k1):
    return (sign[:k1].count(1), sign[k1:].count(1))


def sorted_word(first, second, pair):
    ret = []
    for xs, q in zip((first, second), pair):
        high = set(sorted(range(len(xs)), key=lambda i: (-xs[i], i))[:q])
        ret.extend(1 if i in high else -1 for i in range(len(xs)))
    return tuple(ret)


def subfamilies(m, h):
    for j in range(1, min(m,h)+1):
        yield from combinations(range(m), j)


guards = 0
for k in range(2, 73):
    d = Q(1, 48_000_000*(k+2))
    K = 4*(k+8)*d
    assert 6*d*Q(2,5) < Q(1,48000)
    assert K < Q(1,100)
    assert Q(5,24)-(Q(5*k,4)+6)*d > Q(33,32)*d
    for N in (10*(k+2), 10*(k+2)+1, 20*(k+2), 101*(k+2)):
        n = N-k-2
        assert Q(n,N) >= Q(9,10)
        assert Q(N,3)-n < 0
        assert 6+Q(13*N,10) > n+Q(17*N,100)+2
        assert Q(78,100)*(N-n)-Q(51,100)-K > 0
        guards += 7

rng = Random(2703)
sort_checks = family_checks = cost_checks = 0
for trial in range(360):
    k1 = rng.randint(1,4)
    k2 = 0 if trial%4==0 else rng.randint(1,4)
    first, second = [tuple(Q(rng.randint(-8,8),32) for _ in range(k))
                     for k in (k1,k2)]
    pairs = tuple(product(range(k1+1),range(k2+1)))
    words = tuple(product((-1,1), repeat=k1+k2))
    config = [tuple(Q(rng.randint(-32,32),32) for _ in range(3))
              for _ in range(rng.randint(1,8))]
    cap = rng.choice((Q(0), Q(3,64)))
    s = len(config)
    sh = {w:[slack(w,first,second,c) for c in config] for w in words}
    best = {p: sorted_word(first,second,p) for p in pairs}
    use = [set() for _ in config]
    for w in words:
        b = best[count(w,k1)]
        for actual, proposed in zip(sh[w],sh[b]):
            assert actual <= proposed
            sort_checks += 1
    for i in range(s):
        for p,w in best.items():
            if sh[w][i] > cap:
                use[i].add(p)
        assert use[i] == {count(w,k1) for w in words if sh[w][i] > cap}
    common = set.intersection(*use)
    assert common == {count(w,k1) for w in words if all(x>cap for x in sh[w])}
    h = 2 if not k2 else 4
    def feasible(index):
        return set.intersection(*(use[j] for j in index))
    subs = tuple(subfamilies(s,h))
    assert bool(common) == all(bool(feasible(sub)) for sub in subs)
    family_checks += 1
    for d1,d2 in ((1,0),(2,-3),(-2,1)):
        def cost(options):
            return min((d1*i+d2*j for i,j in options), default=float("inf"))
        assert cost(common) == max(cost(feasible(sub)) for sub in subs)
        for t in range(-2,5):
            fixed = {p for p in pairs if cost({p}) <= t}
            assert bool(common & fixed) == all(bool(feasible(sub)&fixed) for sub in subs)
            cost_checks += 1

z1,z2 = (Q(0),Q(0)),(Q(0),Q(0))
sq = tuple((Q(x,4),Q(y,4),Q(-3,4)) for x,y in product((-1,1),repeat=2))
words = tuple(product((-1,1), repeat=4))
square = [{w for w in words if slack(w,z1,z2,c)>0} for c in sq]
assert all(abs(slack(w,z1,z2,c))>=Q(1,4) for w in words for c in sq)
assert all(len(a)==15 for a in square)
assert len(set.union(*(set(words)-a for a in square)))==4
assert all(len(set.intersection(*(square[j] for j in ss)))==16-len(ss)
           for ss in subfamilies(4,4))
w0=(1,-1,1,-1)
assert w0 in set.intersection(*square)
oned=[{w for w in product((-1,1),repeat=2) if slack(w,z1,(),c)>0}
      for c in ((1,0,Q(1,2)),(-1,0,Q(1,2)))]
assert oned==[{(1,1)},{(-1,-1)}]

e1,e2,e3 = (1,0,0),(0,1,0),(0,0,1)
b1,b2,b3,m = (1,2,0),(1,1,1),(1,0,3),(1,3,3)
opts = {
    (0,1): ((-3,b1,False),(6,b2,True),(-2,b3,True)),
    (0,-1): ((1,e1,False),),
    (1,1): ((3,b2,False),(-2,e1,True)),
    (1,-1): ((3,e2,False),(1,b3,True)),
}
tensor_checks = 0
for k1,k2 in ((1,1),(2,2),(3,2)):
    kinds=(0,)*k1+(1,)*k2
    target=reduce(kron,(e1,)*k1+(m,)*k2)
    for w in product((-1,1), repeat=k1+k2):
        accum=[0]*len(target)
        pure=0
        for terms in product(*(opts[k,s] for k,s in zip(kinds,w))):
            coeff=reduce(lambda a,b: a*b,(z[0] for z in terms),1)
            tens=reduce(kron,(z[1] for z in terms))
            if not any(z[2] for z in terms):
                pure+=1
                assert abs(coeff)==3**(k2+w[:k1].count(1))
            for j,a in enumerate(tens):
                accum[j]+=coeff*a
            tensor_checks += 1
        assert pure==1 and tuple(accum)==target
print(f"CF: {guards:,} exact rational native residual and nuisance guards")
print(f"CF: {sort_checks:,} named-word sorting checks; {family_checks:,} count families; {cost_checks:,} fixed affine-cap checks")
print("CF: 4 essential true square readings retain a common literal anchor; one-count opposite example has none")
print(f"CF: {tensor_checks:,} exact integer tensor terms, one pure anchor per full line expansion")
