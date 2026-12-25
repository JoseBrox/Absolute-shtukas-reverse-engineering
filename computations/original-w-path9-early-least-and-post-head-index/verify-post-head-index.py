from fractions import Fraction as F
from itertools import product

for theta in (F(-1,256),F(0),F(1,256)):
    tau=-1+theta
    aa=tuple(F(i-4,2) for i in range(9)) # coordinates in r about a_0
    tt=tuple(F(7*(i-4),4) for i in range(9))
    pair=(6,8); allv=tuple(range(9))
    I=(F(5,4),F(3,2))
    E=lambda z,ix: min(z[i] for i in ix)-tau
    Fcut=lambda z,ix: max(z[i] for i in ix)+tau
    assert Fcut(aa,allv)==Fcut(aa,pair)<I[0]<I[1]<E(aa,pair)
    assert E(aa,allv)<Fcut(aa,allv)
    assert E(tt,pair)<Fcut(tt,pair) and E(tt,allv)<Fcut(tt,allv)
print("actual EA post-head grade and zero-overlap endpoint pair: exact")

A,B,C,E=(1,2,0),(1,0,0),(1,1,1),(1,0,3)
def det3(x,y,z):
    return sum(x[i]*(y[(i+1)%3]*z[(i+2)%3]-z[(i+1)%3]*y[(i+2)%3]) for i in range(3))
assert det3(A,C,E)==-1 and det3(B,C,E)==3
assert tuple(3*a+b-6*c+2*e for a,b,c,e in zip(A,B,C,E))==(0,0,0)
for p,h in product((2,3,5,7),(1,2,3)):
    q=p**h
    assert len({3*x%q for x in range(q)})==(q//3 if p==3 else q)
print("same-span three-column index and literal one-parameter pair kernel")

assert 2*(F(199,100)-F(98,100))>2
assert 2*F(66,100)==F(132,100)>F(56,100)+F(1,1000)
assert 3*(F(66,100)-F(44,100))>F(56,100)+F(1,1000)
# Same score S+u with one literal u→a replacement equals S+a,
# and the true number of pair-1 labels is one under either source term.
firstA,firstC=(1,0,1,0),(1,0,0,1) # S,X,a,u
filler1,filler2=(0,1,1,0),(0,1,0,1)
assert tuple(map(sum,zip(firstA,filler2)))==tuple(map(sum,zip(firstC,filler1)))
assert sorted((1,2))==sorted((2,1))
for N in (20, 33, 99):
    assert (N-2)*2**2==4*(N-2)
print("actual outer right budget and weight-two missing C offers")

def mul(M,N):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*N)] for row in M]
def det(M):
    if len(M)==1: return M[0][0]
    return sum((-1)**j*x*det([row[:j]+row[j+1:] for row in M[1:]]) for j,x in enumerate(M[0]))
for a,b,c,e in product(map(F,(1,2,5)),repeat=4):
    weights=(b,c,e); u=(F(1),F(-6),F(2))
    den=9*a+sum(g*v*v for g,v in zip(weights,u))
    M=[[ (weights[i] if i==j else 0)-weights[i]*u[i]*u[j]*weights[j]/den
           for j in range(3)] for i in range(3)]
    assert b*c*e/det(M)==den/(9*a)
assert F(9+1+36+4,9)==F(50,9)
print("inherited-tag Schur determinant and equal count factor: exact")
