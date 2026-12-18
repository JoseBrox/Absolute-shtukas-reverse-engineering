"""Rational sign, capacity and guard checks for the held-out/bridge refinement."""
from fractions import Fraction as F
from check_asymmetric_hidden_phase import p
from check_tail_visible_phase import eps

assert F(405,1000)<p[0]<=p[1]<F(406,1000)
assert eps[0]>F(11,60) and eps[1]<F(19,100)
assert 3*980-F(9,2)>20  # reservoir density ratio exp(3a-9/2) >20
assert 937<972<973<976<977<980
s=F(99,20)
assert 345*s==F(6831,4)
assert 2*(F(4951,10)+F(9,2))<1000
assert 2*(495-F(9,2))>980
assert F(1,81)+F(2,4096)+F(1,100)+F(1,8)<F(15,100)
assert F(1,81)+F(1,4096)<F(13,1000)
assert F(6831,4)-F(4951,3)>57 and 1782-F(6831,4)>74
assert 1-F(56,10)/57-F(56,10)/74-F(26,1000)>F(79,100)
assert F(2,5)*(F(28,100)*4950-10)>2*F(1,5)*977
assert 324*s+F(11,60)*972-8==1774>345*s
assert F(11,30)*4951-F(11,60)*972+8<1646<345*s
bridges=[130+30*i for i in range(24)]
assert bridges[-1]==820
I=[(F(y,5)-3,F(y,5)+3) for y in bridges]
assert I[0][0]==23 and I[-1][1]==167
assert all(b==c for (_,b),(c,_) in zip(I,I[1:]))
assert 167-F(1,5)<172
for y in bridges:
    lhs=F(2,5)*(F(28,100)*y-F(5,2))
    rhs=2*F(19,100)*(F(y,5)+3-F(3,20))
    assert lhs>rhs
    assert F(11,600)*y-F(325,1000)-F(25,1000)-F(19,400)>F(19,10)
assert 1+F(19,10)**2/4+(F(19,10)**2/4)**2/2>1/F(45,100)
assert F(99,100)*(F(55,100)-2*F(31,1000))-F(1,100)>F(1,3)
assert F(1,25)-2*(F(3,4096)+F(2,1000))>F(1,30)
y=F(1735,2)
assert 167 < y/5-6
assert (y+1)/5+6 < 180
assert F(3248,10000)*(y+1)<298-15
assert F(362,1000)*y>298+15
assert F(1,4)*(F(28,100)*y-10-3)>8
assert 2/F(2**20)+F(2,4096)+F(1,100)<F(11,1000)
assert F(99,100)*(1-F(4,225)-F(22,1000))-F(1,100)>F(9,10)
assert (y+1)**2/5<150859
print("Signed held-out reservoirs, adjoining bridge margins, and adversarial protected gap checked exactly.")
