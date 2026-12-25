#!/usr/bin/env python3
"""AP28O corridor-repair exact algebra. Requires SymPy."""
import hashlib,itertools,json,random,sys
from fractions import Fraction as Q
from sympy import Matrix, Rational as R, eye, zeros
src=json.load(sys.stdin)
assert set(src)==set('wxjbhe')
for k,h in [('b','616802c68ad15c2f4091ea829930055231bd1447c78c94a2ee015f3c8e4bbd49'),('h','2e842d2565c04fe78bbd36e1189faf8e63e26b27bdc569e61d62fa02dd1a5d92'),('e','e3ad3278e6dfb9a78d746ab3e24b53144e1d761e61faafb040c2dce1e4c0c4b2')]:
    assert hashlib.sha256(src[k].encode()).hexdigest()==h
for k,h in [('w','4ec4ba21b29038f0eb9bf2f54962922378587d44'),('x','4f78b9b697587add1dd64d147ed4f3983f0226dd'),('j','8ee8b9a9f9e1b485e562ffd6a07a751a23c5f32e')]:
    a=src[k].encode(); assert hashlib.sha1(f'blob {len(a)}'.encode()+b'\0'+a).hexdigest()==h
assert 'C+3E+F' in src['j'] and 't_i=t_0+\\kappa s_i' in src['x']
margins=0
for h,e,theta_sign,k in itertools.product((Q(1,128),Q(1,64),Q(1,32)),(Q(0),Q(1,20000),Q(1,16384)),(-1,0,1),(3,6,9)):
    theta=theta_sign*e
    s=[i*h/k for i in range(k+1)]
    # Units of true scale r; independently center a0 and t0 at zero.
    aL=[-Q(5,2)+z for z in s]; aR=[Q(5,2)+z for z in s]
    tL=[z/16 for z in s]; tR=[-z/16 for z in s]
    tau=-1+theta
    Aall=min(aL+aR)-tau; Apair=min(aL[-1],aR[-1])-tau
    Ball=max(aL+aR)+tau; Bpair=max(aL[-1],aR[-1])+tau
    eall=min(tL+tR)-tau; fall=max(tL+tR)+tau
    assert Ball==Bpair and Apair-Aall==h
    assert eall==tR[-1]-tau and fall==tL[-1]+tau
    assert fall < -Q(13,16) < -Q(11,16) < eall
    assert -Q(3,2)-e <= Aall < Apair <= -Q(3,2)+h+e
    assert Q(3,2)-e <= Ball <= Q(3,2)+h+e
    assert Apair < Q(3,2)-e and Q(3,2)-e < Ball
    margins+=1
# Exact scalar rows and stronger constant C0.
G=Matrix([[60,R(6)**R(1,2)],[R(6)**R(1,2),6]])
assert G.trace()==66 and G.det()==354
assert (66**2-4*354)==4*735
# C0=33+sqrt(735) exactly; rational test above and below it.
assert (R(601,10)-33)**2<735<(R(1503,25)-33)**2
R6=Matrix([[1,1,1,0,1,0],[2,0,1,1,0,0],[0,0,1,0,3,1]])
rows=0
for u,x,v,p,zlate in itertools.product((-2,0,3),repeat=5):
    u0=Matrix([[u,0,0]]); x0=Matrix([[0,x,0]]); v0=Matrix([[0,0,v]])
    p0=Matrix([[0,0,p]]); w0=Matrix([[zlate,zlate,0]])
    zz=u0+x0+v0; h3=zz+w0; F=h3+3*zz
    S=Matrix.vstack(-3*u0,v0,6*u0,p0,-zz-2*u0,F)
    assert R6*S==Matrix.vstack(-x0,p0,h3)
    assert (S.T*S).trace()==54*u*u+x*x+2*v*v+p*p+F.dot(F)
    assert (-S[2,:]-3*S[4,:])/3==(F-h3)/3==zz
    rows+=1
rng=random.Random(280)
for it in range(32):
    m=7;k=1+it%3
    K=Matrix(k,m,lambda i,j:rng.randrange(-4,5))
    for i in range(k):
        for j in range(k):
            if i>=j:K[i,j]=1+i if i==j else 0
    x=Matrix(m,1,lambda i,j:rng.randrange(-4,5))
    theta=K*x
    dy=K.T*(K*K.T).inv()*theta
    assert K*dy==theta and K*(x-dy)==zeros(k,1)
    assert dy.dot(x-dy)==0
    assert dy.dot(dy)<=x.dot(x)
    for n in K.nullspace():assert dy.dot(n)==0
    v=Matrix(m,m,lambda i,j:rng.randrange(-4,5))
    assert (K.T*(K*K.T).inv()*K*v).rank()<=k

print('Exact original W, EX, DJ and AP28B/E/H pins')
print(f'{margins} literal end-carrier, common terminal and earlier-strip controls')
print(f'{rows} unchanged signed row and retained last-minus controls')
print('Exact reduced scalar-row eigenvalue certificate')
print('32 rational least neutral preimage and correction rank controls')
