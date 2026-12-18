#!/usr/bin/env python3
"""Exact integer certificates for the parity residual-permutation bound."""
from itertools import product, combinations
from fractions import Fraction as Q

values=(-1,0,1)
words=list(product(values,repeat=4))
cnt={(a,b):0 for a,b in product(values,repeat=2)}
cnt[0,0]=600
for s in (-1,1):
    cnt[s,-s]=34
    cnt[s,s]=2
    cnt[s,0]=cnt[0,s]=32
assert sum(cnt.values())==800

def det(A):
    if len(A)==1: return A[0][0]
    return sum((-1)**j*A[0][j]*det([r[:j]+r[j+1:] for r in A[1:]])
               for j in range(len(A)))
def rank(cols):
    return next((k for k in (3,2,1)
                 if any(det([[cols[j][i] for j in J] for i in I])
                        for J in combinations(range(len(cols)),k)
                        for I in combinations(range(3),k))),0)
I=((1,0,0),(0,1,0),(0,0,1))
def cost(w):
    a,b,c,d=w
    # Twice the physical score; x is constant and may be omitted per shelf.
    A=[(2*a+3,(0,1,1)),(2*c+1,I[0]),(2*a-1,I[1])]
    B=[(2*b+3,(1,0,1)),(2*d+1,I[1]),(2*b-1,I[0])]
    A.sort(key=lambda p:p[0],reverse=True)
    B.sort(key=lambda p:p[0],reverse=True)
    def K(i,j):
        return i+j-rank([x[1] for x in A[:i]+B[:j]])
    return sum(A[i][0]*B[j][0]*(K(i+1,j+1)-K(i+1,j)-K(i,j+1)+K(i,j))
               for i,j in product(range(3),repeat=2))

D=((-1,-7,0,-7,-5,10,0,10,33),
   (-2,0,-13,-2,0,-11,0,6,-5),
   (-2,-2,0,0,0,2,-13,-11,-9))
def dual(k,i,j): return D[k][3*(i+1)+(j+1)]
def pairs(w):
    a,b,c,d=w
    return (a,b),(c,b),(a,d)
for w in words:
    assert sum(dual(k,*x) for k,x in enumerate(pairs(w)))>=cost(w)
upper=sum(dual(k,*x)*count for k in range(3) for x,count in cnt.items())
base=sum(cost((a,b,a,b))*n for (a,b),n in cnt.items())
assert (base,upper)==(-4768,-4240)

primal={
    (-1,-1,0,0):2,(-1,0,-1,-1):2,(-1,0,0,0):28,(-1,0,0,1):2,
    (-1,1,-1,0):2,(-1,1,0,1):32,(0,-1,-1,-1):2,(0,-1,0,0):28,
    (0,-1,1,0):2,(0,0,-1,-1):30,(0,0,0,0):538,(0,0,1,1):32,
    (0,1,-1,0):32,(1,-1,0,-1):2,(1,-1,1,0):32,(1,0,0,-1):32,(1,1,1,1):2}
assert all(x>0 for x in primal.values()) and sum(primal.values())==800
for k in range(3):
    assert {x:sum(n for w,n in primal.items() if pairs(w)[k]==x) for x in cnt}==cnt
assert sum(cost(w)*n for w,n in primal.items())==upper
# Two Hamming shelves for each x, with the same (unscaled) gain.
gain=Q(4*(upper-base),4*12800)
left=Q(5,4)+gain
right=Q(3,2)
assert (gain,left,right-left)==(Q(33,800),Q(1033,800),Q(167,800))
print("81 exact rank-three costs; integral primal/dual optimum",upper,
      "versus canonical",base,"; maximum pair gain",gain,"; carried gap at least",right-left)
