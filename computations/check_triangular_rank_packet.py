"""Exact packet counts, covariance knob and fixed-rank margins."""
from fractions import Fraction as F
from itertools import product
from check_asymmetric_hidden_phase import p,A
from check_tail_visible_phase import eps,sigp

eta=F(1,1000); tau=F(1,2**100)
assert F(1,4)-eta**2>F(49999,100000)**2
assert sigp[0]>F(16,25)
assert 2*eta**2/(2*F(63,100))<F(2,10**6)
assert F(1,25)-F(4,10**6)-2*tau>F(1,30)
assert 128*tau<eta**2
assert F(49999,100000)*1000/F(5,2)-19>180
assert F(1,2)*1001/F(5,2)+19<220
assert eta**2*1001/F(5,2)<F(1,1000)
assert F(1,361)+F(2,4096)+F(1,100)+F(1,8)<F(14,100)
assert F(4,5)*p[0]*1000>324
assert eps[0]*180>33 and F(2,5)*270>2*eps[1]*220
assert 324-F(1,1000)+33-8>345
assert F(1001,3)+F(1,1000)+A[1]+4+F(8,5)+4<345
assert F(99,100)*(F(86,100)-F(57,100))-F(1,100)>F(1,4)

def on(i,j,n):
    return i+j<n+1 or (i+j==n+1 and i<=n//2)
for n in (2,4,8,16,32,64,128):
    assert sum(on(i,j,n) for i,j in product(range(1,n+1),repeat=2))==n*n//2
# Exact common knob on a small rational symmetric score array.
V=[F(-2),F(-1),F(1),F(2)]
E=lambda f:sum(f(p,w) for p,w in product(V,V))/len(V)**2
assert E(lambda p,w:p*w)==0
assert E(lambda p,w:w*w)==E(lambda p,w:p*p)
assert E(lambda p,w:-w*w)==-E(lambda p,w:p*p)
print("Triangular packet balance, covariance knob, exact fixed-cut inequalities pass.")
# Exact Jensen gap at a straddling score, and the triangular mask moves
# exactly half the cells rather than escaping in normalized rank mass.
pos=lambda x:max(x,F(0))
for a,b in [(F(-1,5),F(3,10)),(F(-2,3),F(1,7)),(F(1,8),F(1,4))]:
    gap=(pos(a)+pos(b))/2-pos((a+b)/2)
    assert gap>=0
    if a*b<0: assert gap==min(abs(a),abs(b))/2
    else: assert gap==0
print("Strict pre-quantile mixture Jensen diagnostic checked.")
