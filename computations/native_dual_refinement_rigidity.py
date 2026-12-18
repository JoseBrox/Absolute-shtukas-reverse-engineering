#!/usr/bin/env python3
"""Grade-exact checks of the inherited duality gate."""
from itertools import product
from native_relative_price_refinement import power_matrix
from cyclotomic_bit_atlas import smith


def check(p,N,m,d):
    r=(-d)%m; s=d%m
    ds=(-d)%(m*N)
    chosen=[i for i in range(m*N) if (i+d)%m==0]
    chosend=[i for i in range(m*N) if (i+ds)%m==0]
    assert chosen==list(range(r,m*N,m))
    assert chosend==list(range(s,m*N,m))
    assert r+s==m*int(d%m!=0)
    # Calculate evaluation in the full fine-ring basis: xy=z^(r+s).
    fine_eval=power_matrix(p,m*N,r+s)
    I=list(range(0,m*N,m))
    restricted_eval=fine_eval[I,I]
    assert restricted_eval==power_matrix(p,N,int(d%m!=0))
    assert smith(restricted_eval)==[1]*(N-int(d%m!=0))+[p]*int(d%m!=0)
    baseext=smith(power_matrix(p,m*N,r))
    assert baseext==[1]*(m*N-r)+[p]*r
    assert (r==0)==(s==0)==(d%m==0)
    assert r <= (m-1)*int(d%m!=0)

if __name__=='__main__':
    count=0
    for p,N,m in product((2,3,7),range(1,7),range(1,6)):
        for d in range(m*N):
            check(p,N,m,d)
            count+=1
    print(count,'exact grade-by-grade inherited evaluation and base extension checks')
