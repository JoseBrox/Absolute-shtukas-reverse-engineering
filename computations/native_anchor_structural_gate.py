#!/usr/bin/env python3
"""Actual anchored projection matrices and finite equal-slope persistence tests."""
from itertools import product
from fractions import Fraction
from native_relative_price_refinement import power_matrix
from cyclotomic_bit_atlas import smith

def projection():
    count=0
    for p,N in product((2,3,5,47),range(1,10)):
        for r,s in product(range(N),repeat=2):
            a=min(r,s)
            d,e=smith(power_matrix(p,N,r-a)),smith(power_matrix(p,N,s-a))
            assert d==[1]*(N-r+a)+[p]*(r-a)
            assert e==[1]*(N-s+a)+[p]*(s-a)
            assert sum(x%p==0 for x in d+e)==abs(r-s)
            assert (d==e==[1]*N)==(r==s)
            count+=1
    return count

def offsets(j,budget):
    if j==0:
        yield ()
        return
    for v in range(-budget,budget+1):
        for u in offsets(j-1,budget-abs(v)):
            yield (v,)+u

def slopes():
    count=0
    diffs=list(product((-1,0,1),repeat=4))
    for m,t in product(range(2,9),(-2,-1,1,2)):
        for u in offsets(4,m-1):
            avg=Fraction(sum(u),4)
            assert abs(avg)<=Fraction(m-1,4)
            tv=sum(abs(u[i]-u[i+1]) for i in range(3))
            V=sum(abs(v-avg) for v in u)
            assert V<=4*tv
            for b in diffs:
                delta=t*sum(b)
                if delta<=0:continue
                gap=m*delta+sum(x*y for x,y in zip(u,b))
                assert gap>=Fraction(3*m*delta,4)-V
                if tv==0:assert gap>=Fraction(3*m*delta,4)
                count+=1
    return count

if __name__=='__main__':
    print(projection(),'actual root Smith projection pairs')
    print(slopes(),'exact finite equal-slope persistence comparisons')
