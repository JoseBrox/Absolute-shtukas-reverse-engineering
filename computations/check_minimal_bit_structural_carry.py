"""Exact controls for the crossed-cut formula and sharp-cost identities."""
from fractions import Fraction as F
from itertools import product

grades = [F(i, 8) for i in range(-16, 17)]
for gp, gm in product(grades, repeat=2):
    actual = min(gp + 1, gm - 1) - min(gp, gm) + 1
    assert actual == min(2, max(0, gm - gp))

for j in range(365):
    d = F(j, 2000)
    a = F(1, 2) + 2*d
    t = F(3, 2)
    c = 1/(2*a)
    structural_lower = F(9, 8) + a*a*(2*c-1)/2
    fill = F(3, 8) - a*a/2
    assert fill >= 0
    assert structural_lower - fill == 1+d
    assert 2*a*(t-a)*(1-c)/8 == d*(t-a)/2
print(len(grades)**2, "mixed-cut identities; 365 exact structural-cost controls")
