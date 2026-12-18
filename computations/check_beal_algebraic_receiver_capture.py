#!/usr/bin/env python3
"""Finite rational controls for the algebraic receiver-capture argument.

These verify scalar square-zero loss bounds and exact-kernel arithmetic,
not density of algebraic numbers in C_p or the actual untilt construction.
"""
from fractions import Fraction as F
from itertools import product

Z=(F(0),F(0))
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def neg(x):return (-x[0],-x[1])
def mul(x,y):return (x[0]*y[0],x[0]*y[1]+x[1]*y[0])
def inv(x):return (1/x[0],-x[1]/x[0]**2)
def value(x,p):
    if not x:return 10**9
    n,d=F(x).numerator,F(x).denominator
    v=0
    while n%p==0:n//=p;v+=1
    while d%p==0:d//=p;v-=1
    return v
def ord2(x,p):return min(value(a,p) for a in x)

def kernel_controls():
    n=0
    for p,a,b,t,s,L in product((2,3,5),range(4),range(4),(-2,0,2),(-1,0,1),range(1,4)):
        T=(F(p)**a,F(t,p))
        S=(F(p)**b,F(s,p))
        ratio=mul(S,mul(inv(T),inv(T)))
        loss=max(0,-ord2(ratio,p))
        y=(F(p)**loss,F(2)*p**loss)
        x=neg(mul(ratio,y))
        assert ord2(y,p)>=0 and ord2(x,p)>=0
        assert add(mul(T,x),mul(S,mul(inv(T),y)))==Z
        ep=(F(p)**(L+loss), -F(p)**(L+loss))
        yy=add(y,ep)
        xx=neg(mul(ratio,yy))
        assert ord2(add(xx,neg(x)),p)>=L
        assert ord2(add(yy,neg(y)),p)>=L
        assert add(mul(T,xx),mul(S,mul(inv(T),yy)))==Z
        n+=1
    return n

def conductor_controls():
    n=0
    for p,g,m in product((2,3,5,7),range(7),range(4)):
        d=(F(p)**g,F(p)**m)
        power=(F(p)**(2*g),F(0))
        q=mul(power,inv(d))
        assert ord2(q,p)>=0 and mul(d,q)==power
        n+=1
    return n

if __name__=="__main__":
    print("exact two-layer kernel perturbation models:",kernel_controls())
    print("isolated conductor precision models:",conductor_controls())
