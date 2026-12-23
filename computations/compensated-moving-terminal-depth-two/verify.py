#!/usr/bin/env python3
"""Exact strict clock, ordinary-colon, and mesh arithmetic for the compensated box."""
from fractions import Fraction as F
from math import comb

b, mu = F(1, 4800), F(7, 18)
a1, a2, a3, v0, a_max = F(2, 3), F(3, 4), F(5, 6), F(2, 3), F(404, 480)

def conv(x,y):
    z=[F(0)]*(len(x)+len(y)-1)
    for i,xi in enumerate(x):
        for j,yj in enumerate(y):
            z[i+j]+=xi*yj
    return tuple(z)

def binom(n,p):
    return tuple(comb(n,k)*p**k*(1-p)**(n-k) for k in range(n+1))

def at(x,j):
    return x[j] if 0<=j<len(x) else F(0)

def cap(x,h,c=0):
    return sum(min(h,max(0,j-c))*z for j,z in enumerate(x))

def cap_by_tails(x,h,c=0):
    return sum(sum(x[c+i:]) for i in range(1,h+1))

def one(s):
    v=v0-2*s/3
    r,l=(a3+s-a1)/3,v/2
    assert 0<r<l<1 and r+l==mu
    assert a1<a2<=a2+b<a3+s<a_max
    assert 0<v<F(400,480)<a_max
    return r,l

def main():
    grid=(-b,-b/2,F(0),b/2,b)
    count=0
    monotone=0
    laws={}
    for s in grid:
        r,l=one(s)
        a=r*l
        da=F(5,54)-2*s/9
        assert a==F(1,54)+5*s/54-s*s/9 and da>0
        seed=(1-mu+a,mu-2*a,a)
        assert seed==conv(binom(1,r),binom(1,l))
        law=(F(1),)
        for n in range(1,9):
            old,law=law,conv(law,seed)
            differential=tuple(n*da*value for value in conv(old,(F(1),F(-2),F(1))))
            assert sum(law)==1 and law==conv(binom(n,r),binom(n,l))
            assert cap(law,2*n)==n*mu
            assert law[0]==(1-mu+a)**n
            laws[s,n]=law
            for h in range(2*n+2):
                assert cap(differential,h)==-n*da*at(old,h-1)
                for k in range(n+1):
                    observed=cap(law,h,2*k)
                    assert observed==cap_by_tails(law,h,2*k)
                    assert 0<=cap(law,h)-observed<=2*k
                    count+=1
    for s0,s1 in zip(grid,grid[1:]):
        for n in range(1,9):
            for h in range(1,2*n):
                assert cap(laws[s0,n],h)>cap(laws[s1,n],h)
                monotone+=1
    assert conv(binom(1,one(F(0))[0]),binom(1,one(F(0))[1]))==(F(17,27),F(19,54),F(1,54))
    assert cap(laws[-b, 1], 1) - cap(laws[b, 1], 1) == F(1, 25920)
    assert cap(laws[-b, 1], 2) == cap(laws[b, 1], 2) == mu
    # Mesh widths in the original normalized quantile variables.
    beta_R=F(2,3)
    beta_L=(1+F(2,3))/2
    assert beta_R+beta_L==F(3,2)
    assert a3+b==F(4001,4800)
    assert (a3+b)*a_max==F(404101,576000)
    assert 6+F(2*6,3)<24
    assert max(2*6,6+F(2*6,3))+(6+F(6,2)+F(2*6,6))<24
    print(count,"finite clipped/ordinary colon identities and derivative controls")
    print(monotone,"strict inequalities at distinct readings and interior depths")
    print("Both means move; their sum is 7/18. Source-width constants 2/3, 5/6.")
    print("24 sigma tightening and exact common capacity 576000/404101 verified.")

if __name__=="__main__":
    main()
