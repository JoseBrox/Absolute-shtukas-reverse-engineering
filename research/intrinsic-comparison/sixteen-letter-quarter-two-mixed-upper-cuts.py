"""Supplement to QM6. Exact constants for the shared-endpoint argument.

Proposed by @artuskg (AI-assisted research)
CPython 3.12, standard library only. Run with assertions enabled.
Requires the sibling QM4 certificate, pinned by SHA-256 below.
"""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError("Run without -O")
cert = Path(__file__).with_name("sixteen-letter-quarter-mixed-all-upper-cuts.py")
if sha256(cert.read_bytes()).hexdigest() != "bbccbf58228d1e72c713bc9ef5c62cb4a9ed4cf023538e7677e68feafdab244a":
    raise RuntimeError("unexpected QM4 input")
src = runpy.run_path(str(cert))
S, H, col, up = [src[key] for key in ("S", "H", "column", "up")]
pl, ph = src["pl"], src["ph"]
tl, th = src["tail_lo"], src["tail_hi"]
X = src["X"]
assert H == 10000
a0 = 6400
rootlo, roothi = 141421356, 141421357
R = 100000000
assert rootlo**2 < 2*R**2 < roothi**2

def c_upper(j):
    # Density of a scaled half normal at j/H, rounded up in units of 1/S.
    assert j >= 0
    return up(2*roothi*ph[j*rootlo//R],R)

def C_tail(j):
    assert j >= 0
    return 2*th[j*rootlo//R]

def exp_upper(x):
    # For x between zero and one, after term 24 the first omitted
    # term and a geometric tail bound the error.
    assert 0 <= x <= 1
    s = z = F(1)
    for i in range(1,25):
        z = z*x/i
        s += z
    return s+z*x/(25-x)

# Probability T<=0 on S>.64. The last cell extends to infinity.
upper = sum(c_upper(i)*C_tail(i)*C_tail(a0-i-1) for i in range(a0))
num = F(upper, H*S**3)+F(C_tail(a0)**2,2*S**2)
den = 1-(1-2*F(tl[a0],S))**2
assert num/den < F('.42') and F(C_tail(a0),2*S) < F('.19')
assert (1+F('.195')*(1-2*F('.42')))*F('.97') > 1
print("conditional negative probability upper, rounded up x 1e6",
      up(num.numerator*den.denominator*10**6,num.denominator*den.numerator))

# The likelihood ratio at y=0 and the floor on positive y.
p0 = F(c_upper(a0), 2*pl[0])
assert p0 < F('.94')
Fa = 1-F(2*tl[up(a0*roothi,R)],S)
assert Fa < F('.635')
assert F('1.28')*F('1.13') + F('.94')*F('1.6')*F('.42') < F('2.1')
assert F('4.51')/F('.999996')-1 < F('3.52')
assert F('2.507')**2 > 2*F('3.142')
h = F('.829') + 1/(F('.823')*25)
ratio = F('2.507')*h*exp_upper(F('1.08')/5)/(4*F('1.516')*F('.770')*F('.96'))
assert ratio < F('.62')
assert F('2.1')*F('.62')/(2*5**3) < F('.006')

# Integrate the positive part of f(T|A=.64)-.94 f(T) against
# the upper envelope of the central excess over the floor.
assert a0 in X and X[0] == 10
loss = F('3.52')*F('2.1')*F(1, 2*10**6)
count = 0
for a,b in zip(X,X[1:]):
    if b > a0:
        break
    rmax = col(a,b)[3]
    f = F(c_upper(a0-b),S)-F('.94')*F(4*pl[b]*tl[b],S*S)
    cost = F(rmax,2*tl[b])/F('.999996')-1
    loss += max(0,f)*max(0,cost)*F(b-a,H)
    count += 1
assert loss < F('.03')
assert F('.635')+F('.94')*F('.3365')+F('.03') < 1
print("central excess cells",count,"upper, rounded up x 1e6",
      up(loss.numerator*10**6,loss.denominator))

# Conditional A given S=x has N(x/2,1/4) law on (0,x).
# At z=3.5 give F_5(z) a lower bound and F_6(z) an upper bound.
def cdf5lower(j):
    return F(S-th[2*j-5*H]-th[5*H], S-2*tl[5*H])

def cdf6upper(j):
    return F(S-tl[2*j-6*H]-tl[6*H], S-2*th[6*H])

assert cdf5lower(35000) > F('1.15')*cdf6upper(35000)
assert F(tl[5*H]-th[6*H], S) > F('2e-7')
assert F(C_tail(5000),S) < F('.48')
assert F('.5')*F('.52')/(F('.5')*F('.52')+F('.48')) > F('.35')
assert F('.15')*F('.35') > F('.05')
assert F('.5')*F('.5')*F('2e-7') == F('5e-8')

# The residual covariance and the three-cut reserve.
assert 1-2*F('2e-8')-2*F('2.4e-8')-2*F('.002')*F('.158') > F('.9992')
assert 1-2*F('2e-8')-2*F('.152')-2*F('.002') > F('.69')
assert 2*(1-F('.002'))/(1-2*F('.002')) < F('2.01')
assert F('2.01')*F('.152') < 1
assert F('2e-8')-F('.002')*F('.848') < -F('.002')*F('.158')
assert F('.002')*F('.848')*F('.9995') > F('.0002')
assert F('.0002')*F('.4') > F('2.4e-8')
assert F('.0002') > 450000*F('4e-10')
for left,right in [('1.25e-6','1.02e-6'),('.045','.000021'),
                   ('.45','.42'),('.994','.993')]:
    assert F('.9992')*F(left)-(1+F('2e-8'))*F(right)>F('2e-7')
assert 2*F('2e-8')*F('.152') < F('2e-7')*F('.05')
assert 2*F('2e-8')*F('2.4e-8') < F('2e-7')*F('5e-8')
print("conditional cut and residual bounds passed")
