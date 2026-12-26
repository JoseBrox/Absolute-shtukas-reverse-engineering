#!/usr/bin/env python3
"""Check literal W coefficients and the scalar inequalities for AP28T."""
from fractions import Fraction as F
from itertools import product

def dot(a, b):
    return sum(x*y for x,y in zip(a,b))

def mm(a,b):
    return [[dot(row,col) for col in zip(*b)] for row in a]

def adj_inverse(a):
    n=len(a)
    m=[[F(x) for x in row]+[F(i==j) for j in range(n)]
       for i,row in enumerate(a)]
    det=F(1)
    for i in range(n):
        k=next(k for k in range(i,n) if m[k][i])
        if k!=i:
            m[i],m[k]=m[k],m[i]
            det=-det
        d=m[i][i]
        det*=d
        m[i]=[x/d for x in m[i]]
        for k in range(n):
            if k!=i:
                d=m[k][i]
                m[k]=[x-d*y for x,y in zip(m[k],m[i])]
    v=[row[n:] for row in m]
    assert mm(a,v)==[[int(i==j) for j in range(n)] for i in range(n)]
    return det,v

right=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
qs=(2,3,7,2,3,7)
cols=[[t*u for t in c for u in l] for c,q in zip(right,qs)
      for l in ((1,0),(0,1),(1,1),(1,q))]
G=mm(list(zip(*cols)),cols)
det,Gi=adj_inverse(G)
assert det==116871536
D=29217884
I=(0,2,4)
H=[[Gi[i][j] for j in I] for i in I]
assert [[D*x for x in row] for row in H]==[
    [12643243,-6051958,-3855006],
    [-6051958,5659591,1452939],
    [-3855006,1452939,2765979],
]
b=sum(sum(row) for row in H)
c=H[2][2]
assert b==F(4160763,D) and c==F(2765979,D)
# A,B,C,D,E,F columns, and coordinate blocks u,x,v,p,w.
S=[[-3,0,0,0,0],[0,0,1,0,0],[6,0,0,0,0],
   [0,0,0,1,0],[-3,-1,-1,0,0],[4,4,4,0,1]]
assert mm(list(zip(*right)),S)==[
    [0,-1,0,0,0],[0,0,0,1,0],[1,1,1,0,1]]
B=mm(list(zip(*S)),S)
assert [B[i][i] for i in range(5)]==[70,17,18,1,1]
# Only v,p can have a nonzero inner product of distinct listed coordinates.
assert B[2][3]==B[3][2]==0
a=70/c
assert a*(H[0][0]-2*H[0][2]+c)-17==F(1571324737,2765979)
ap=a*H[1][1]-1
off=a*H[1][2]
av=a*c-18
assert ap==F(393405391,2765979) and off==F(33901910,921993) and av==52
assert ap*av-off**2==F(5137755453865792,850071092049)>0
assert a*c-70==0 and a*c-1>0
# Independently check all five orthogonal/overlapping tags in two
# explicit common-factor coordinate dimensions of the v,p space.
for u,x,v1,v2,p1,p2,w in product(range(-1,2), repeat=7):
    n2=70*u*u+17*x*x+18*(v1*v1+v2*v2)+p1*p1+p2*p2+w*w
    y0=(-x,0,x)
    v3=c*(u*u+w*w)+dot(y0,[dot(row,y0) for row in H])
    for v,p in ((v1,p1),(v2,p2)):
        v3+=H[1][1]*p*p+2*H[1][2]*p*v+c*v*v
    assert a*v3>=n2
print("checked 24 literal paired W columns and exact 6x6 inverse")
print("checked protected signed lift and whole-output inverse tensor factors")
print("verified scalar blocks and 2187 exact rational count controls")
print("scope: controls are arithmetic only; no native real realization inferred")
