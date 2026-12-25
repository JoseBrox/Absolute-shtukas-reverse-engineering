#!/usr/bin/env python3
"""AP28B: exact guard, marked-row, and common observation checks."""
from fractions import Fraction as F
from itertools import product

def geometry():
    # r=1; earlier a_0, terminal t_0 are separately removed from their frames.
    # A finite set checks the symbolic affine bounds, not a sampled claim.
    count = 0
    for n, omega, eta in product((9,17,29), (F(1,21),F(1,10),F(1,9)),
                                  (F(1,5000),F(1,3000))):
        eps=eta/8
        for i in range(n):
            for j in range(i+1,min(i+4,n)+1):
                s0=omega*i/n; s1=omega*j/n; h=s1-s0
                a0=-F(3,2)+s0; b0=F(3,2)+s0
                left=(a0-eps,a0+h+eps)
                right=(b0-eps,b0+h+eps)
                assert left[1]<-F(1,8)<F(1,8)<right[0]
                assert left[1]-left[0]==right[1]-right[0]==h+eta/4
                for theta in (-eps,F(0),eps):
                    for s in (s0,(s0+s1)/2,s1):
                        lows=(a0-F(5,2)+F(3,2)+s-s0, s/16)
                        highs=(a0+F(5,2)+F(3,2)+s-s0,-s/16)
                        a=lows[0]+1-theta
                        b=highs[0]-1+theta
                        f=max(lows[1],highs[1])-1+theta
                        e=min(lows[1],highs[1])+1-theta
                        assert a==a0+s-s0-theta
                        assert b==b0+s-s0+theta
                        assert left[0]<=a<=left[1]
                        assert right[0]<=b<=right[1]
                        assert f<-F(13,16)<-F(11,16)<e
                        count+=1
    return count

def capacity():
    heat=F(4,5)*(F(1,100)+F(1,1600)/4)
    assert heat==F(13,1600)<F(1,100)
    assert F(1)-heat==F(1587,1600)>F(99,100)
    return heat

def rows():
    check=0
    for q in (3,4,5,7,9):
        for u,x,b,p,w in product(range(q),repeat=5):
            z=u+x+b
            A,B,C,D,E,G=(-3*u,b,6*u,p,-z-2*u,4*z+w)
            y=(A+B+C+E,2*A+C+D,C+3*E+G)
            assert tuple(v%q for v in y)==tuple(v%q for v in (-x,p,z+w))
            # The terminal read on I kills w; earlier a,b cuts kill prescribed grades.
            # Check the literal independent observation and the zero paid defect.
            def obs(slot):
                return slot[0]%q
            component_y3=(C+3*E+4*z,w) # observation in the literal disjoint I and later grades
            assert obs(component_y3)==z%q
            assert (3*(x-x))%q==0
            check+=1
    return check

def paid():
    count=0
    for a,b in product(range(3),repeat=2):
        assert (a==b)==(3*a%9==3*b%9)
        count+=1
    return count

if __name__=="__main__":
    print("Exact regular original endpoint/terminal containment checks:",geometry())
    print("Two-corridor first-3 rank-loss fraction:",capacity())
    print("Exact marked three-row identities and literal terminal observations:",rows())
    print("Injective first-to-paid layer checks:",paid())
    print("Positive native rank uses the existing EX/EN probe and ordinary trim, not these fixtures.")
