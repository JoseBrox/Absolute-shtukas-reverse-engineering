"""Independent Arb check of the numeric inputs of the conductor-43 certificate (manuscript/39, check_shift_bound.py)."""
from flint import arb, ctx, fmpq
import sys
ctx.prec = 200
Q = lambda a, b: arb(fmpq(a, b))
pi = arb.pi(); g = arb.const_euler()
wrong = "--wrong" in sys.argv
claims = [
 ("1/2 < log 2 < 3/4", Q(1,2) < arb(2).log() and arb(2).log() < Q(3,4)),
 ("3/4 < log 3 < 3/2", Q(3,4) < arb(3).log() and arb(3).log() < Q(3,2)),
 ("log 5 > 3/2 (5 outside the window)", arb(5).log() > Q(3,2)),
 ("log 43 > 94/25", arb(43).log() > Q(94,25)),
 ("log pi < 573/500", pi.log() < Q(573,500)),
 ("gamma < 29/50", g < Q(29,50)),
 ("log 2 < 347/500", arb(2).log() < Q(347,500)),
 ("log 3 < 1099/1000", arb(3).log() < Q(1099,1000)),
 ("sqrt 3 > 433/250", arb(3).sqrt() > Q(433,250)),
 ("pi/2 > 157/100", pi/2 > Q(157,100)),
 ("exp(-9/8) > 81/250", (-Q(9,8)).exp() > Q(81,250)),
 ("exp(-9/4) > 21/200", (-Q(9,4)).exp() > Q(21,200)),
]
ok = True
for n, c in claims:
    print(("ok   " if c else "FAIL ") + n); ok &= bool(c)
base = Q(94,25) - Q(573,500) - Q(29,50) + Q(157,100) - 3*Q(347,500)
prime = Q(3,2)*Q(347,500) + Q(1099,1000)/Q(433,250)
gam = Q(2,3)*(Q(81,250) + Q(21,200))
if wrong: prime = Q(3,2)*Q(347,500) + Q(1099,1000)/Q(433,250) + Q(1,2)*Q(1609,1000)   # control: pretend 5 is in the window
low = base + gam - prime
print("rational lower bound:", low.str(15), " equals 57361/433000:", bool((low - Q(57361,433000)).contains(0) and (low-Q(57361,433000)).rad() < 1e-50), " > 1/8:", bool(low > Q(1,8)))
true = arb(43).log() - pi.log() - g + pi/2 - 3*arb(2).log() + Q(2,3)*((-Q(9,8)).exp() + (-Q(9,4)).exp()) - (Q(3,2)*arb(2).log() + arb(3).log()/arb(3).sqrt())
print("same expression with true constants:", true.str(15), " margin over 1/8:", (true - Q(1,8)).str(6))
print("ALL OK" if ok and low > Q(1,8) else "NOT OK")
