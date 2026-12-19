#!/usr/bin/env python3
"""Independent old-path, transported read, and orbit tests for one CP292 cell."""
from itertools import product
from math import gcd

def mm(A,B):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*B)) for row in A)
def transpose(A):
    return tuple(zip(*A))
C=((0,-1),(1,-1)); Ci=((-1,1),(-1,0)); I=((1,0),(0,1))
Cd,Cdi=transpose(Ci),transpose(C)
P0=((1,0),(0,0)); P1=((0,0),(0,1))
P0t,P1t=mm(mm(C,P0),Ci),mm(mm(C,P1),Ci)
assert mm(C,Ci)==mm(Cd,Cdi)==I
assert P0t==((0,0),(-1,1)) and P1t==((1,0),(1,0))
for p,pt in ((P0,P0t),(P1,P1t)):
    assert mm(pt,C)==mm(C,p)
    assert mm(transpose(pt),Cd)==mm(Cd,transpose(p))
Achange=tuple(tuple(C[i//2][j//2]*int(i%2==j%2) for j in range(4)) for i in range(4))
section=((1,0),(1,0),(0,1),(0,1))
read0=((1,0,0,0),(0,0,1,0)) # P0 along b1
read1=((0,1,0,0),(0,0,0,1))
for P in (read0,read1):
    assert mm(P,Achange)==mm(C,P)
assert mm(Achange,section)==mm(section,C)
assert mm(read0,section)==mm(read1,section)==I

def mon(a):
    s,r=divmod(a,7)
    return tuple(6**s*int(i==r) for i in range(7))
def add(x,y):
    return tuple(a+b for a,b in zip(x,y))
def scaled(s,x):
    return tuple(s*a for a in x)
def transform(A,x):
    out=[]
    for row in A:
        z=(0,)*7
        for a,b in zip(row,x):
            z=add(z,scaled(a,b))
        out.append(z)
    return tuple(out)
def support(w,a,N):
    req=[1]*7
    for i in range(7):
        s,r=divmod(a+i,7)
        req[r]=gcd(6**s,N)
    return all(v%d==0 for v,d in zip(w,req))
def dualscale(a,b,sgn):
    z=(0,)*7
    return ((mon(a),scaled(sgn,mon(a))),(mon(b),z),(z,mon(b)))
def axis(a,b):
    z=(0,)*7
    return ((mon(a),z),(z,mon(b)))
def diagmods(gens,N):
    return tuple(tuple(gcd(N,*(v[(j+7-k)%7]*6**int((j+7-k)%7+k>=7)
                                  for v in Ucols for k in range(7)))
                       for j in range(7))
                 for Ucols in zip(*gens))
def projimage(gens,ps):
    return tuple(transform(p,g) for p in ps for g in gens)
def ips(N,g,a,b):
    # Every generator supplied here is a monomial on each axis after projection.
    assert diagmods(g,N)==diagmods(axis(a,b),N)

W=mon(4); X=mon(5); Y=mon(7); z=(0,)*7
oldH=((z,W,scaled(-1,W),z),(z,z,Y,Y),(scaled(-1,X),z,z,X))
assert transform(read0,oldH[0])==(z,scaled(-1,W))
assert transform(read0,oldH[1])==(z,Y)
assert transform(read0,oldH[2])==(scaled(-1,X),z)
assert transform(read1,oldH[0])==(W,z)
assert transform(read1,oldH[1])==(z,Y)
assert transform(read1,oldH[2])==(z,X)
# Put alpha=-U chi to solve literal equalities x00=x01 and x10=x11.
assert (add(scaled(-1,X),z),scaled(-1,X),X,X)==transform(section,(scaled(-1,X),X))
J=dualscale(5,7,-1); LJ0=axis(5,4); DJ=dualscale(0,2,1); DLJ0=axis(0,1)
controls=0
for p,n in product((2,3,5,7),range(1,5)):
    N=p**n
    # In transported coordinates, both projected images are identical to the old ones.
    for source,change,back,oldps,newps,expected in (
        (J,C,Ci,(P0,P1),(P0t,P1t),(5,5)),
        (LJ0,C,Ci,(P0,P1),(P0t,P1t),(5,4)),
        (DJ,Cd,Cdi,(P0,P1),tuple(map(transpose,(P0t,P1t))),(0,0)),
        (DLJ0,Cd,Cdi,(P0,P1),tuple(map(transpose,(P0t,P1t))),(0,1))):
        moved=tuple(transform(change,g) for g in source)
        backimages=tuple(transform(back,g)for g in projimage(moved,newps))
        assert backimages==projimage(source,oldps)
        ips(N,backimages,*expected)
    # The *same* moved source measured in old, untransported axes changes the claims.
    ips(N,projimage(tuple(transform(C,g)for g in J),(P0,P1)),5,7 if p==2 else 5)
    ips(N,projimage(tuple(transform(C,g)for g in LJ0),(P0,P1)),4,4)
    ips(N,projimage(tuple(transform(Cd,g)for g in DJ),(P0,P1)),2 if p==2 else 0,0)
    ips(N,projimage(tuple(transform(Cd,g)for g in DLJ0),(P0,P1)),0,0)
    # Actual stated finite-depth P0 does not turn into P1 after moving A.
    out0=tuple(transform(C,transform(read0,g))for g in oldH)
    assert out0==tuple(transform(read0,transform(Achange,g))for g in oldH)
    if p in (2,3):
        for a,b in ((4,5),(5,4)):
            assert any(not (support(g[0],a,N) and support(g[1],b,N)) for g in out0)
    controls+=1
print(controls,'finite-depth controls of both polarities and named primal/projected maps')

# The normalized orbit over T/(U^a) is (F_p[U]/U^a)^2 at p|6.
# Its coefficient directions repeat independently over the old cyclotomic order.
def orbit_sets(A,v,p,a):
    R=tuple(product(range(p),repeat=a))
    seed=tuple(tuple(tuple(v[i]*x%p for x in x0) for i in (0,1)) for x0 in R)
    rows=[set(tuple(g) for g in seed)]
    for _ in range(2):
        rows.append({tuple(tuple((r[0]*x0+r[1]*x1)%p for x0,x1 in zip(*g)) for r in A) for g in rows[-1]})
    hull={tuple(tuple(sum(t)%p for t in zip(*x)) for x in zip(*vv)) for vv in product(*rows)}
    core=set.intersection(*rows)
    return hull,core
for p in (2,3):
    for A,v in ((C,(1,-1)),(Cd,(1,1))):
        h,c=orbit_sets(A,v,p,2)
        assert len(h)==(p**4 if p==2 else p**2)
        assert len(c)==(1 if p==2 else p**2)
    for A,v in ((C,(0,1)),(C,(1,0)),(Cd,(1,0)),(Cd,(0,1))):
        h,c=orbit_sets(A,v,p,1)
        assert len(h)==p**2 and len(c)==1
print('Orbit hull/core verified on true and projected normalized quotients, both polarities.')

# Direct generator evaluation, scaled by U^2 before any finite reduction.
def rmul(x,y):
    z=[0]*7
    for i,j in product(range(7),repeat=2):
        s,r=divmod(i+j,7)
        z[r]+=x[i]*y[j]*6**s
    return tuple(z)
def edot(x,y):
    return add(rmul(x[0],y[0]),rmul(x[1],y[1]))
def signature(vals,N):
    return diagmods(tuple((v,) for v in vals),N)[0]
primal=((mon(0),z),(z,mon(2)),(z,scaled(3,mon(0))))
dual=((mon(2),z),(scaled(3,mon(0)),z),(z,mon(0)))
truevalues=tuple(edot(x,y) for x,y in product(primal,dual))
margvalues=tuple(rmul(mon(1),edot(x,y))for x,y in product(axis(0,0),repeat=2))
assert {x for x in truevalues if x!=z}=={mon(2),scaled(3,mon(0))}
assert {x for x in margvalues if x!=z}=={mon(1)}
def mod_length(sig,p):
    total=0
    for x in sig:
        while x%p==0:
            x//=p;total+=1
    return total
for p,n in product((2,3,5,7),range(1,5)):
    N=p**n
    t,m,j,u2=(signature(vals,N) for vals in (truevalues,margvalues,truevalues+margvalues,(mon(2),)))
    assert t==signature((mon(2),scaled(3,mon(0))),N)
    assert m==signature((mon(1),),N)
    assert j==signature((mon(1),scaled(3,mon(0))),N)
    gains=tuple(mod_length(u2,p)-mod_length(x,p) for x in (t,m,j))
    assert gains=={2:(2,1,2),3:(0,1,1),5:(0,0,0),7:(0,0,0)}[p]
print('Exact least evaluation ideals and base-depth charges from normalized generator pairings.')

# Private arrow comparison with exact symbolic actions, independently from frozen checker.
from sympy import Matrix, diag, eye, symbols, cancel
w=symbols('w',nonzero=True)
mu=-w*w/(1+w*w)
E=diag(Matrix(((0,1),(1,0))),w*eye(2),eye(2))
private=diag(eye(2),Matrix(C),eye(2))
l=Matrix([[1,0,1,w,1,w]])
v=Matrix([0,1,1,w,mu,mu*w])
lr=l*private.inv(); vr=private*v
Er=private*E*private.inv()
assert Er==E
L=Matrix.vstack(l,l*E); V=Matrix.hstack(v,E.inv()*v)
Lt=Matrix.vstack(lr,lr*Er); Vt=Matrix.hstack(vr,Er.inv()*vr)
assert (Lt*private-L).applyfunc(cancel).is_zero_matrix
assert (private*V-Vt).applyfunc(cancel).is_zero_matrix
old=(0,1,2,4); new=(0,1,3,4)
proj=diag(1,1,1,0,1,0)
projt=private*proj*private.inv()
wrong=diag(1,1,0,1,1,0) # target line correct, old coordinate complement wrong
assert (L[:,list(old)]-Lt[:,list(new)]).applyfunc(cancel).is_zero_matrix
assert (private*proj*V-projt*Vt).applyfunc(cancel).is_zero_matrix
assert (V[list(old),:]-(projt*Vt)[list(new),:]).applyfunc(cancel).is_zero_matrix
assert lr[0,3]==1 and (projt*vr)[3,0]==1
assert l[0,3]==w and v[3,0]==w
assert cancel(vr[5,0]-v[5,0])==0
assert vr[2,0]==-w and vr[3,0]==1-w
assert ((wrong-projt)*Vt)[3,:].applyfunc(cancel)==Matrix([[-w,-1]])
a=symbols('a')
assert cancel((Matrix([[a,1]])*vr[2:4,0])[0]-1+w*(a+1))==0
print('Both receiver arrows and the unique transported complement verified; old A0 complement fails by units.')
