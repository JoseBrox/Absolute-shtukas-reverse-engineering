from fractions import Fraction as Q
from itertools import product
from math import comb

r=Q(1,48000*1000*4)
a0=Q(0)
J=(a0-Q(9,4)*r,a0-Q(7,4)*r)
for theta in (-r/256,Q(0),r/256):
    tau=-r+theta
    a=[a0+(j-4)*r/2 for j in range(9)]
    t=[(j-4)*7*r/4 for j in range(9)]
    a0edge=min(a[:2])-tau
    b0edge=max(a[:2])+tau
    af=min(a)-tau
    bf=max(a)+tau
    assert a0edge==af==a0-r-theta
    assert b0edge==a0-Q(5,2)*r+theta
    assert bf==a0+r+theta
    assert b0edge<J[0]<J[1]<af<bf
    assert max(a[j] for j in (0,1,8))+tau==bf
    ef=min(t)-tau
    ff=max(t)+tau
    assert ff-ef==12*r+2*theta>0
    assert max(t[j] for j in (0,1,8))+tau==ff
    assert max(a)-J[0]-tau<6*r
    assert J[1]-min(a)-tau<6*r
assert Q('.44')+0<Q('.66') and Q('.66')-Q('.44')==Q('.22')
assert 2*Q('.66')>Q('1.3')
assert 2*(2-Q('.98'))>2
assert Q('.70')-Q('.42')+Q(17,4)*r<2*Q('.22')
assert Q('.98')-Q('.42')+Q(17,4)*r<3*Q('.22')
assert Q('.95')-Q('.50')==Q('.45')
for N in (20,33,99,601):
    n=N-2
    roster=[sum(comb(n,j)*4**j for j in range(k+1)) for k in (0,0,1,2)]
    assert sum(roster)==4+8*n+16*comb(n,2)
print("exact EA path9 endpoint strip and full original right-read exclusion budgets")

A,B,C,D,E,F=(1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1)
names=(A,B,C,D,E,F)
qs=(2,3,7,2,3,7)
assert qs[names.index(A)]==2 and qs[names.index(B)]==3
old_L4,new_L4=(1,2),(1,3)
assert tuple((d+2*e)/Q(3) for d,e in zip((1,0),new_L4))==old_L4
assert tuple(sum(t*w[i] for t,w in zip((-3,0,6,0,-2,0),names)) for i in range(3))==B
assert 3**2+6**2+2**2==49
# Characteristic polynomial of S_L^*S_L on label coordinates (1,4):
u,v,z=Q(1),Q(1,3),Q(5,9)
tr,det=u+z,u*z-v*v
assert tr==Q(14,9) and det==Q(4,9)
assert tr*tr-4*det==Q(52,81)
assert (tr+Q(8,9))/2/9==Q(11,81)<1  # using sqrt(13)<4
print("literal q=2 to q=3 full-left replacement and exact operator Gram polynomial")

checks=0
for p,h in product((2,3,5,7),(1,2,3)):
    n=p**h
    for v in range(n):
        projected=tuple((-3*aa+6*cc-2*ee)*v%n for aa,cc,ee in zip(A,C,E))
        assert projected==tuple(x*v%n for x in B)
        assert projected[0]==v
        checks+=1
print(f"two original unit sections of the same primitive target: {checks} exact residue controls")
