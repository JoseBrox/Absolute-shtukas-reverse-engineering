#!/usr/bin/env python3
"""Exact first standalone parity boundary of the one-arc all-six chart."""
from fractions import Fraction as Q
from itertools import product
def ln_box(k,N=36):
    x=Q(k-1,k+1)
    l=2*sum(x**(2*i+1)/Q(2*i+1) for i in range(N))
    return l,l+2*x**(2*N+1)/((2*N+1)*(1-x*x))
l2,h2=ln_box(2);l3,h3=ln_box(3)
L,H=1-Q(3,8)*h3/l2,1-Q(3,8)*l3/h2
assert L>Q(62,153)
def min_mass(p):return 5*(5*p-2)/(8*(2-3*p))
assert Q(22503,10**6)<min_mass(L)<min_mass(H)<Q(22504,10**6)
assert Q(1,48)<min_mass(L)<Q(234,10000)
assert min(max(2*k,4-k) for k in range(5))==3
u=Q(234,10000)
assert 3*u>Q(1,16)>2*u
# Clearly exhibit physical mixed slices and the fixed-ledger exclusive top split grade.
words=list(product((0,1),repeat=4))
i,j=1,0
a,b=2,3
tar=(1,1,0,1)
assert tar[i]==tar[j]==1 and tar[a]==0 and tar[b]==1
def center(w):return 2*w[i]-1+Q(2*w[j]-1,2)
assert center(tar)+2==Q(7,2)
assert max(center(w)+1 for w in words if (w[a],w[b])==(1,0))==Q(5,2)
targets=((1,0,0,0),(1,1,0,1),(0,1,1,0),(1,0,1,1))
forbidden=set()
for i,w in enumerate(targets):
    forbidden.update((a+1,b+1) for a,b in product(range(4),repeat=2)
                     if a<b and i not in (a,b) and w[a]!=w[b])
assert forbidden=={(1,2),(1,3),(2,3),(2,4),(3,4)}
own_edge_blocked={tuple(sorted((i+1,j+1))) for i,w in enumerate(targets) for j in range(4) if j!=i and not w[j]}
assert own_edge_blocked=={(1,2),(1,3),(1,4),(2,3),(2,4),(3,4)}
assert 8*Q(1,128)==Q(1,16) and Q(1,128)<min_mass(L)

# Exact quadratic-completion algebra for score envelope.
import sympy as S
m=S.Symbol("m",positive=True)
D=15/m-16-64*m
assert S.factor(4*m+(12-32*m)**2/(4*D)-32*m/(5+8*m))==0
assert S.diff(32*m/(5+8*m),m).simplify()==160/(5+8*m)**2
print("split test: one-arc parity capacity 1/48, fixed gap >= .0234; own U: all six blocked, capacity 1/128; entropy needs > .022503")

# Fixed chart certified score lanes and quantitative CAT(0) threshold.
a_hi=Q(".11070336"); b_hi=Q(".22344943")
q_hi=Q(".0192")*a_hi+Q(".0042")*b_hi
E_hi=2*b_hi+8*q_hi
assert E_hi<Q(".472")
assert E_hi+4*H<Q("2.1")
assert 2*H-4*L**2<Q(".4")**2
assert E_hi+4*H+Q(".4")<Q("2.5")
gap=8*L**2*(16*u-Q(1,4))
assert gap>Q(".1637")
assert gap**2/(5*Q("5.2")**2)>Q(1,5100)
print("all-six fixed chart: pinned own parity misses some native U comparison by > 1/5100")
