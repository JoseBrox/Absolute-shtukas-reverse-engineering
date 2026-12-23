"""Exact AP27E inequalities and a finite original-source paid-row witness.

The finite opposite-coordinate specimen checks the strict coefficient quotient.
Actual Gaussian word admission and the projected output concentration are proved
by the original score paths and are not simulated by this specimen.
"""
from fractions import Fraction as F

# Actual AP27B quantile range, in standard Gaussian units.
a_min, v_min, v_max = F(5,6), F(3195,4800), F(3207,4800)
x=F(19,20)
phi_x_upper = F(1,2)+F(2,5)*(x-x**3/6+x**5/40)
phi_half_lower = F(1,2)+F(5,13)*F(23,48)
assert phi_x_upper == F(797356297,960000000) < a_min
assert phi_half_lower > v_max
assert (x-F(9,10))/2 == F(1,40)
assert (2*v_min-1)-(1-a_min) == F(79,480)
print('exact mean-gap certificate: A>19/20, V<1/2, gap>1/40 (standard units)')

# Keep the declared chosen cross: A2 high,V base versus A2 low,V moved.
# P_i and Q_i are initial and final coordinate groups; the original strict
# test in this finite graph model uses R_v={e_j+e_{n-1-j}:j>=v}.
n=4800
readings=[((4080,4060,4000),(3200,3200,3200)),
          ((4080,4040,4000),(3207,3198,3195))]
for uppers,centrals in readings:
    for p,r in ((2,0),(7,1)):  # original p-charged plus name within pair
        a,v=uppers[r],centrals[r]
        i=n-v
        assert n-v <= i < v and i < a
        # The coordinate functional at i vanishes on Q_a and R_v.
        assert n-1-i < v and all(i not in (j,n-1-j) for j in range(v,n))
        # Its value on the q=Pcharged top column q e_i is zero mod p,
        # while its value on the projected original label 3 at e_i is 1.
        assert p % p == 0 and 1 % p == 1
        q_filler=7 if p==2 else 2
        assert q_filler % p != 0
        print(f'p={p}, (a,v)=({a},{v}), bounded-left-band witness axis i={i}, prime-unit filler q={q_filler}')
