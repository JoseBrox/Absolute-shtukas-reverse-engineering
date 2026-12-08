#!/usr/bin/env python3
"""Exact checks of the A14 S3 symmetrization and class-two lifts.
Tests algebraic identities, not global arithmetic norm inequalities.
"""
from itertools import product
import sympy as sp

u = sp.symbols('u')
v = 1-u
R = sp.Matrix([[0,-1],[-1,0]])
I = sp.Matrix([[1,1],[0,-1]])
H = R*I*R
f = sp.Matrix([u/v,1])
# Stabilizer of the first leg: u -> u/(u-1).
s = (f + H*f.subs(u,-u/v))/2
simp = lambda x: x.applyfunc(sp.cancel)
s = simp(s)
w1 = simp((1+v)*f/2)
w2 = simp(-(v/u)*(1+u)*f/2)
w3 = simp(-(2*u-1)*f/(2*u))
ws = [w1,w2,w3]
assert simp(s-w1)==sp.zeros(2,1)
assert simp(R*w1.subs(u,1-u)-w2)==sp.zeros(2,1)
assert simp(I*w1.subs(u,1/u)-w3)==sp.zeros(2,1)
assert simp(sum(ws,sp.zeros(2,1)))==sp.zeros(2,1)
assert simp(sp.Rational(2,3)*(w1-u/v*w2)-f)==sp.zeros(2,1)
for M,g,perm in [(R,1-u,[1,0,2]),(I,1/u,[2,1,0])]:
    for i in range(3):
        assert simp(M*ws[i].subs(u,g)-ws[perm[i]])==sp.zeros(2,1)
for i,j in [(0,1),(1,2),(2,0)]:
    assert sp.cancel(sp.Matrix.hstack(ws[i],ws[j]).det())==0
print('symbolic S3, compatibility, rank and splitting identities passed')

cases=0
for p in (5,7,11,13,17,19,23,29,31,37,41,43):
    for a in range(2,p):
        c=(1-a)%p
        L=[(1+c)*pow(2,-1,p)%p,
           -c*pow(a,-1,p)*(1+a)*pow(2,-1,p)%p,
           -(2*a-1)*pow(2*a,-1,p)%p]
        assert sum(L)%p==0
        assert (2*pow(3,-1,p)*(L[0]-a*pow(c,-1,p)*L[1]))%p==1
        assert L[0] or L[1]
        cases+=1
print('good overlap finite-field cases:',cases)

# Class-two coordinates in the convention exp(a,b,c), bracket a*b'-b*a'.
# S3 permutation action on d1=(1,0),d2=(0,1),d3=(-1,-1).
DR=sp.Matrix([[0,1],[1,0]])
DI=sp.Matrix([[-1,0],[-1,1]])
Ds=[sp.eye(2),DR,DI,DR*DI,DI*DR,DR*DI*DR]
checks=0
for n in (5,7,11,25,49):
    inv2=pow(2,-1,n); inv6=pow(6,-1,n)
    def mod(M): return M.applyfunc(lambda z:int(z)%n)
    def mul(g,h):
        a,b,c=g; x,y,z=h
        return ((a+x)%n,(b+y)%n,(c+z+inv2*(a*y-b*x))%n)
    for s,t in ((0,0),(1,1),(1,n-1),(n-1,2),(2,3),(n//2,4)):
        C=sp.Matrix([[1,0,0],[0,1,0],[s,t,1]])
        Ci=C.inv()
        base=sp.Matrix([[1,0],[0,1],[0,0]])
        actions=[mod(C*sp.diag(D,int(D.det()))*Ci) for D in Ds]
        S=mod(inv6*sum([G*base*D.inv() for G,D in zip(actions,Ds)],sp.zeros(3,2)))
        assert S[:2,:]==sp.eye(2)
        for G,D in zip(actions,Ds):
            assert mod(G*S-S*D)==sp.zeros(3,2)
            checks+=1
        g1=tuple(int(x) for x in S[:,0]);g2=tuple(int(x) for x in S[:,1]);g3=tuple(int(x)%n for x in -S[:,0]-S[:,1])
        assert mul(mul(g1,g2),g3)==(0,0,inv2)
        assert mul(g1,g2)==mul((0,0,1),mul(g2,g1))
        checks+=2
print('equivariant splitting and Heisenberg relation checks:',checks)
