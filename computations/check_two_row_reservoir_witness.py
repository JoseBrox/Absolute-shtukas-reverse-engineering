#!/usr/bin/env python3
"""The actual four-old-mark subdiagram and exact interval checks; stdlib only."""
from fractions import Fraction as Q
from itertools import product

W = list(product(range(4), repeat=2))
# Direct literal key, in (++,+-,-+,--) order per pair.
key = '0000012340005000'
P = {w for w,s in zip(W,key) if key.count(s)==1}
def r7(i):
    return {(0,0)} | {(i,j) for j in (1,2,3)} | {(k,0) for k in (1,2,3) if k!=i}
def t(i):
    return {(0,j) for j in (1,2,3)} | {(k,0) for k in (1,2,3) if k!=i}
def ex(S):
    return {(j,i) for i,j in S}
A,B,T = r7(1),ex(r7(1)),ex(t(2))
assert P < A
assert (len(P),len(B),len(P&B)) == (len(T),len(B),len(T&B)) == (5,6,1)

def atom(x): return Q(x),Q(x)
def plus(x,y): return x[0]+y[0],x[1]+y[1]
def neg(x): return -x[1],-x[0]
def minus(x,y): return plus(x,neg(y))
def times(x,y):
    ps=[a*b for a,b in product(x,y)]
    return min(ps),max(ps)
def div(x,y):
    assert y[0]>0
    return times(x,(1/y[1],1/y[0]))
def ln(x,n=16):
    z=(x-1)/(x+1); assert 0<=z<=Q(1,3)
    v=2*sum(z**(2*i+1)/(2*i+1) for i in range(n))
    return v,v+2*z**(2*n+1)/((2*n+1)*(1-z*z))
def lg(n):
    k=n.bit_length()-1
    return plus(atom(k),div(ln(Q(n,1<<k)),ln(Q(2))))
def eps(h):return minus(atom(1),times(h,atom(Q(1,4))))
def sq(x):return times(x,x)
def lt(x,y):assert x[1]<y[0]
H=minus(atom(4),times(atom(Q(11,16)),lg(11)))
H7=minus(atom(Q(27,8)),times(atom(Q(5,8)),lg(5)))
D=times(H,eps(H7))
N=times(H,eps(H))
N7=times(H7,eps(H7))
priv=times(atom(Q(2,3)),times(N,N7))
twoeps=minus(D,atom(Q(1,25)))
lt(atom(0),twoeps)
lt(priv,sq(twoeps))
# Solvability controls in the relaxed two-coordinate covariance ellipse:
# one same-ray comparison alone; or the same- and different-ray targets.
lt(sq(D),times(N,N7))
lt(times(atom(Q(9,8)),sq(D)),times(N,N7))
print('Actual literal subset and equal-table controls passed; two-row error > 1/50.')
print('One same-ray equation, and same- plus different-ray equations, fit the relaxed norm budget.')
