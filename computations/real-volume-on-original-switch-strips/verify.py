#!/usr/bin/env python3
"""Exact controls for AP27BU. The rational cells are not a Gaussian realization."""
from fractions import Fraction as Q
from itertools import product

# Exact genuine cutoff margins, expressed in units of d.
eps = Q(1,64)+Q(1,32)
assert 10+Q(1,4)+eps < 10+Q(1,2)
assert 10+Q(7,4)-eps > 10+Q(5,8)
slo=Q(2,3)*(Q(1,2)-Q(1,32)-Q(17,64))
shi=Q(2,3)*(Q(5,8)+Q(1,32)-Q(15,64))
assert Q(1,8)<slo==Q(13,96)<shi==Q(9,32)<Q(1,3)
for x in (Q(3,16),Q(7,32)):
    assert Q(1,2)<Q(1,4)+Q(3,2)*x<Q(5,8)
assert Q(15,64)-Q(1,128)>-Q(1,2)
assert -Q(17,64)-Q(1,128)>-Q(1,2)
print("exact original overlap, two endpoint scores and true switch-level margins passed")

# Every tuple below is a rational score-control point interior or on a stated
# band boundary. The original implicit AP27W solution is verified analytically.
mesh=(-Q(1),Q(1,8),Q(3,16),Q(7,32),Q(1,4),Q(1,3),Q(1))
cells=0
for k in range(1<<(len(mesh)-2)):
    levels = (mesh[0],)+tuple(x for j,x in enumerate(mesh[1:-1]) if k>>j&1)+(mesh[-1],)
    for xi,omega,beta in product((Q(15,64),Q(1,4),Q(17,64)),
                                 (-Q(1,32),Q(0),Q(1,32)),
                                 (10+Q(1,2),10+Q(9,16),10+Q(5,8))):
        pref=[]
        for i in range(len(levels)):
            h=levels[:i+1]
            plus=all(beta>=10-omega-xi-x/2 for x in h)
            minus=all(beta>=10-omega+xi+3*x/2 for x in h)
            assert plus
            pref.append(minus)
        assert pref[0] and not pref[-1]
        assert sum(a and not b for a,b in zip(pref,pref[1:]))==1
        assert not any(not a and b for a,b in zip(pref,pref[1:]))
        cells+=1
print(cells, "exact monotone native switch/unchanged-target controls passed")

def add(*x):return tuple(map(sum,zip(*x)))
def mul(c,x):return tuple(c*a for a in x)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def matmul(a,b):
    return tuple(tuple(dot(row,col) for col in zip(*b)) for row in a)
def transpose(a):return tuple(zip(*a))
def determinant(a):
    a=[list(map(Q,row)) for row in a]
    prod=Q(1)
    for i in range(len(a)):
        z=next((z for z in range(i,len(a)) if a[z][i]),None)
        if z is None:return Q(0)
        if z!=i:
            a[z],a[i]=a[i],a[z]
            prod=-prod
        v=a[i][i];prod*=v
        for z in range(i+1,len(a)):
            w=a[z][i]/v
            for j in range(i,len(a)):
                a[z][j]-=w*a[i][j]
    return prod
def gram(columns,H):
    a=transpose(columns)
    return matmul(transpose(a),matmul(H,a))
def sd(v,p):return tuple(a%p for a in v)
def swap(v,d):
    a,b=v[:2],v[2:]
    return tuple((b if d[i] else a)[i] for i in range(2))+tuple((a if d[i] else b)[i] for i in range(2))
def projection(v):return (v[0]+v[2],v[1]+v[3])

raw=0
b2=(1,1,1);e2=(0,1,0);b1=(1,2,0)
for p,h in ((2,1),(2,3),(3,1),(3,2),(7,1),(7,3)):
    n=p**h
    for d in product((0,1),repeat=2):
        for v in product((-n+1,-1,0,1,n-1),repeat=4):
            w=swap(v,d)
            assert swap(w,d)==v and projection(w)==projection(v)
            e=tuple(d[i]*(v[i+2]-v[i]) for i in range(2))
            assert sd(add(w,mul(-1,v)),n)==sd(e+mul(-1,e),n)
            for i,z in enumerate(projection(w)):
                assert sd(add(mul(v[i],b2),mul(v[i+2],e2)),n)[1]==z%n
                assert (-3*z+2*2*z)%n==z%n
            raw+=1
    assert sd(add(b2,mul(-1,e2)),n)!=(0,0,0)
print(raw, "exact integral swap, primitive graph and raw-depth controls passed")

# Full original coefficient Gram and fixed, nonorthogonal physical control.
G=tuple(tuple(dot(a,b) for b in (b2,e2)) for a in (b2,e2))
assert G==((3,1),(1,1)) and determinant(G)==2
R=((0,-1),(1,4))
assert sum(R[i][i] for i in range(2))==4 and determinant(R)==1
p=(1,1);m=(1,-1)
assert Q(gram((p,m),G)[0][1]**2,gram((p,m),G)[0][0]*gram((p,m),G)[1][1])==Q(1,3)
q=((2,1),(1,3))
H=tuple(tuple(G[i//2][j//2]*q[i%2][j%2] for j in range(4)) for i in range(4))
for a,b in ((1,-Q(1,2)),(-1,Q(13))):
    K=tuple(tuple(a*H[i][j]+(b if i==j else 0) for j in range(4)) for i in range(4))
    assert all(determinant(tuple(row[:k] for row in K[:k]))>0 for k in range(1,5))
def Fminus(t):return (0,0)+t
def Fplus(t):return t+(0,0)
base=((1,0),(0,1))
assert determinant(gram(tuple(map(Fplus,base)),H))==9*determinant(gram(tuple(map(Fminus,base)),H))
tests=0
axes=tuple(v for v in product(range(-1,2),repeat=2) if v!=(0,0))
for d in product((0,1),repeat=2):
    for w in tuple((v,) for v in axes)+tuple((v,u) for v,u in product(axes,repeat=2) if determinant((v,u))):
        old=tuple(map(Fminus,w));new=tuple(swap(v,d) for v in old)
        x=determinant(gram(old,H));y=determinant(gram(new,H))
        assert x>0 and y>0
        k=sum(d)
        if not any(add(v,mul(-1,u))!=(0,0,0,0) for u,v in zip(old,new)):k=0
        assert Q(1,26**k)<=y/x<=26**k
        tests+=1
for B in product(range(-2,3),repeat=4):
    A=(B[:2],B[2:])
    columns=tuple(tuple(A[i][j] for i in range(2))+tuple((i==j)-A[i][j] for i in range(2)) for j in range(2))
    inc=matmul(transpose(A),matmul(q,A))
    claimed=tuple(tuple(q[i][j]+2*inc[i][j] for j in range(2)) for i in range(2))
    assert gram(columns,H)==claimed
    assert determinant(claimed)>=determinant(q)
    tests+=1
print(tests, "exact nonorthogonal native Gram, rank-volume and restricted least controls passed")
