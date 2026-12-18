#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from itertools import combinations

def rank(vecs):
    a=[list(map(F,v)) for v in vecs]
    i=0
    for j in range(4):
        t=next((t for t in range(i,len(a)) if a[t][j]),None)
        if t is None:
            continue
        a[t],a[i]=a[i],a[t]
        for t in range(i+1,len(a)):
            u=a[t][j]/a[i][j]
            a[t]=[x-u*y for x,y in zip(a[t],a[i])]
        i+=1
    return i

def basis_flag(v,s):
    vals=sorted(set(s))
    return [(fb-fa,[u for u,w in zip(v,s) if w>=fb]) for fa,fb in zip(vals,vals[1:])]

def cov(v,s,z,t):
    return sum(a*b*(F(len(A)+len(B)-rank(A+B),4)-F(len(A)*len(B),16))
               for a,A in basis_flag(v,s) for b,B in basis_flag(z,t))

id=[[int(i==j) for i in range(4)] for j in range(4)]
top,P,Q,bot=id
G=[0,1,1,0]
B_x=[1,1,-1,-1]
B_y=[1,-1,1,-1]
J=[2,0,0,-2]
graph=[top,G,P,bot]
assert rank(graph)==4
for x,y in combinations((P[1:3],Q[1:3],G[1:3]),2):
    assert abs(x[0]*y[1]-x[1]*y[0])==1

counts=0
for T,g,c in product((F(1,4),F(1),F(3,2),F(9,4)),(F(1,8),F(5,8)),(F(-3,2),F(-1,4),F(0),F(1,4),F(1,2),F(1),F(3,2))):
    m=(T-g)/2
    s=[T,g,-g,-T]
    r=c*T/2-abs(c)*g/2
    tau=min(1,max(0,c))
    assert cov(graph,s,id,B_x)==cov(graph,s,id,B_y)==m
    assert cov(graph,s,id,J)==T
    assert cov(graph,s,id,[c*x for x in B_x])==r
    assert cov(graph,s,id,[c*x+y for x,y in zip(B_x,B_y)])==r+m+g*tau
    counts+=1

C=[F(3,2),F(5,8),F(-5,8),F(-3,2)]
Umid=[F(1,4),F(1,4),F(-1,4),F(-1,4)]
Uline=[0,F(1,4),F(-1,4),0]
def mix_cov(Sv,S,Tv,T):
    return F(9,10)*cov(id,S,Tv,T)+F(1,10)*cov(Sv,S,Tv,T)
assert mix_cov(graph,C,id,B_x)==1
assert mix_cov(graph,C,id,B_y)==F(7,16)
assert mix_cov(graph,C,id,J)==F(3,2)
assert F(3,2)-cov(id,C,id,C)==F(23,128)
assert mix_cov(graph,C,graph,Uline)==F(-1,16)
assert cov(graph,Uline,id,B_x)==cov(graph,Uline,id,B_y)==F(-1,8)
assert cov(graph,Uline,graph,Uline)==F(1,32)
assert F(23,128)*(F(12,25)-F(1,32))>F(17,64)**2
a=F(101,200)
C=[F(3,2),a,-a,F(-3,2)]
for bit,value in ((B_x,F(1)),(B_y,F(199,400)),(J,F(3,2))):
    assert F(201,202)*cov(id,C,id,bit)+F(1,202)*cov(graph,C,id,bit)==value
s=F(3,2)-cov(id,C,id,C)
assert s==F(19799,80000)
assert F(6782,1000)**2<46 and F(1414,1000)**2<2<F(1415,1000)**2
assert F(13,38)/(4*s)<((2*F(6782,1000)+F(1414,1000))/(24+F(1415,1000)))**2
print(f"{counts} exact rank-covariance/carry cases; unit middle pivots; single and quartet fill bounds")
