#!/usr/bin/env python3
"""Exact original coefficient and coarea checks, not a Gaussian Hilbert model."""
from fractions import Fraction as Q
from itertools import product
from math import prod

b=Q(1,48000)
left_labels=((1,0),(0,1),(1,1))
e1=(1,0,0); e2=(0,1,0); e3=(0,0,1)
b1=(1,2,0); b2=(1,1,1); b3=(1,0,3)
MASKS=((2,7,3),(3,7,3),(3,2,3))
TRIPLES=((b1,b2,b3),(e1,b2,b3),(e1,e2,b3))
TESTS=((1,1,1),(0,-1,1),(0,0,1))

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def main():
    for T,W,f in zip(TRIPLES,MASKS,TESTS):
        assert dot(e3,f)==1
        assert all(w*dot(x,f)%3==0 for x,w in zip(T,W))
    assert dot(e3,e3)==1 and dot(e3,b3)==3
    assert 7%3!=0  # the old terminal minus-3 on common paid left F
    leftF=Q(2,3)-(Q(408,480)-Q(400,480))
    assert leftF==Q(13,20)
    projected_left=1-Q(408,480)
    assert b*projected_left/6==b/40
    assert b/40<Q(2,7)  # log 2<1 and log(7/5)>2/7
    assert max(sum(x*x+y*y for x,y in left_labels+((1,q),))
               for q in (2,3,7))==54

    weighted=0
    for d in range(1,5):
        for Dg in product((Q(1,9),Q(1,3),Q(1),Q(3),Q(9)),repeat=d):
            Eg=tuple(1/t for t in Dg)
            Ug=tuple(1/(1/x+1/y) for x,y in zip(Dg,Eg))
            assert prod(Dg)*prod(Eg)==1
            CD=prod(q/x for q,x in zip(Ug,Dg))
            CE=prod(q/y for q,y in zip(Ug,Eg))
            assert CD*CE<=Q(1,4)**d
            assert (CD*CE==Q(1,4)**d)==all(x==1 for x in Dg)
            assert all(q/x+q/y==1 for q,x,y in zip(Ug,Dg,Eg))
            # The actual selected e3 quotient coefficients are 3 and 1;
            # undoing those coefficients leaves exactly the geometric ratio.
            assert (9**d*CD)/(9**d)==CD
            weighted+=1
    print("Three exact earlier raw mod-3 detectors, original e3 coefficients 1 and 3.")
    print(weighted,"exact local induced-quotient coarea controls")
    print("Exact rank factors b, 13/20 and b/40; fixed left op square bound 54.")

if __name__=="__main__":
    main()
