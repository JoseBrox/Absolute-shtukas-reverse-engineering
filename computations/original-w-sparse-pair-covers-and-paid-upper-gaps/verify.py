#!/usr/bin/env python3
"""DW exact endpoint, projection-logic, and literal slot controls; not a W realization."""
from fractions import Fraction as Q
from itertools import product
from math import factorial
from random import Random

# Standardized true path; u(root) enclosed by analytic derivative inequalities.
b=Q(1,48000); eps=b/1000; r=eps/4
m=Q(24,25)
g_upper=sum(Q((-1)**k,2**k*factorial(k)*(2*k+1))*m**(2*k+1) for k in range(5))
assert Q(1,2)+Q(2,5)*g_upper<Q(5,6)
assert m-b/2-7*r>Q(9,10)
assert Q(39,100)**2<Q(7,44)
assert 2*Q(39,100)*(Q(9,10)-Q(9,10)**3/6)>Q(3,5)
assert Q(23,60)*7*r<Q(17,30)*5*r
assert Q(2,5)*(b/2+7*r)<b and Q(2,5)*5*r<b

density=0
for theta in (0,r/512,-r/512,r/256,-r/256):
    assert Q(7,4)*r<2*r-2*abs(theta)
    assert Q(23,34)*Q(7,4)*r<2*r-2*abs(theta)
    assert Q(14,5)*r-2*r+2*theta>r/2
    assert 14*r-2*r+2*theta>2*r
    assert Q(21,10)*r>2*r-2*theta and Q(21,2)*r>2*r-2*theta
    density+=1
print(f"{density} exact phase guards, mass-cube bracket, derivative and chord bounds.")

def rows(T,m):
    A,B,C,D,E,F=T
    return ((A+B+C+E)%m,(2*A+C+D)%m,(C+3*E+F)%m)
lifts=0
for m in (2,3,4,5,7,9,27):
    for x,y,z in product(range(m), repeat=3):
        q=y; late=z
        assert rows((0,-2*q,3*q,3*late,-q,0),m)==(0,3*(q+late)%m,0)
        assert rows((3*q,q-x,-6*q,0,x+2*q,3*late),m)==(0,0,3*(x+late)%m)
        assert rows((-3*q,x-q,6*q,0,-2*q,0),m)==(x,0,0)
        lifts+=1
print(f"{lifts} exact original six-column lift controls over native residue clocks.")

# Exact earlier-frame scalar projection logic, independent of any W rank.
# (a_i,u_i,t_i) separated into three groups; each random graph covers all vertices.
rng=Random(270407)
tested=left=right=paid=collars=0
for _ in range(180):
    n=rng.randrange(3,9)
    V=[(rng.randrange(12),24+rng.randrange(12),48+rng.randrange(12)) for i in range(n)]
    tau=-rng.randrange(1,6)
    E={(i,i+1) for i in range(n-1)}
    E.update((a,b) for a,b in product(range(n),repeat=2) if a<b and rng.randrange(6)==0)
    def ends(indices):
        v=[V[i] for i in indices]
        A,C,T=zip(*v)
        return min(A)-tau,max(A)+tau,min(C)-tau,max(C)+tau,min(T)-tau,max(T)+tau
    endpoints=[ends(pair) for pair in E]
    a,b,c,d,e,f=ends(range(n))
    EA=next(v for v in endpoints if v[0]==a)
    EC=next(v for v in endpoints if v[2]==c)
    ED=next(v for v in endpoints if v[3]==d)
    def L(z,x):
        a,b,c,d,e,f=z
        return max(a,b)<x<=min(c,d)
    def R(z,x):
        a,b,c,d,e,f=z
        return c<x<=min(e,f)
    for x in range(69):
        if L((a,b,c,d,e,f),x):
            assert L(EA,x) or L(ED,x)
            left+=1
        if R((a,b,c,d,e,f),x):
            assert R(EC,x) or x>min(EC[4:])
            right+=1
        if c<x<=d:
            assert R(EC,x)
            assert L(ED,x) or ED[2]<x<=ED[3]
            paid+=1
        for k,lo,hi in ((1,c,d),(2,e,f)):
            if lo<x<=hi:
                gaps=[(min(V[i][k],V[j][k])-tau,max(V[i][k],V[j][k])+tau) for i,j in E]
                cross=any((V[i][k]<x+tau and V[j][k]>=x-tau) or
                          (V[j][k]<x+tau and V[i][k]>=x-tau) for i,j in E)
                assert cross == any(l<x<=h for l,h in gaps)
                if not cross:
                    a_min=min(range(n),key=lambda i:V[i][k])
                    a_max=max(range(n),key=lambda i:V[i][k])
                    aa,bb=sorted((a_min,a_max))
                    assert any(V[i][k]+tau<x<=V[i][k]-tau for i in range(aa+1,bb))
                    collars+=1
        for a1,b1,c1,d1,e1,f1 in endpoints:
            if c1<x<=d1: assert c<x<=d
            if e1<x<=f1: assert e<x<=f
            tested+=1
print(f"{tested} exact sparse-gap nesting controls; {left} left splices, {right} right splices, {paid} paid middle-strip controls.")
print(f"{collars} exact uncovered path-collar controls.")
print("No finite control is used as a realization of W or an unrestricted mixed-head theorem.")
