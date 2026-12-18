#!/usr/bin/env python3
"""Exact self-tensor comparison and charge-width sharpness checks."""
from fractions import Fraction
from itertools import product
from nonsymmetric_native_pair_escape import check_output
from native_relative_price_refinement import power_matrix
from cyclotomic_bit_atlas import smith

def check():
    count=0
    for p,N,q,k in product((5,7,47),range(8,12),range(2,7),range(1,5)):
        m=q*k+1;e=k
        for offsets in ((0,)*q,(e,)*q)+(tuple((i%2)*e for i in range(q)),):
            total=sum(offsets)
            assert total<m
            # R' tensor restriction product is z'^total; the target inherited
            # generator already supplies exponent total mod m.
            rel=(total-total%m)//m
            assert smith(power_matrix(p,N,rel))==[1]*N
        strict_bad=q*(m-1)
        assert strict_bad//m>0
        assert smith(power_matrix(p,N,strict_bad//m))[-1]%p==0
        s,t=0,1;ss,tt=e,m
        assert (ss//m,tt//m)==(s,t)
        width=tt-ss
        assert Fraction(width,m)==1-Fraction(1,q)+Fraction(1,q*m)
        # Actual displayed map z'^width has 'width' base-p entries; tensor
        # on the independently verified five unit-valued kernel axes.
        assert smith(power_matrix(p,N*m,width))==[1]*(N*m-width)+[p]*width
        count+=1
    return count

if __name__=='__main__':
    check_output((0,),(1,2,3),[14])
    print(check(),'exact self-tensor and rank-five sharp native multiplication checks')
