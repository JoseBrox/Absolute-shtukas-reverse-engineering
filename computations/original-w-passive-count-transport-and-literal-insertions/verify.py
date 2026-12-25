from fractions import Fraction as Q
from itertools import product

A,B,C=(1,1,1),(1,2,0),(1,0,3)
e1,e3=(1,0,0),(0,0,1)
def dual(x): # unimodular coefficients in (b2,b1,b3)
    r,s,t=x
    # Invert [[1,1,1],[1,2,0],[1,0,3]] (det 1).
    return (6*r-3*s-2*t,2*s-3*r+t,s-2*r+t)
assert tuple(dual(x) for x in (A,B,C))==((1,0,0),(0,1,0),(0,0,1))
def tensor(x,y):return tuple(a*b for a in x for b in y)
u=tensor(C,A);v=tensor(A,C)
delta=tuple(a-b for a,b in zip(u,v))
assert sum(dual(C)[2]*dual(A)[0] if j==0 else -dual(A)[2]*dual(C)[0] for j in (0,1))==1
assert delta!=0 and e1[2]==0 and e3[2]==1
assert tensor(e1,e3)[2]==1

def trans(m):return tuple(zip(*m))
def mul(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(ar,bc)) for bc in zip(*b)) for ar in a)
def sub(a,b):return tuple(tuple(x-y for x,y in zip(row,rb)) for row,rb in zip(a,b))
def vmul(a,x):return tuple(sum(s*t for s,t in zip(row,x)) for row in a)
def sc(c,a):return tuple(tuple(c*x for x in row) for row in a)
def det(a):return a[0][0]*a[1][1]-a[0][1]*a[1][0]

P=((1,1,0),(0,0,0),(0,0,1))
R=((1,0,0),(0,0,0),(0,0,1))
J=((0,0,0),(0,1,0),(0,0,0))
for M in (P,R,J):assert mul(M,M)==M
assert mul(P,R)==R and mul(R,P)==P
assert mul(J,P)==((0,0,0),(0,0,0),(0,0,0))
assert vmul(P,(0,1,0))==(1,0,0)
assert vmul(R,(0,1,0))==(0,0,0)
for M in (P,R):assert vmul(M,(0,0,1))==(0,0,1)
P2=((1,1),(0,0));R2=((1,0),(0,0));J2=((0,0),(0,1))
checked=0
for u,v in product(map(Q,("1/19","2/3","1","3/2","53")),map(Q,("1/11","4/5","2","7","74"))):
    if v<=u: continue
    G=((u,u),(u,v))
    assert det(G)==u*(v-u)>0
    assert mul(G,P2)==mul(trans(P2),G)
    cost=v/(v-u)
    for M in (R2,J2):
        test=sub(sc(cost,G),mul(mul(trans(M),G),M))
        assert test[0][0]>=0 and test[1][1]>=0 and det(test)==0
    r=v/u
    assert (r+1)**2-8*(r-1)==(r-3)**2>=0
    checked+=1
n=0
for entries in product(range(-2,3),repeat=4):
    if all(x%3==0 for x in entries):continue
    M=(entries[:2],entries[2:])
    gram=sub(((1,0),(0,1)),mul(trans(M),M))
    assert min(gram[0][0],gram[1][1])<=0
    n+=1
print("Literal contrast coefficient probe and all three original marked projection identities: exact.")
print(f"{checked} conditional 2D Gram/norm checks; {n} integral unit-count obstructions.")
print("No original counting form, leakage rank, or whole-word realization simulated.")
