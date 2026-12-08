"""Exact arithmetic checks for the coarse bounds in UA2."""
from fractions import Fraction as F

assert 6*(1-F(1,16))>4 and 6*(1+F(1,16))<9
assert 1+F(11,16)<2
assert 82*9*10*11 < 300**2
assert 307**2<50**3
assert (F(9,2))**2<3**3
assert F(5,4)**2<2**3
assert F(1,2)**-4<3**3
assert F(3,4)**-4<2**3
assert 5**2<=3**3
assert F(1,4)**-4<7**3
assert 9**2<5**3
assert 7*5*F(16,3)*64 < 12000
assert 300*(12+48+18+768000)+9<300_000_000
assert 5**2<3**3
assert F(6,8)<1
print('Exact coarse genus-two mass and scale constants checked.')
