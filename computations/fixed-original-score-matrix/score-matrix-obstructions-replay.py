"""Exact controls for fixed original score matrices. Python 3; no dependencies.
Original d=2 arm chart; x,y,z belong to -,0,+; c is one literal common
output in the corresponding named arms. Fixed auxiliary high lines are units.
"""
from collections import Counter
from itertools import product, combinations
from math import prod
from fractions import Fraction

# Absent named degree: m shared positions in each of three classes.
for m in range(1,21):
    ss=(0,m+1,m-1)
    bounds=[(s-m,s+m) for s in ss]
    witnesses=[-Fraction(5,12),Fraction(15,12),-Fraction(10,12)]
    assert all(lo<=v<=hi for v,(lo,hi) in zip(witnesses,bounds))
    assert sum(witnesses)==0 and 2*witnesses[1]+3*witnesses[2]==0
    assert not any(all(lo<=v<=hi for v,(lo,hi) in zip((-t,3*t,-2*t),bounds)) for t in range(-2*m-2,2*m+3))
print("20 equal-size nonempty rational boxes, all have no admissible integral tuple.")

# A common u residue can use one of the three genuine pair intersections:
# xy: u; xz: u-dx; yz: u+dy; the latter lies in Y and in Z.
# Sets of sums attainable with m choices of such pairs (subsets allowed).
pairs=((-1,0),(-1,1),(0,1))
for m in range(1,6):
    domain=tuple(range(-m,m+1))
    avail=[{sum(w) for w in product(*P)} for P in product(pairs,repeat=m)]
    for size in range(len(domain)+1):
        for T0 in combinations(domain,size):
            T=set(T0)
            ok=any(T<=U for U in avail)
            criterion=(-m not in T or m not in T or all((i-m)%2==0 for i in T))
            assert ok==criterion
    with_C={sum(w) for w in product(range(-1,2), *(((-1,1),)*(m-1)))}
    assert with_C==set(domain)
print("All shift subsets checked for m=1..5, with and without a genuine C slot.")

# Local symbols p,m,n denote the *same* c in the +,0,- original arms.
# Lowercase x,y,z at other slots are the actual output line vectors. For
# checking signed integer tensors use actual integral quotient basis x,z:
# x -> x, z -> z and y -> z-x; for these PURE line terms the quotient is
# injective on their actual plane, so the exact equality holds before mod 2.
wt={'p':1,'m':0,'n':-1,'x':-1,'y':0,'z':1}
L=[ [('m',1)], [('m',1)], [('nz',1)], [('nxzz',1)], [('nxxyzzz',1),('nxyxzzz',-1)] ]
R=[ [('p',1)], [('p',1)], [('pz',1)], [('mzzz',1),('pyzz',-1)], [('pzxzzzz',1),('pzzxzzz',-1),('pyzyzzz',-1),('pyyzzzz',1)] ]
def charge(name):
    return sum(map(wt.__getitem__,name))
def expand(name):
    alphabet={'p':(('c',1),),'m':(('c',1),),'n':(('c',1),),
              'x':(('x',1),),'z':(('z',1),),'y':(('z',1),('x',-1))}
    for ws in product(*(alphabet[c] for c in name)):
        w,s=zip(*ws)
        yield ''.join(w),prod(s)
def calc(A):
    out=Counter(); charges=set(); n=0
    for tup in product(*A):
        ws,s=zip(*tup); cs=tuple(map(charge,ws))
        assert cs[0]==cs[1] and all(c==a+b for a,b,c in zip(cs,cs[1:],cs[2:]))
        charges.add(cs);n+=1
        for term,k in expand(''.join(ws)):out[term]+=k*prod(s)
    return {k:v for k,v in out.items() if v},charges,n
l,cl,nl=calc(L);r,cr,nr=calc(R)
B=''.join(('c','c','cz','cxzz','cxxzzzz'))
assert l==r and l[B]==1 and cl=={(0,0,0,0,0)} and cr=={(1,1,2,3,5)}
vs=sum(len({w[j] for w,s in left+right})>1 for left,right in zip(L,R) for j in range(len(left[0][0])))
assert vs==9
print("r=5: words on L and R:",nl,nr,"charges:",cl,cr,"total slots:",sum(len(a[0][0]) for a in L),"varying:",vs,"selected native x,z coefficient:",B,l[B])
