from fractions import Fraction as F
from itertools import product

s0=F(1,48000*100000*100)
w=F(1,5)
assert 6-F(3,16)-F(1,2)==F(85,16)>4
assert (6+F(2,16))*s0-w<0
assert -w+2*F(42,100)>0
assert -w+F(42,100)+F(66,100)>0
assert F(42,100)-F(66,100)<0
assert F(44,100)-F(95,100)<0
assert F(35,1000)+F(76,1000)-2*F(64,1000)==F(-17,1000)
assert 2*F(79,1000)+3*F(66,100)-F(99,100)-w==F(948,1000)
# Formal positions S_i, S2_j, S3_k, m, a, u, t, tau, D.
for N in (20, 33, 99):
    act=(1,0,0,0,0,0,1,0,0)
    term=(0,1,0,0,0,0,-1,0,0)
    tested=(0,0,1,0,-1,0,0,0,0)
    fixed_F=(0,0,0,N-3,1,N-4,0,0,-1)
    threshold=(0,0,0,1-N,0,1-N,0,-1,0)
    assert tuple(map(sum,zip(act,term,tested,fixed_F,threshold)))==(1,1,1,-2,0,-3,0,-1,-1)
print("literal terminal-credit score and six-label left/right gate certified")

e1,e2,e3=(1,0,0),(0,1,0),(0,0,1)
B,A,C=(1,2,0),(1,1,1),(1,0,3)
def tensor(*xs):
    out=(1,)
    for x in xs:
        out=tuple(a*b for a,b in product(out,x))
    return out
wminus,w1,w2,w3=[tensor(C,e3,x,B,A,e1) for x in (e1,B,A,C)]
assert all(-3*b+6*a-e==2*c for e,b,a,c in zip(wminus,w1,w2,w3))
for p,h in product((2,3,5,7),(1,2,3)):
    q=p**h
    for v in range(q):
        necessary=(2*v)%q==0
        assert all((-3*b*v+6*a*v-e*v)%q==0 for e,b,a in zip(wminus,w1,w2))==necessary
        assert all(((b-e)*v)%q==0 for e,b in zip(wminus,w1))==necessary
print("one-slot integral repair and only the true dyadic last layer")
