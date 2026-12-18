#!/usr/bin/env python3
"""Sharp two-sided grade-age rate on actual integer kernel outputs."""
from itertools import product
from sympy import Matrix,eye,zeros
from cyclotomic_bit_atlas import smith
from six_edge_primitive_price import kernel_image
from native_relative_price_refinement import power_matrix

def check(p,m,d,e):
    t=(d-e)%m
    Z=power_matrix(p,m,t)
    A=Matrix.hstack(eye(m),zeros(m,m))
    Y=kernel_image(Matrix.hstack(Z,Z),A)
    assert smith(Y)==[1]*(m-t)+[p]*t
    grade=[]
    for j in range(m):
        a,b=(j-d)%m,(j-e)%m
        k=(a+t-b)//m
        assert Z[b,a]==p**k
        g=smith(kernel_image(Matrix([[p**k,p**k]]),Matrix([[1,0]])))
        assert g==[p**k]
        grade.append(k)
    assert sum(grade)==t
    assert t-m*grade[0]==(-e)%m-(-d)%m
    return grade

if __name__=='__main__':
    count=0
    for p,m in product((2,3,7,47),range(2,13)):
        for d,e in product(range(m),repeat=2):
            c=check(p,m,d,e)
            if (d,e)==(0,1):assert c==[0]+[1]*(m-1)
            if (d,e)==(1,0):assert c==[1]+[0]*(m-1)
            count+=1
    print(count,'exact grade-age profiles, including 88 sign-sharp primitive cases')
