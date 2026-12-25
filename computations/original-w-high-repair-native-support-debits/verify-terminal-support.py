from fractions import Fraction as Q
from itertools import product

s_hi=Q(1,48000*100000*100)
eps_hi=s_hi/8
assert eps_hi<Q(1,10**10)
b_lo=2*Q(".20")+3*Q(".66")-Q(".99")-Q(".20")
b_hi=2*Q(".93")+3*Q(".70")-Q(".94")-Q(".20")+Q(29,4)*s_hi
assert 0<b_lo<b_hi<Q("2.9")
# The actual GL2 permutation swaps the two letters' bits.
def paths(x,y): return x,y,x^y
for x,y in product((0,1), repeat=2):
    a,b,c=paths(x,y)
    assert paths(y,x)==(b,a,c)
assert Q(4,17*3*3**8)>Q(".0000119")
assert Q(1,12*2**23)<Q(1,10**8)
assert Q(1,10**5)**2/69>Q(1,10**12)
beta=Q(9,10**13)
assert Q(1,10**12)-Q(1,20*2**50)>beta
assert 4-Q(2,32)>Q(7,2) and 14+Q(2,32)<15
assert (Q(1,4)+eps_hi)/Q(7,2)<Q(1,10)
assert 1-Q(1,10)**2>Q(".99")**2
assert Q("2.9")+Q(1,8)<Q("3.1")
assert (Q("3.1")+Q(6,10))/Q(".99")<4
assert Q(1,3*3**8)>Q(1,20000)
assert Q(7,2)*32==112
assert 15*20000*2*16*32**2==9830400000<10**10
# e is band width, d is gap over the lip; all are actual score units.
for e in (eps_hi/2,Q(1,10**50)):
    for d in (0,e,Q(1,100),Q(1,4)):
        D=e+d
        theta=e/(32*D)
        assert theta<=Q(1,32)
        from_cell_integral=D*theta*beta*theta/Q(300000*2*16)
        assert from_cell_integral>=beta*e*e/(10**10*D)
        if d==0: assert beta*e*e/(10**10*D)==beta*e/10**10
print("actual Q/P-to-Q/R arm relabeling and normalized Mills seed verified")
print("exact near-lip kernel constants and epsilon squared over epsilon-plus-gap bound")
print("same-site earlier-cap loss; ordinary weighted debit remains input-dependent")
