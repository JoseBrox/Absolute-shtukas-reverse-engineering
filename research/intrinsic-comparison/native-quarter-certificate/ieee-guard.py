# Run on an IEEE-754 binary64 NumPy build (Linux replay):
# python guard.py author-certificate.md directed-native-ratio-data.md
import ctypes
import math
import sys
import numpy as np
from pathlib import Path
from fractions import Fraction
check_round = ctypes.CDLL(None).fegetround
check_round.restype = ctypes.c_int
assert check_round() == 0  # Linux FE_TONEAREST
assert (sys.float_info.radix, sys.float_info.mant_dig, sys.float_info.min_exp) == (2,53,-1021)
assert np.dtype(np.float64).itemsize == 8
normal = np.finfo(np.float64).tiny
sub = math.ldexp(1.0,-1074)
assert sub > 0 and np.nextafter(0.0,1.0) == sub and np.nextafter(sub,0.0) == 0.0
u=np.full(8192, normal, dtype=np.float64)
v=np.full(8192, sub, dtype=np.float64)
assert np.all(u*.5 == math.ldexp(1.0,-1023)) and np.all(u/2.0 == math.ldexp(1.0,-1023))
assert np.all(v*.5 == 0.0) and np.all((v*2.0-v) == sub)
assert np.all((v+v*.5) == sub) and np.sum(v) == math.ldexp(1.0,-1061)
assert np.all(np.full(8192, 1.0) + 2.0**-53 == 1.0)
original_sqrt=np.sqrt
n_sqrt=0
def checked_sqrt(x):
    global n_sqrt
    y=original_sqrt(x)
    for a,l,r in zip(np.asarray(x).reshape(-1), np.asarray(np.nextafter(y,-np.inf)).reshape(-1),
                     np.asarray(np.nextafter(y,np.inf)).reshape(-1)):
        a=Fraction(float(a)); l=Fraction(float(l)); r=Fraction(float(r))
        assert (l<=0 or l*l<=a) and 0<=r and a<=r*r
        n_sqrt += 1
    return y
p=sys.argv[1]
src=Path(p).read_text().split('``python',1)[1].split('``',1)[0]
sys.argv=[p,sys.argv[2]]
ns={}
np.sqrt=checked_sqrt
try: exec(compile(src,p,'exec'),ns)
finally: np.sqrt=original_sqrt
assert check_round() == 0
assert n_sqrt>10_000
assert len(ns['ts'])==111 and len(ns['CE'])==260
assert len(ns['out'])==110 and all(len(q)==0 for q in ns['bad'])
print('guard: exact input sqrt enclosure points',n_sqrt,'rectangles',len(ns['out'])*(len(ns['CE'])-1),flush=True)
