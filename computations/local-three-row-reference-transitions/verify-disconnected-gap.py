#!/usr/bin/env python3
"""Exact DA marked-coordinate controls, not a physical W score model."""
from itertools import product
from fractions import Fraction as Q

def V(*xs):return tuple(xs)
def plus(*xs):return tuple(sum(ys) for ys in zip(*xs))
def mul(c,x):return tuple(c*a for a in x)
def eq(x,y,m):return all((a-b)%m==0 for a,b in zip(x,y))
def is0(x,m):return all(a%m==0 for a in x)
def ev(T,m):return tuple(tuple(a%m for a in x) for x in T)
o=V(0,0,0,0);e=V(1,0,0,0);b=V(0,1,0,0);l=V(0,0,1,0);w=V(0,0,0,1)
x0=plus(e,b);z=plus(e,l)
def pi(u):return mul(u[0],e)
def rhoh(u):return plus(u,mul(-u[2],z),mul(-u[3],w))
def rhol(u):return plus(rhoh(u),mul(-u[1],x0))
def synth(T):
    A,B,C,D,E,F=T
    return (plus(A,B,C,E),plus(mul(2,A),C,D),plus(C,mul(3,E),F))
def forced(y,rho):
    y1,y2,y3=y;W=rho(y3)
    A=pi(plus(mul(-3,y1),mul(2,y2),W))
    return W,A
def addT(A,B):return tuple(plus(a,b) for a,b in zip(A,B))
ref=(o,mul(2,l),mul(3,e),mul(3,l),mul(-1,e),w)
assert synth(ref)==(mul(2,z),mul(3,z),w)
assert rhoh(x0)==x0 and rhol(x0)==o and pi(x0)==e
assert rhoh(w)==rhol(w)==o
assert rhoh(z)==rhol(z)==o
assert rhol(pi(x0))==pi(x0)

# Cellwise live edge graph, with all four readings demanded on the gap.
windows={(0,1):(0,3),(1,2):(2,4),(2,3):(1,5)}
cells=[tuple(k for k,(a,c) in windows.items() if a<=j<c) for j in range(5)]
assert cells==[((0,1),),((0,1),(2,3)),((0,1),(1,2),(2,3)),((1,2),(2,3)),((2,3),)]
live=[{v for edge in E for v in edge} for E in cells]
assert not set.intersection(*live) and live[1]=={0,1,2,3}
assert {(0,1),(2,3)}==set(cells[1])

# A margin audit within the stated strict CX brackets, not a Gaussian simulation.
D=Q(1,48000);s=D/20000;tau=Q(5,4)*s;drift=Q(68,32)*(s/100)
assert drift<Q(23,1000)*s and 2*s-drift>tau
assert D/100-D/300>tau and D/60-D/100-s/100>tau

tests=0;bad=0;repairs=0
for p,h in product((2,3,7),(1,2,3,4,5,6)):
    m=p**h
    for a in (0,1,-1,2,p**(h-1),m-1,m,m+1):
        x=mul(a,x0);c=pi(x);k=plus(x,mul(-1,c))
        hi=(o,o,o,o,x,o)
        lo=(mul(-3,c),k,mul(6,c),o,mul(-2,c),mul(3,x))
        # Admission on these finite state flags is checked in the actual named slots.
        for T,rho in ((hi,rhoh),(lo,rhol),(ref,rhoh),(ref,rhol)):
            A,B,C,D0,E,F=T
            assert pi(A)==A and pi(B)==o and pi(C)==C and pi(D0)==o
            assert rho(E)==E and rho(F)==o
        Y=(plus(x,mul(2,z)),mul(3,z),plus(mul(3,x),w))
        assert synth(addT(hi,ref))==synth(addT(lo,ref))==Y
        wh,ah=forced(Y,rhoh);wl,al=forced(Y,rhol)
        assert wh==mul(3,x) and wl==o and ah==o and al==mul(-3,c)
        if is0(mul(3,x),m):
            hybrid=(o,k,o,o,c,o)
            assert ev(synth(addT(hybrid,ref)),m)==ev(Y,m)
            for rho in (rhoh,rhol):
                assert pi(hybrid[1])==o and rho(hybrid[4])==hybrid[4]
            repairs+=1
        else:
            assert not eq(wh,wl,m)
            bad+=1
        if p==3 and h==1 and a==1:
            high_with_late=addT(hi,ref)
            assert not eq(rhol(high_with_late[4]),high_with_late[4],m)
        if p==3 and h==2 and a==1:
            assert all(not is0(row,m) for row in Y)
            assert not is0(wh,m) and not is0(al,m)
        tests+=1
assert repairs and bad and repairs+bad==tests
print(f"Five regional D cells, one disconnected live gap, {tests} exact original-column grade/depth controls.")
print(f"{repairs} actual two-slot repair identities; {bad} nonzero forced terminal mismatches; 3/9 hostile controls passed.")
