"""Finite exact checks for extensions to artuskg's local noise test; Python 3."""
from fractions import Fraction as F
from math import comb

p = F(283, 1000)
delta = F(1, 1250)
# Partitions, maximum hit count, and the scaled collision floors of (F).
cases = [
    ("1",1,1434), ("2",2,2216), ("11",1,2056),
    ("3",3,3637), ("21",2,3178), ("111",2,2948),
    ("4",6,6243), ("31",4,5216), ("22",4,4913),
    ("211",4,4557), ("1111",4,4228), ("5",10,11063),
    ("41",8,8953), ("32",7,8063), ("311",7,7480), ("221",5,7045),
    ("2111",5,6536), ("11111",5,6063), ("6",20,20052),
    ("51",15,15864), ("42",12,13838), ("33",12,13234),
    ("411",11,12838), ("321",10,11563), ("3111",10,10727),
    ("222",10,10889), ("2211",10,10102), ("21111",8,9372),
    ("111111",8,8695)]
def collision(j):
    return sum(comb(j,2*k)*comb(2*k,k)*(p/2)**(2*k)*(1-p)**(j-2*k)
               for k in range(j//2+1))
for pattern, hits, floor in cases:
    a = sum(map(int,pattern))
    b = F(1)
    for j in map(int,pattern):
        b *= collision(j)
    assert int(1000*2**a*b) == floor
    assert b-F(hits,2**a) > delta
    if pattern in ("42","33"):
        coeff = {"42":24, "33":36}[pattern]
        assert b+coeff*(p/2)**3*(1-p)**3 - F(14,64) > delta
for order in (3,4,5,6):
    for a in range(1,7):
        counts = [sum(comb(a,i) for i in range(k,a+1,order)) for k in range(order)]
        if order == 3 and a > 4:
            assert max(counts) == (11 if a == 5 else 22)
            assert (1+2*(1-3*p/2)**a)/3 - F(max(counts),2**a) > delta
        else:
            assert max(counts) == comb(a,a//2)
assert (1-2*p)**6 / 2 > delta
t = F(991,20000)
u = F(1239,25000)
assert t*(1-t) > (F(1,2)-p)**2
assert u-t == F(1,100000)
assert 25000**25000 < 2**7114 * 1239**1239 * 23761**23761
assert F(670000*63*12,2**44) < F(1,24576)
print("All 29 partition floors, strict margins, exceptional cases and finite parameter checks passed.")
