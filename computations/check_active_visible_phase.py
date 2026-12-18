"""Small exact checks for the active/visible Gaussian phase proof."""
from fractions import Fraction as F
from itertools import product
from check_asymmetric_hidden_phase import p, gap, errsq_upper, A, c, sig

eps=F(1,100)
assert p[1]<F(5,12)
assert sig[1]<F(7,10)
assert sig[0]**2-2*eps**2>F(67,100)**2
assert 2*eps**2/(2*F(67,100))<F(1,1000)
assert gap[0]-F(21,10)*F(63,1000)>F(57,1000)
assert F(57,1000)-2*(F(1,1000)+eps)==F(35,1000)
# Uniform error and finite threshold consequence.
C=F(41,10)
assert (C-3*eps)**2>F(49,100)*32
assert (1-2*p[1])/5>F(1,30)
assert 300*F(1,30)-2*C==F(9,5)
assert F(16,2**10)<F(1,5)  # clip loss ratio: 16 exp(−231879)
assert F(9,5)-F(1,5)-2*F(1,4)>0

# Choose representative physical contrast ranks at sign/phase boundaries.
# A state is (r_e,r_f,m_e,m_f,B,H_e,H_f,Z_e,Z_f); parity bits and
# both physical contrast-bin indices must remain literal.
def local(v,e):
    u=list(v);j=v[e];u[4]=(u[4]+j//2)%64
    h,z=(5,8) if e==0 else (6,7)
    if j>=32 and u[h]==u[z] and u[h] in (3,4):
        u[h],u[z]=7-u[h],7-u[z]
    return tuple(u)
ranks=(0,1,31,32,33,63)
slots=(0,3,4,7)
for e,f,m,n,b,h0,h1,z0,z1 in product(ranks,ranks,range(2),range(2),
                                     (0,31,63),slots,slots,slots,slots):
    v=(e,f,m,n,b,h0,h1,z0,z1)
    a=local(v,0);b=local(v,1)
    assert a[:4]==b[:4]==v[:4]
    assert local(a,1)==local(b,0)
v=(32,0,0,1,0,3,0,0,3)
assert local(v,0)[8]!=v[8]    # the displayed visible private projector is moved
v=(31,0,0,1,0,3,0,0,3)
assert local(v,0)[8]==v[8]    # the visible exchange really depends on active D
print("Exact phase commutation and bound checks passed.")
