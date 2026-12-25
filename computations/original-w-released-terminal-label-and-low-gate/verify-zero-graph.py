from fractions import Fraction as F
from itertools import product

s0=F(1,48000*100000*100)
g=lambda v:F(796,1000)+F(398,1000)*v*v-F(796,24000)*v**4
alpha_min=sum(g(F(v,100)) for v in (42,66,95))/3
assert alpha_min-F(1,100)-F(70,100)-F(7,4)*s0/19>F(275,1000)
b=2*F(275,1000)+3*F(66,100)-F(99,100)-F(20,100)
assert b==F(134,100)
a,u,t=map(lambda x:F(x,100),(42,66,98))
alpha=(g(a)+g(u)+g(t))/3
q=4*alpha+3*u-3*t-F(222,100)
assert q==F(22158674603,28125000000)>F(787,1000)
assert 2*b-2*F(98,100)==F(72,100)
assert 2*b+F(42,100)-F(98,100)==F(212,100)
assert 2*b+F(66,100)-F(98,100)==F(236,100)
assert F(20,100)+2*b-2*F(98,100)-(6+F(1,8))*F(1,48000*100000*100)>F(919,1000)
assert F(121,1000)<F(20,100)<F(279,1000)<F(75,100)<q
assert F(35,1000)+3*F(76,1000)-5*F(64,1000)<0
assert F(35,1000)+2*F(76,1000)-3*F(64,1000)<0
assert F(35,1000)+F(76,1000)-2*F(64,1000)<0
assert 4*F(32,100)+F(36,100)<F(212,100)
print("literal terminal-credit score losses and cap thresholds: exact")

A,B,C=(1,1,1),(1,2,0),(1,0,3)
D,E,T=(1,0,0),(0,1,0),(0,0,1)
kdual=(-2,1,1)
assert tuple(sum(x*y for x,y in zip(kdual,v)) for v in (B,A,C,D,E,T))==(0,0,1,-2,1,1)
def tens(x,y): return tuple(a*b for a,b in product(x,y))
assert all(-3*b+6*a-2*c+2*d+2*e==z for b,a,c,d,e,z in
           zip(tens(B,T),tens(A,T),tens(C,A),tens(C,D),tens(C,E),tens(D,T)))
print("same-output five-word conditional ordinary repair: exact")

# Scalar coordinate controls for the actual same-kernel transfer/layer proof:
# congruence choice generates the same quotient despite differing complements.
for h in range(1,7):
    mod=3**h
    assert {2*x%mod for x in range(mod)}==set(range(mod))
    for j in range(h):
        assert len({(3**j*x)%(3**(j+1)) for x in range(mod)})==3
print("first-3 unit and compatible multiplication-layer identities: exact")
