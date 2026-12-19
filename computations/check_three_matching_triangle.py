"""Exact six-word triangle, return parity, and supported read loops."""
from itertools import permutations, product
from sympy import Matrix, eye, zeros
from sympy.matrices.normalforms import hermite_normal_form

words=(3,5,6,9,10,12)
layouts=((1,2,3,4),(0,2,3,5),(0,1,4,5))
e=[eye(6)[:,i] for i in range(6)]
Q=[]
for a,b,c,d in layouts:
    Q.append(((e[a]+e[b])*e[a].T+(e[c]+e[d])*e[c].T,
              (e[a]+e[b])*e[b].T+(e[c]+e[d])*e[d].T))
common=e[2]-e[3]
g=Q[1][0]*common
assert g==-e[3]-e[5]
assert Q[1][0]*Q[0][1]*Q[2][1]*g==g
assert Q[1][0]*Q[2][1]*Q[0][1]*g==zeros(6,1)
pairs=[e[a]+e[b] for a,b,c,d in layouts]+[e[c]+e[d] for a,b,c,d in layouts]
parity=hermite_normal_form(Matrix.hstack(common,e[1]-e[4],*pairs))
assert abs(parity.det())==2
for i in range(6):
    assert hermite_normal_form(Matrix.hstack(parity,e[i]))==eye(6)
# Physical bit permutations; the lowest site is printed at the left.
def move(word,p):
    return sum(((word>>(3-i))&1)<<(3-p[i]) for i in range(4))
supports=[{words[j] for j in s} for s in layouts]
def paths(i,j):
    both=supports[i]&supports[j]
    return [p for p in permutations(range(4))
            if {move(x,p) for x in supports[i]}==supports[j]
            and {move(x,p) for x in both}==both
            and {frozenset((p[a],p[b])) for a,b in MATCH[i]}==set(MATCH[j])]
MATCH=[tuple(map(frozenset,m)) for m in (((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2)))]
def parity_perm(p):return sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2
P,Q2,R=paths(0,1),paths(1,2),paths(2,0)
assert [len(x) for x in (P,Q2,R)]==[4]*3
for p,q,r in product(P,Q2,R):
    ret=tuple(r[q[p[i]]] for i in range(4))
    assert parity_perm(ret)==1
    assert {ret[0],ret[2]}!={0,2}
edges=((0,1),(1,2),(2,0))
for choice in product((0,1),repeat=3):
    inc={i:{j:(pos+choice[i])%2 for pos,j in enumerate(k for k in range(3) if k!=i)} for i in range(3)}
    assert sum(inc[i][j]!=inc[j][i] for i,j in edges)%2==1
print("64 literal-preserving loops, eight weight orientations, parity pivots and signed projection loop.")
