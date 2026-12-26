#!/usr/bin/env python3
"""Exact AP28Q margin and literal-reader guards; standard library only."""
import hashlib,itertools,json,sys
from fractions import Fraction as Q
src=json.load(sys.stdin)
assert set(src)==set('wxdnfhocq')
for k,h in [
    ('h','2e842d2565c04fe78bbd36e1189faf8e63e26b27bdc569e61d62fa02dd1a5d92'),
    ('o','b8b0750bb6c445c09f38b811f1317492173124c3fb8e0e45f6e0301330a28b3e'),
    ('c','ba6fa7d2cc4f3a8c4e1210062b8570729866b6aef18fa7a94890ab7a7f6c77cc'),
    ('q','31c8bba111f88f5725ba766a448d9e22177fe91667e1f70fd69aa8441aceaae1')]:
    assert hashlib.sha256(src[k].encode()).hexdigest()==h
for k,h in [('w','4ec4ba21b29038f0eb9bf2f54962922378587d44'),
            ('x','4f78b9b697587add1dd64d147ed4f3983f0226dd'),
            ('d','8ee8b9a9f9e1b485e562ffd6a07a751a23c5f32e'),
            ('n','350950db286462504f5e585bf4d2b2e1741fd4e7'),
            ('f','b17304eba9873330bf397d35b7eaacc0879f2600')]:
    a=src[k].encode(); assert hashlib.sha1(f'blob {len(a)}'.encode()+b'\0'+a).hexdigest()==h
assert 'X>1.99' in src['f'] and 'left-valued' in src['f']
def atan_bounds(x):
    low=sum(((-1)**j*x**(2*j+1)/(2*j+1) for j in range(20)),Q(0))
    return low,low+x**41/41
a,b=atan_bounds(Q(1,5)); c,d=atan_bounds(Q(1,239))
pi_l,pi_u=16*a-4*d,16*b-4*c
c_l,c_u=Q(39894228040,10**11),Q(39894228041,10**11)
assert 2*pi_u*c_l*c_l<1<2*pi_l*c_u*c_u
def cdf_bounds(x):
    v=Q(0); p=Q(1)
    for j in range(20):
        v+=p*x/(2*j+1)
        p*=-x*x/(2*(j+1))
    return Q(1,2)+c_l*v,Q(1,2)+c_u*(v+p*x/41)
for lo,hi,u in [(430,431,Q(2,3)),(674,675,Q(3,4)),(967,968,Q(5,6))]:
    assert cdf_bounds(Q(lo,1000))[1]<u<cdf_bounds(Q(hi,1000))[0]
r=Q(1,192000000); ep=r/16384
u=Q(674,1000)-3*r
a=Q(431,1000)+3*r
tmin=Q(967,1000)-Q(1,96000)-r/128
tmax=Q(968,1000)-Q(1,96000)+r/128
losses=(u-a,2*u,2*(Q(199,100)-tmax))
assert min(losses)>Q(242,1000)
assert u-r-ep<Q(4,5) and Q(675,1000)+4*r+ep<Q(4,5)
assert tmax+r+ep<Q(11,10)
assert tmax+2*r<Q(6,5)
assert max(9*r,Q(81,100)-u+r+ep,Q(6,5)-tmin+r+ep)<min(losses)
assert Q(81,100)-u+r+ep<Q(137,1000)
assert Q(6,5)-tmin+r+ep<Q(234,1000)
# Actual offset margins, same fixed C_L,C_R/H_* across tested readings.
margins=0
for H,sfactor,theta,sgn in itertools.product((r/128,r/64,r/32,r/16),
                                             (0,Q(1,2),1),(-ep,0,ep),(-1,1)):
    s=H*sfactor
    la,ra=sgn*5*r/2+s,sgn*5*r/2+s
    for ell in (-3*r/2-ep,-3*r/2+H+ep):
        assert la-ell+r-theta<9*r
    for ell in (3*r/2-ep,3*r/2+H+ep):
        assert ell-ra+r-theta<9*r
    margins+=1
# Exact scalar consequences of the two unchanged source rows on each corridor.
def row(A,B,C,D,E,F): return A+B+C+E,2*A+C+D,C+3*E+F
algebra=0
for A,B,F in itertools.product((-3,0,2,5),repeat=3):
    left=(A,0,-2*A,0,A,F)
    right=(0,B,0,0,-B,F)
    p0,p1,p2=row(*left); q0,q1,q2=row(*right)
    assert (p0,p1)==(q0,q1)==(0,0)
    assert F-p2==-A and F-q2==3*B
    assert row(0,0,0,A,0,F)==(0,A,F)
    algebra+=1
columns=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
assert tuple(c[1] for c in columns)==(2,0,1,1,0,0)
assert tuple(c[2] for c in columns)==(0,0,1,0,3,1)
for q in (2,3,7):
    ll=((1,0),(0,1),(1,1),(1,q))
    assert tuple(c[0] for c in ll)==(1,0,1,1)
def dual(q,t): return 3-2*(q+1)*t+(q*q+2)*t*t
assert dual(7,Q(8,51))==Q(89,51)
assert dual(2,Q(1,2))/9==Q(1,6)
assert dual(2,Q(4,11))/9==Q(65,363)
assert dual(3,Q(4,11))==Q(17,11)
print("9 exact pins: original W, DJ, EN, EX, prior right crop, AP28H/O/O companion, and paired AP28Q")
print(f"{margins} literal current earlier-corridor guards and exact Gaussian margin certificates")
print(f"{algebra} signed corridor/two-late-row controls; exact literal reader coefficients")
print("Exact optional left dual on the same right-literal neutral input")
print("No left quotient, neutral inverse, or arbitrary active crop bound inferred")
