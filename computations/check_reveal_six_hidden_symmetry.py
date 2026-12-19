"""Finite witness: word permutations from the literal CP-349 reveal-six and prior reveal-five templates."""
from itertools import permutations, product, combinations
from collections import Counter
W=list(product(range(4),repeat=2))
V=range(6)
def orbit(template):
    # The first chart's first 2-bit character is positive on 0 and 1.
    base={w for w,s in zip(W,template) if template.count(s)==1}
    out=[]
    for arm,k in product(range(2), range(1,4)):
        perm=list(range(4));perm[1],perm[k]=perm[k],perm[1]
        r={(perm[a],b) for a,b in base}
        out.append(frozenset((b,a) if arm else (a,b) for a,b in r))
    return out
S=orbit('0111123451116111')
T=[
    frozenset((b,a) if d else (a,b) for a,b in W if
              (a==0 and b!=0) or (a not in (0,k) and b==0))
    for d,k in product(range(2), range(1,4))]
codes={w:tuple(i for i,s in enumerate(S) if w in s) for w in W}
assert len(set(codes.values()))==16
assert set(codes.values())==set(combinations(V,2))|{tuple(V)}
inv={s:w for w,s in codes.items()}
def cp(P):
    return frozenset(frozenset(x)for x in P)
parts=[cp({w for w in W if w[k]==i} for i in range(4)) for k in range(2)]
def push(t,w):
    return inv[tuple(sorted(t[i] for i in codes[w]))]
def image(t,s):
    return frozenset(push(t,w) for w in s)
origin=frozenset(w for w in W if w[0]==0)
counts=Counter()
for t in permutations(V):
    f=lambda w:push(t,w)
    assert len({f(w)for w in W})==16
    assert all(image(t,S[i])==S[t[i]] for i in V)
    tri=set(t[:3])
    geo=(tri=={0,1,2} or tri=={3,4,5})
    allT={image(t,s)for s in T}==set(T)
    oneT=image(t,T[0]) in T
    onePair=cp(image(t,r)for r in parts[0]) in parts
    fibre=image(t,origin)
    oneFibre=any(fibre in pp for pp in parts)
    assert geo==allT==oneT==onePair==oneFibre
    fixedFibre=fibre==origin
    fixedT=image(t,T[0])==T[0]
    assert fixedFibre==(tri=={0,1,2})
    assert fixedT==(fixedFibre and t[0]==0)
    counts.update({'all':1,'geometric':int(geo),'spurious':int(not geo),
                   'fixed_origin_fibre':int(fixedFibre),'fixed_reveal_five':int(fixedT)})
# Counts of reveal singleton outcomes per (unlabelled) pair-coordinate output:
assert {tuple(sorted(len(s&r)for r in p))for s,p in product(S,parts)}=={(1,1,1,3)}
assert {len(s&z)for s,z in combinations(S,2)}=={2}
# Non-computational geometric subgroup checked independently as physical row/column permutations
H=set()
for aa,bb,d in product(permutations((1,2,3)),permutations((1,2,3)),range(2)):
    a=(0,)+aa;b=(0,)+bb
    f=lambda w: (b[w[1]],a[w[0]]) if d else (a[w[0]],b[w[1]])
    H.add(tuple(S.index(frozenset(f(w) for w in s))for s in S))
assert len(H)==72
assert H=={t for t in permutations(V)if frozenset(t[:3]) in [frozenset(range(3)),frozenset(range(3,6))]}
assert counts=={'all':720,'geometric':72,'spurious':648,
                'fixed_origin_fibre':36,'fixed_reveal_five':12}
print(dict(counts), '(individual anonymous tables: 1,1,1,3; all two-set overlaps: 2)')
# Independent integer Smith check on the 16 actual words; grade sets from the raw key.
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form
from math import prod
for d, nonzero in [(1,[1]*6+[4]),(2,[1]*15+[2]),(3,[1]*16)]:
    subs=[I for t in range(d+1) for I in combinations(V,t)]
    A=Matrix([[prod(int(w in S[i]) for i in I) for I in subs]for w in W])
    D=smith_normal_form(A,domain=ZZ)
    assert [abs(int(x))for x in D.diagonal() if x]==nonzero
    print('degree',d,'nonzero integer Smith factors:',nonzero)

# Degree-two image: every column has even all-word sum, while the
# quadratics and the explicit twice-origin expression give generators.
subs2=[I for t in range(3) for I in combinations(V,t)]
Z=Matrix([[prod(int(w in S[i]) for i in I) for I in subs2]for w in W])
assert all(sum(Z[:,j])%2==0 for j in range(Z.cols))
origin_index=W.index((0,0))
twice_origin=Matrix([2*int(w==(0,0)) for w in W])
assert Z*Matrix([5]+[-3]*6+[1]*15)==twice_origin
for j,I in enumerate(subs2):
    if len(I)!=2: continue
    e_index=W.index(inv[I])
    assert Z[:,j]-twice_origin==Matrix(
        [int(i==e_index)-int(i==origin_index) for i in range(len(W))])
print('All-word parity description: exact degree-two generator checks passed.')
