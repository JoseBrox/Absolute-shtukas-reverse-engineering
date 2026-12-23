#!/usr/bin/env python3
"""Actual marked-splitting controls for the left upper-to-paid projection gate."""
from sympy import Matrix, eye, zeros
from sympy.matrices.normalforms import hermite_normal_form as hnf

n=12; I=eye(n); e=[I[:,j] for j in range(n)]
A0,A,V0,V=9,10,7,8

def col(a,b,x):
    return Matrix.vstack(a*x,b*x)
def source(a,v,R):
    return Matrix.hstack(*(col(x,y,z) for x,y,rr in (
        (1,0,e[:a]),(0,1,e[a:]),(1,1,R[v:]),(1,3,e[:v])
        ) for z in rr))
def index(A):
    d=abs(int(hnf(A).det())); i=0
    while d%3==0:
        i+=1; d//=3
    assert d==1
    return i

for k in (0,1,3):
    R=[e[n-1-j] if j<n//2 else e[j]+e[n-1-j] for j in range(n)]
    R[9]+=k*e[7] # genuine earlier paid-band spill: not a change of q or columns
    # Both opposite frame identities as integer lattices, not only generic dimension.
    for j in range(n+1):
        assert abs(Matrix.hstack(*(e[:j]+R[j:])).det())==1
        assert abs(Matrix.hstack(*(e[j:]+R[n-j:])).det())==1
    C=Matrix.hstack(*(e[:V]+R[V:]))
    E=e[9] # literal P_A cap Q_{A0}; its width is one in this finite model
    pi=C.inv()*E
    assert pi[2]==-1 and pi[7]==-k
    raw=source(A,V,R)
    other=source(A0,V,R)
    assert index(raw)==index(other)==V # upper switch preserves own ordinary index
    extra=col(0,1,E)
    assert index(Matrix.hstack(raw,extra))==V-1 # primitive old paid repair before strip
    high=Matrix.hstack(*(col(0,1,f) for f in e[:V0]))
    H=Matrix.hstack(raw,high)
    R0,R1=index(H),index(Matrix.hstack(H,extra))
    assert R0==1 and R1==int(k%3==0)
    print(f'k={k}: own indices 8,8, full upper offer saves 1, strip projection coefficient {-k}, paid-strip raw gain {R0-R1}')
