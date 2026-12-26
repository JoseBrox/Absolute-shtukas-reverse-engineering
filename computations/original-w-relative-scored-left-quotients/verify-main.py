from fractions import Fraction as F
from itertools import product

qs=(2,3,7,2,3,7)  # original interleaved W right tag charges
j=(1,1,2,2,3,3)
assert dict(zip(("A","B","C","D","E","F"),zip(qs,j)))=={
    "A":(2,1),"B":(3,1),"C":(7,2),"D":(2,2),"E":(3,3),"F":(7,3)
}
def columns(q):
    return ((1,0),(0,1),(1,1),(1,q))
def scalar(q,qprime):
    m=F(q,qprime)
    return 2*(1-m+m*m) if q!=qprime else F(1)
for q,qp in product((2,3,7),repeat=2):
    new=columns(qp)
    coeff=F(q,qp)
    assert tuple((1-coeff)*a+coeff*b for a,b in zip(new[0],new[3]))==columns(q)[3]
    assert new[:3]==columns(q)[:3]
assert (scalar(7,2),scalar(7,3),scalar(7,7),scalar(3,7))==(F(39,2),F(74,9),1,F(74,49))
assert F(8,7)*256/48000 < F(1,120)
k=9*scalar(7,2)+36+9*scalar(7,3)+16
c=F(17,16)*(1+9*scalar(3,7))
assert (k,c)==(F(603,2),F(12155,784))
assert k>=16+2*scalar(7,3) and c>=F(17,16)

def add(A,B):return [[a+b for a,b in zip(r,s)] for r,s in zip(A,B)]
def inv(A):
    a,b=A[0];c,d=A[1]
    D=a*d-b*c
    return [[d/D,-b/D],[-c/D,a/D]]
def sq(y,A):
    return sum(a*A[i][k]*b for i,a in enumerate(y) for k,b in enumerate(y))
I=[[F(1),F(0)],[F(0),F(1)]]
# Full image first 2 coordinates. Pair adds (1,0,1),(0,1,1)
# in orthogonal original source axes; confining output kills their sum.
C0=[[F(1,2),-F(1,2)],[-F(1,2),F(1,2)]]
P=inv(add(I,C0))
for u,v in product(range(-14,15),repeat=2):
    assert sq((u,v),I)-sq((u,v),P)==F((u-v)**2,4)
# Keep only the first extra column. Then the confinement sets it to zero;
# projecting that column to the full image would give a false strict gap.
assert sq((1,0),I)==1
assert sq((1,0),inv([[F(2),F(0)],[F(0),F(1)]]))==F(1,2)
print("9 linked substitutions preserve every coefficient row; W monotonicity bound exact")
print("exact two-sided right 12155/784 and 603/2; no word-length factor")
print("841 confined covariance controls; source-loss-only false strict case rejected")
