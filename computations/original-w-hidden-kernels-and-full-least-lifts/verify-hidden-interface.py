from fractions import Fraction as Q
from itertools import product

def trans(M): return tuple(zip(*M))
def mm(M,N):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*N)) for row in M)
def add(M,N):
    return tuple(tuple(x+y for x,y in zip(row,col)) for row,col in zip(M,N))
def mv(M,v):
    return tuple(sum(x*y for x,y in zip(row,v)) for row in M)
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
def inv2(M):
    (a,b),(c,d)=M
    g=a*d-b*c
    return ((Q(d,g),Q(-b,g)),(Q(-c,g),Q(a,g)))
def det3(M):
    a,b,c=M
    return sum(((-1)**i)*a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3]) * (1 if i%2==0 else -1) for i in range(3))

b1,b2,b3=(1,2,0),(1,1,1),(1,0,3)
e2=(0,1,0)
assert abs(det3(trans((b1,b2,b3))))==1
assert abs(det3(trans((b1,b2,e2))))==1
assert mv(trans((b2,b1,e2,b3)),(3,-2,1,-1))==(0,0,0)
assert mv(trans((b2,b1,e2)),(3,-2,1))==b3
assert tuple(v[1] for v in (b2,b1,e2,b3))==(1,2,1,0)
assert 3-2*2+1==0

# Exact inequalities in the true normalized score brackets.
assert Q(352,1000)/Q(229,100)<Q(1,6)
delta=Q(1,48000*100001)
s=delta/100
assert s/2+s/19<s<Q(4,3)*delta
Fmax=Q(20,19)*(Q(4,5)+Q(44+70+98,300))-Q(66,100)
assert Fmax<Q(93,100)
assert 2*Q(66,100)-Q(44,100)>0
assert 2*(Q(93,100)+Q(70,100))-Q(42,100)+5*s/4<Q(285,100)
assert Q(70,100)-2*Q(42,100)+5*s/4<0
assert Q(215,1000)<Q(25,100)

# Exact general least-gain control on abstract Euclidean source factors.
# The W existence and score proofs do not use these small matrices.
schur=0
for a,b,h1,h2 in product(range(-2,3),repeat=4):
    if (h1,h2)==(0,0): continue
    A=((1,0,a),(0,1,b))
    B=((h1,),(h2,))
    aa=mm(A,trans(A))
    qA=inv2(aa)
    qFull=inv2(add(aa,mm(B,trans(B))))
    u=(h1,h2)
    beta=1+dot(u,mv(qA,u)) # hidden norm of u is one.
    for y in ((1,0),(0,1),(1,-1),(-1,4)):
        cy=dot(u,mv(qA,y))
        zcoef=cy/beta
        rest=tuple(x-zcoef*t for x,t in zip(y,u))
        ideal=dot(rest,mv(qA,rest))+zcoef*zcoef
        assert ideal==dot(y,mv(qFull,y))
        assert dot(y,mv(qA,y))-ideal==cy*cy/beta
        schur+=1

# For an oblique omission, vanishing on its chosen complement does not
# imply vanishing on its physical normal: B P=0 but B D^*≠0.
adjoints=0
for c in range(-9,10):
    B=((1,0),)
    P=((0,0),(-c,1))
    D=((-c,1),)
    assert mm(B,P)==((0,0),)
    assert mm(B,trans(D))==((-c,),)
    assert mv(D,(1,0))==(-c,)
    assert (c==0)==(mm(B,trans(D))==((0,),))
    adjoints+=1

print("literal coefficient relation, both unimodular bases and genuine normalized margins exact")
print(f"two-factor Schur minima: {schur}; oblique omission-adjoint tests: {adjoints}")
print("no native W rank or inherited physical norm simulated")
