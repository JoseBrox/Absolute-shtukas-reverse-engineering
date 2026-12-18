"""Enumerate the two physical tables and controlled-swap witnesses. Python 3."""
from collections import Counter
from itertools import product

letters = tuple(product(range(2), repeat=4))
def P(x):
    return 'merged' if x[0] else ('singleton', x[1])
def Q(x):
    return 'merged' if x[2] else ('singleton', x[3])
def E(x):
    return x[0] == x[2] == 1
def S(x):
    i,j,k,l=x
    return (i,k,j,l) if i else x
def T(x):
    i,j,k,l=x
    return (l,j,k,i) if k else x
def table(mark):
    c=Counter((E(x),mark(x)) for x in letters)
    return [[c[flag,cell] for cell in ('merged',('singleton',0),('singleton',1))]
            for flag in (True,False)]
assert set(map(S,letters))==set(map(T,letters))==set(letters)
for x in letters:
    assert S(S(x))==T(T(x))==x
    assert P(S(x))==P(x) and Q(T(x))==Q(x)
    assert E(x)==(S(x)[0]==S(x)[1]==1)==(T(x)[2]==T(x)[3]==1)
    assert E(x)==(P(x)==Q(x)=='merged')
for mark in (P,Q):
    assert table(mark)==[[4,0,0],[4,4,4]]
print('16 letters; both tables:',table(P))
print('two involutions verified; E is the merged x merged product class of size', sum(map(E,letters)))

# The smaller test uses a single transposition on eight letters.
triples = list(product(range(2), repeat=3))
a, b = (1, 0, 1), (1, 1, 0)
perm8 = {x: b if x == a else a if x == b else x for x in triples}
p8 = lambda x: (x[0], x[1] if x[0] == 0 else None)
assert all(p8(x) == p8(perm8[x]) for x in triples)
e8 = {x for x in triples if x[0] == x[2] == 1}
assert {perm8[x] for x in e8} == {x for x in triples if x[:2] == (1, 1)}
assert e8 == {x for x in triples if p8(x) == (1, None) and x[2] == 1}
print('8 letters; one transposition fixes P and takes its product cell to a square singleton')
