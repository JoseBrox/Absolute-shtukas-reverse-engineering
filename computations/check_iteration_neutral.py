"""Exact polynomial checks for the iterated capacity coefficient formula."""
from fractions import Fraction as Q
from itertools import product

def mul(a,b):
    z=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):z[i+j]+=x*y
    return z

def power(a,d):
    z=[Q(1)]
    for _ in range(d):z=mul(z,a)
    return z

def main():
    cases=0
    for A,d in product((2,3,6,30),range(2,5)):
        pol=[Q(0),Q(1)]
        for n in range(1,4):
            pol=power(pol,d);pol[0]-=1;pol=[x/A for x in pol]
            D=d**n; ell=(D-1)//(d-1)
            assert len(pol)==D+1 and pol[-1]==Q(1,A**ell)
            cases+=1
    print(f'{cases} exact iterated polynomial degree and leading coefficient checks')
if __name__=='__main__':main()
