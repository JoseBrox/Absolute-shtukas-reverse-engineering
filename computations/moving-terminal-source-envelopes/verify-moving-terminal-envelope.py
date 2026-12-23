#!/usr/bin/env python3
"""Exact original right-graph stress and ordinary representative envelope."""
from itertools import product
from sympy import Matrix, eye, zeros
from sympy.matrices.normalforms import hermite_normal_form as hnf

n=18
I=eye(n)
e=[I[:,j] for j in range(n)]
r={j:e[j]+e[n-1-j] for j in range(10,n)}
r[15]+=e[12]
r[16]+=e[10]
R={'1+':(1,2,0),'1-':(1,0,0),'2+':(1,1,1),'2-':(0,1,0),'3+':(1,0,3),'3-':(0,0,1)}
Q={'1+':2,'1-':7,'2+':7,'2-':2,'3+':2,'3-':7}
readings=((11,13,16),(10,14,15))
P=lambda j: [('e',k) for k in range(j)]
RR=lambda j: [('r',k) for k in range(j,n)]
QQ=lambda j: [('e',k) for k in range(j,n)]
def source(a):
    t1,t2,t3=a
    return {'1+':P(t1),'1-':RR(t1),'2+':P(t2),'2-':RR(t2),'3+':P(t3),'3-':QQ(t3)}
def vector(rname,kind_index,Paid):
    m,j=kind_index
    v=e[j] if m=='e' else r[j]
    q=Q[rname] if rname[0] in Paid else 1
    return Matrix.vstack(*(q*x*v for x in R[rname]))
def integer(A):return all(x.q==1 for x in A)
def span(columns):return Matrix.hstack(*columns)
def ordinary_local(A,p):return hnf(Matrix.hstack(A,p*eye(3*n)))
def vp(x,p):
    x=abs(int(x)); k=0
    while x%p==0:
        k+=1; x//=p
    return k

for Paid in (set(),{'1'},{'2','3'},{'1','2','3'}):
    lists=[source(a) for a in readings]
    good={name:set(lists[0][name])&set(lists[1][name]) for name in R}
    for p,s in product((2,3,7),range(2)):
        A=span([vector(name,z,Paid) for name in R for z in lists[s][name]])
        B=span([vector(name,z,Paid) for name in R for z in lists[1-s][name]])
        assert all(x.q%p for x in p*A.inv()) and all(x.q%p for x in p*B.inv())
        bad=sum(z not in good[name] for name in R for z in lists[s][name])
        E=span([vector(name,z,Paid)*(1 if z in good[name] else p)
                for name in R for z in lists[s][name]])
        assert integer(ordinary_local(A,p).inv()*E)
        assert integer(ordinary_local(B,p).inv()*E)
        assert vp(E.det(),p)-vp(A.det(),p)==bad
        for t,k in product((0,1,2),(0,1,2)):
            L=vp(hnf(Matrix.hstack(E,p**(t+k)*eye(3*n))).det(),p)
            first=vp(hnf(Matrix.hstack(A,p**t*eye(3*n))).det(),p)
            second=vp(hnf(Matrix.hstack(E,p**k*A)).det(),p)
            lhs=vp(E.det(),p)-L
            rhs=vp(A.det(),p)-first+vp(E.det(),p)-second
            assert lhs<=rhs

# A literal moved minus-3 Q source is present; its replacement by a pure R-frame
# band vector is NOT in the same mod-7 raw reading after ultimate terminal shear.
L=source(readings[1]); Paid={'1'}
new=ordinary_local(span([vector(name,z,Paid) for name in R for z in L[name]]),7)
zE=Matrix.vstack(zeros(n,1),zeros(n,1),e[15])
zD=Matrix.vstack(zeros(n,1),zeros(n,1),r[15])
assert integer(new.inv()*zE)
assert not integer(new.inv()*zD)
# In the fixed P_{t3,max} frame its e3 spill into r_12 has coefficient -1.
base=I.copy()
for j in range(10,16):base[:,j]=r[j]
assert (base.inv()*e[15])[12]==-1
assert (base.inv()*e[15])[15]==1
print("24 actual 54-row original source cases, conductor and common envelope inclusions")
print("216 exact two-step ordinary quotient bounds")
print("moved minus3 e15 admitted at 7; replacing it by r15 fails, with genuine e3 spill into r12")
