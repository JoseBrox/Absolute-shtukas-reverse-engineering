"""Exact kernel bases, complex certificate inequalities and cap tower controls."""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt

def fixture(Q,a):
    g=gcd(a+1,Q-1)
    b,c=(a+1)//g,(Q*a+1)//g
    return g,b,c,(-Q*a*b,a*c,-b)
def cross(v,w):
    return tuple(v[(j+1)%3]*w[(j+2)%3]-v[(j+2)%3]*w[(j+1)%3] for j in range(3))
def cap(S,branches):
    degree=sum(e*f for e,f in branches)
    return sum(F(f*min(3,e*S),degree) for e,f in branches)
def abs2(x,y):
    return x*x+y*y

counts=[0]*4
for Q,a in product(range(2,27),range(1,29)):
    g,b,c,y=fixture(Q,a)
    v=(a,a+1,a); w=(c,Q*b,0)
    assert cross(v,w)==y and gcd(*y)==1
    assert sum(x*z for x,z in zip(y,v))==sum(x*z for x,z in zip(y,w))==0
    assert Q*a*b==max(map(abs,y))
    if g==1:
        counts[0]+=1
        assert tuple(-Q*x+z for x,z in zip(v,w))==(1,0,-Q*a)
    elif g==Q-1:
        counts[1]+=1
        assert tuple(x-z for x,z in zip(v,w))==(-b,-b,a)
    elif a*(Q-2*g)>=g:
        counts[2]+=1
        assert F(a,a+1)>=F(g,Q-g)
    else:
        counts[3]+=1
        assert Q==2*g+1 and a==g-1
        # Both squared averages have no linear term in the complex parameter.
        if a>=2:
            B=F(a,g)
            assert 4*B**3>=1
            for x,y0 in product(range(-7,8),range(-3,4)):
                X,Y=F(x,3),F(y0,2)
                avg=(B*abs2(1+B*X,B*Y)+abs2(B*(X-1),B*Y))/(1+B)
                assert avg==B+B*B*abs2(X,Y) and avg**2>=abs2(X,Y)
        else:
            assert (Q,g,a)==(5,2,1) and 4*F(5,8)**2>=1
            for x,y0 in product(range(-7,8),range(-3,4)):
                X,Y=F(x,3),F(y0,2)
                avg=(abs2(X+F(1,2),Y)+abs2((X-2)/2,Y/2))/2
                assert avg==F(5,8)*(1+abs2(X,Y)) and avg**2>=abs2(X,Y)
for S in range(24):
    for br in ([(1,1)],[(2,1)],[(4,1)],[(1,1),(2,1)],[(2,3),(1,2)]):
        n=sum(e*f for e,f in br)
        loss=min(3,S)-cap(S,br)
        assert 0<=loss<=sum(F(3*(e-1)*f,n) for e,f in br)
        assert cap(4,br)-cap(2,br)==sum(F(f,n) for e,f in br if e==1)
a=13249; g,b,c,_=fixture(6,a)
assert a%625==124 and a%36==1 and (g,b,c)==(5,2650,15899)
parts=(2,5,13,53,1223,13249)
assert b==2*5**2*53 and c==13*1223
for p in parts:
    assert all(p%q for q in range(2,1+isqrt(p)))
assert [cap(4,[(e,1)]) for e in (1,2,4)]==[3,F(3,2),F(3,4)]
# Discriminant exponents 0,1,3 in absolute degrees 1,2,4.
disc=[F(3*v,d) for v,d in [(0,1),(1,2),(3,4)]]
weights=[cap(4,[(e,1)]) for e in (1,2,4)]
assert all(weights[j]-weights[j+1]==disc[j+1]-disc[j] for j in (0,1))
print(sum(counts),"primitive basis/height controls, exact complex certificates, sharp tower and cap collapse passed.")
