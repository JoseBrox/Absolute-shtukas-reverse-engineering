"""Exact controls for shortest annihilators and the two supplied gates."""
from fractions import Fraction as Q
from math import factorial,isqrt
from pathlib import Path
from runpy import run_path
import sympy as sp

u,s,t=sp.symbols('u s t')
b,c=u+1,2*u+1
v=sp.Matrix([u,b,u])
w=sp.Matrix([1,0,-2*u])
y=sp.Matrix([-2*u*b,u*c,-b])
assert (v.cross(w)-y).applyfunc(sp.expand)==sp.zeros(3,1)
assert (y.dot(tv := t*v+s*w)).expand()==0
assert sp.rem(u*c-1,b,u)==0
assert (2*u*b-u*c).expand()==u

EL=sum(Q(1,factorial(i)) for i in range(12))
EU=EL+Q(1,factorial(12))*Q(13,12)
def test(BL,BU,d,D):
    n=0
    while BL>(D*EU)**(d*(n+1)):
        n+=1
    assert BL>(D*EU)**(d*n) and BU<(D*EL)**(d*(n+1))
    return n

def G(x): return (1+x)*max(1,2*x)
def quadratic(a,b):
    R=10**30; n=isqrt(2*R*R); l,h=Q(n,R),Q(n+1,R)
    W=(a+b*l,a+b*h); T=(a-b*h,a-b*l); N=(a+1)**2-2*b*b
    assert W[0]>3 and Q(1,4)<T[0]<T[1]<Q(2,3) and 2*W[0]*max(1,2*T[0])>N
    return test(G(W[0])*G(T[0]),G(W[1])*G(T[1]),2,8),test(N,N,2,8)

assert [quadratic(a,b) for a,b in [(624,441),(494,349),(23342,16505),
    (50,35),(12730,9001),(50348,35601)]]==[(2,1),(2,1),(3,1),(1,0),(3,1),(3,1)]
assert quadratic(8545052106297582,6042264289955411)==(12,6)
C=run_path(str(Path(__file__).with_name('check_real_cubic_two_deletion_places.py')))
v=(1669577276,1669577279); t=(Q(417,1000),Q(419,1000)); s=(Q(586,1000),Q(588,1000))
assert v[0]<C['v'][0]<C['v'][1]<v[1] and t[0]<C['s'][0]<C['s'][1]<t[1]
assert s[0]<C['t'][0]<C['t'][1]<s[1]
N=13**2*29*766471; assert C['N'][1]==N and 4*v[0]*s[0]>N
assert (test(G(v[0])*G(t[0])*G(s[0]),G(v[1])*G(t[1])*G(s[1]),3,49),test(N,N,3,49))==(3,1)
assert Q(8,3)**2<8 and Q(8,3)**3/4<7
assert 2*4**5*factorial(4)*4+1==196609
print('Primitive annihilator, sharp field rigidity bounds, and eight named supplied-gate fixtures verified.')

# Opposite cubic minimizing directions with the same dyadic/triadic-width
# coefficient cylinder and same selected primes over 13.
def norm(a,b,c):
    return a**3-a*a*b+5*a*a*c-2*a*b*b-a*b*c+6*a*c*c+b**3-b*b*c-2*b*c*c+c**3
R0=((259534834,727200444,323634644,[(43,7043),(29,766471),(78843493,)]),
    (17492419542,49012670404,21812690388,
     [(293,65323),(41,35575303),(29,139,1268947)]))
from math import prod
for i,(a,b,c,fs) in enumerate(R0):
    assert (a%676,b%676,c%676)==(182,204,320)
    zs=[]
    for lo,hi in zip(C['lo'],C['hi']):
        products=[v*(b+c*w) for v in (lo,hi) for w in (lo,hi)]
        zs.append((a+min(products),a+max(products)))
    v,t,s=zs
    assert v[0]>18 and Q(1,4)<t[0]<=t[1]<Q(1,2)
    assert Q(1,2)<s[0]<=s[1]<Q(2,3)
    A=tuple(prod(1+z[k] for z in zs) for k in (0,1))
    B=tuple(prod(max(1,2*z[k]) for z in zs) for k in (0,1))
    assert A[1]<B[0] if i==0 else B[1]<A[0]
    mn=A if i==0 else B
    assert (test(A[0]*B[0],A[1]*B[1],3,49),test(*mn,3,49))==(3,1)
    Ns=(norm(a,b,c),norm(a+1,b,c),norm(2*a+1,2*b,2*c))
    assert Ns==tuple(13**2*prod(g)*(8 if j==0 else 1) for j,g in enumerate(fs))
    assert all(P>1 and all(P%k for k in range(2,isqrt(P)+1)) for g in fs for P in g)
    for j,r in enumerate((1515,1555,1323)):
        assert C['f'](r)%13**3==0 and (3*r*r+2*r-2)%13
        x=a+b*r+c*r*r; vals=(x,x+1,2*x+1)
        assert vals[j]%13**2==0 and vals[j]%13**3!=0
        assert all(w%13 for k,w in enumerate(vals) if k!=j)
    hull=prod(max(1+2*z[1],G(z[1])) for z in zs)
    assert Q(8*prod(Ns)**2,13**3)>hull
print('Opposite minimizing cubic directions with the same selected finite cylinder verified.')
