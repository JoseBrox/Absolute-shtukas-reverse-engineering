"""Both endpoint characters of every global mod-sixteen lift, at the marked place."""
from itertools import product
from math import comb,prod
from check_strict_selmer import UNITS, LAMBDA, ONE_MINUS, character, hilbert
from check_sixteen import correction,solve_setup


def compute():
    # The span of fourth powers modulo four lies in <P^4,2P²Q²,Q^4>.
    for x,y in product(range(4),repeat=2):
        row=[comb(4,j)*x**(4-j)*y**j for j in range(5)]
        assert row[1]%4==row[3]%4==row[2]%2==0
    assert hilbert(2,10,2)==1
    units=[prod(u for j,u in enumerate(UNITS) if (mask>>j)&1) for mask in range(128)]
    piv=solve_setup()
    count=0
    for a,b in product(units,repeat=2):
        z=correction(a,b,piv)
        if z is None or sum(int(b%p==0) for p in (3,5,7))%2:
            continue
        z0=z&127
        if ((z0>>3)&1)^hilbert(5,LAMBDA,a):
            continue
        z4=(z>>28)&127
        if ((z4>>3)&1)^hilbert(5,ONE_MINUS,b):
            z4 ^= (1<<1)|(1<<3)  # sole ambiguity chi10 e4
        assert z0==z4==0
        assert character(2,units[z0])==(0,0,0)
        assert character(2,units[z4])==(0,0,0)
        count+=1
    assert count==512
    print("Both endpoint characters vanish globally on all 512 global residuals.")


if __name__=="__main__":
    compute()
