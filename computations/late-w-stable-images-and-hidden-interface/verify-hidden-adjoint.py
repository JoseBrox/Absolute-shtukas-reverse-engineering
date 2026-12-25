from fractions import Fraction as Q
from itertools import product

def transpose(M): return tuple(zip(*M))
def mm(M,N):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*N)) for row in M)
def mv(M,v):
    return tuple(sum(x*y for x,y in zip(row,v)) for row in M)
def add(M,N):
    return tuple(tuple(x+y for x,y in zip(a,b)) for a,b in zip(M,N))
def dot(v,w):
    return sum(x*y for x,y in zip(v,w))
def invert(M):
    n=len(M)
    m=[[Q(a) for a in row]+[Q(j==i) for j in range(n)] for i,row in enumerate(M)]
    for j in range(n):
        k=next(k for k in range(j,n) if m[k][j])
        m[j],m[k]=m[k],m[j]
        b=m[j][j]
        m[j]=[a/b for a in m[j]]
        for k in range(n):
            if k!=j:
                b=m[k][j]
                m[k]=[a-b*v for a,v in zip(m[k],m[j])]
    return tuple(tuple(row[n:]) for row in m)

Delta=Q(1,48000)
d0=Delta/100001
s=d0/100
cap=Q(1,5)
assert 5*s/4+d0/2 < d0
assert 5*s/4+d0/2 < 11*Delta/20-d0
assert 23*Delta/40+d0 < cap < Q(22,100)
assert Q(215,1000)<Q(25,100)
assert 2*Q(66,100)>Q(22,100)

# Exact literal six-row coefficient identity, before reduction.
rows=((1,1,1,0,1,0),(2,0,1,1,0,0),(0,0,1,0,3,1))
literal=0
for v in product(range(-4,5),repeat=3):
    y1,y2,y3=(3*x for x in v)
    for a,u in ((0,0),(0,1),(1,1)):
        A=a*(-3*y1+2*y2)
        C=u*y2-2*A
        D=y2-u*y2
        assert C%3==0
        E=-C//3
        B=y1-A-C-E
        assert a*B==0 and mv(rows,(A,B,C,D,E,y3))==(y1,y2,y3)
        assert mv(rows,(0,0,0,0,0,y3))==(0,0,y3)
        literal+=1

# Purely finite algebra controls: the two omitted hidden normals have
# equal nonzero quotient component, so only their difference shares
# the whole tightened image. Compare the gain to independent full inversion.
adjs=0
for a,b,c,d,e,f in product(range(-1,2),repeat=6):
    A=((1,0,a),(0,1,b),(0,0,0))
    B=((c,e),(d,f),(1,1))
    G=mm(A,transpose(A))
    qA=invert(tuple(row[:2] for row in G[:2]))
    qFull=invert(add(G,mm(B,transpose(B))))
    z=(c-e,d-f)
    denom=2+dot(z,mv(qA,z))
    for y in ((1,0),(0,1),(1,-1)):
        yy=y+(0,)
        gain=dot(y,mv(qA,y))-dot(yy,mv(qFull,yy))
        pairing=dot(z,mv(qA,y))
        assert gain==pairing*pairing/denom>=0
        assert (gain==0)==(pairing==0)
        t=pairing/denom
        rem=tuple(x-t*v for x,v in zip(y,z))
        assert 2*t*t+dot(rem,mv(qA,rem))==dot(yy,mv(qFull,yy))
        if z==(0,0): assert gain==0
        adjs+=1

print(f"actual guarded inequalities and literal three-row synthesis: {literal} controls")
print(f"true-image-conditioned omitted-normal adjoint identity: {adjs} exact controls")
print("native W ranks and the supplied physical norm are not simulated")
