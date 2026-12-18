"""Exact congruence certificate for D_(2,4)=128; Python 3 standard library.
r[(a1,t1),...,(ak,tk)] is a coefficient of R on k distinct labels:
input has one h_ai on label i, and output is product h1(label i)^ti.
Simultaneous permutation of the pairs preserves this coefficient.
"""
from collections import Counter
from itertools import product
from math import gcd, prod
from functools import reduce

def compositions(n, k):
    if k == 0:
        if n == 0:
            yield ()
        return
    for i in range(1, n-k+2):
        for rest in compositions(n-i, k-1):
            yield (i,)+rest

def adams2(j):
    # A_2 h_j = [z^(2j)] H(z)H(-z), h_0=1
    terms = Counter()
    for a in range(2*j+1):
        terms[tuple(sorted(x for x in (a, 2*j-a) if x))] += (-1)**a
    return tuple((w, c) for w, c in terms.items() if c)

def row(source, target):
    """Expand selected coefficient of R A_2(prod h_j) - N·prod h_j."""
    out=Counter()
    for terms in product(*(adams2(j) for j in source)):
        coeff = prod(c for w,c in terms)
        labels = tuple(w for w,c in terms)
        # Separate every generator, then fold back inside its original group.
        for weights in product(*(compositions(t,len(w)) for w,t in zip(labels,target))):
            key = tuple(sorted(pair for w,e in zip(labels,weights) for pair in zip(w,e)))
            out[key] += coeff
    if all(j==1 for j in source) and tuple(source)==tuple(target):
        out[()] -= 1   # empty key denotes N
    return out

certificate = [
    (64, (1,3), (2,2)), (-16, (2,2), (2,2)),
    (-8, (1,1,2), (1,1,2)), (-64, (4,), (4,)),
    (3, (1,1,1,1), (1,1,1,1))]
out = Counter()
for coefficient,source,target in certificate:
    for key, value in row(source,target).items():
        out[key] += coefficient*value
ncoeff=out.pop(())
entry_gcd = reduce(gcd, out.values(), 0)
assert ncoeff == -3 and entry_gcd == 128
print(f"coefficient of N: {ncoeff}; gcd of all R-coefficients: {entry_gcd}")
