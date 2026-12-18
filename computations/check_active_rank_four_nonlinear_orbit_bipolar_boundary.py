#!/usr/bin/env python3
"""Exact selected X/Y cut, rank-four bipolar transfers and paired old source."""
from fractions import Fraction as Q
from itertools import product, permutations

from sympy import Matrix, ZZ, diag, eye, kronecker_product as kp, symbols, zeros
from sympy.matrices.normalforms import hermite_normal_form as hnf, smith_normal_form

# Exact CP330 grade inequalities.
assert 2**79<3**50<2**80 and 2**232<5**100<2**233
Hl=Q(7,2)-Q(3,8)*Q(80,50)-Q(5,16)*Q(233,100)
Hu=Q(7,2)-Q(3,8)*Q(79,50)-Q(5,16)*Q(232,100)
assert 2<Hl<Hu<3                       # |old X Walsh shift|<1 throughout
assert 2**2807<7**1000<2**2808
a=Q(7,2)-Q(3,16)*Q(80,50)-Q(7,16)*Q(2808,1000)
b=Q(7,2)-Q(3,16)*Q(79,50)-Q(7,16)*Q(2807,1000)
assert 0<a<b<2                         # all three Y grade layers are distinct

# Literal O=Z[zeta15] (same ring as Z[zeta30]), exact multiplication.
m=8;I=eye(m);O=zeros(m)
f=(1,-1,0,1,-1,1,0,-1)
Z=zeros(m)
for i in range(m-1): Z[i+1,i]=1
for i,c in enumerate(f): Z[i,-1]=-c
Zi=Z.inv()
assert all(x.q==1 for x in Zi)
assert all(abs(A.det())==1 for A in (Z,I-Z,I+Z,I+Z**2,Z-Zi))
mu=-Z**2*(I+Z**2).inv()
assert all(t.q==1 for t in mu)
assert abs(mu.det())==1
Lam=Matrix.hstack(I,Z,I,Z)
v=Matrix.vstack(I,Z,mu,mu*Z)
B=diag(Z,Z,I,I)
L=Matrix.vstack(Lam,Lam*B)
V=Matrix.hstack(v,B.inv()*v)
assert Lam*v==I
assert L*V==Matrix.vstack(Matrix.hstack(I,Zi*(I+Z**2)-Z**2),
                         Matrix.hstack(Z*(I+Z**2)-Z**2,I))
# Old paired embedding in the full private rank four.
N=Matrix.vstack(Matrix.hstack(-Z,O),Matrix.hstack(I,O),
                Matrix.hstack(O,-Z),Matrix.hstack(O,I))
assert L*N==zeros(2*m,2*m)
a=I+Z**2;b=-Z**2
d=a*b*(I-Z)*(I-Zi)
assert abs(d.det())==1
d0=(L*V)[:m,m:];d1=(L*V)[m:,:m]
Qi=diag(d.inv(),d.inv())*Matrix.vstack(Matrix.hstack(I,-d0),Matrix.hstack(-d1,I))
assert Qi*L*V==eye(2*m)
E_N=Matrix.vstack(Matrix.hstack(O,I,O,O),Matrix.hstack(O,O,O,I))
B_inv=Matrix.vstack(Qi*L,E_N*(eye(4*m)-V*Qi*L))
assert B_inv*Matrix.hstack(V,N)==eye(4*m)
C=V*Qi+N
D=Matrix.hstack(eye(2*m),eye(2*m)-Qi)*B_inv
assert L*C==D*V==D*C==eye(2*m)
assert all(t.q==1 for t in D)

# Tuned rank-three existing Y nonnegative cut: one A ray and full B plane.
a=(I-Z).inv()
b=-Z*a
lam3=Matrix.hstack(I,I,O)
B3=diag(Z,I,I)
L3=Matrix.vstack(lam3,lam3*B3)
v3=Matrix.vstack(a,b,O)
V3=Matrix.hstack(v3,B3.inv()*v3)
c=a*(Zi-Z)
Q3=Matrix.vstack(Matrix.hstack(I,c),Matrix.hstack(O,I))
assert L3*V3==Q3
n3=Matrix.vstack(O,O,I)
U3=Matrix.hstack(V3,n3)
assert abs(U3.det())==1
in3=V3*Q3.inv()+Matrix.hstack(zeros(3*m,m),n3)
out3=Matrix.hstack(eye(2*m),Matrix.vstack(c,O))*U3.inv()
assert L3*in3==out3*V3==out3*in3==eye(2*m)

# Every actual supported positive ray pair in the private fibre has unit marginals.
rays=(Matrix([1,0]),Matrix([0,1]),Matrix([-1,-1]))
duals=(Matrix([[1,0]]),Matrix([[0,1]]),Matrix([[1,-1]]))
unit_checks=0
for r,s in product(rays,repeat=2):
    ia=kp(r,I); ib=kp(s,I)
    for A in (Lam[:,:2*m]*ia,Lam[:,2*m:]*ib):
        assert abs(A.det())==1
    # Primal receiver (lambda,lambda B) is unit on each such two-ray selection.
    Sel=diag(ia,ib)
    assert abs((L*Sel).det())==1
    unit_checks+=1
for r,s in product(duals,repeat=2):
    R=diag(kp(r,I),kp(s,I))
    assert abs((R*V).det())==1
    unit_checks+=1

# All selected complementary physical ray pairs and incompatibility of the third.
P=diag(1,0)
for i,j in permutations(range(3),2):
    h=Matrix.hstack(rays[i],rays[j]); qi=h*P*h.inv()
    phase=kp(qi,eye(4*m))+kp(eye(2)-qi,B)
    assert phase*(kp(qi,eye(4*m))+kp(eye(2)-qi,B.inv()))==eye(8*m)
    for k in range(3):
        vec=kp(rays[k],eye(4*m))
        assert (phase*vec).rank()==4*m
        two=Matrix.hstack(vec,phase*vec)
        assert two.rank()==(4*m if k in (i,j) else 6*m)
    # Physical J_B and every private-ray selection commute by distinct-factor
    # structure and each private plane's scalar coefficient.
    for r in rays:
        k=kp(r,I)
        for side in (0,1):
            sub=diag(k,eye(2*m)) if side==0 else diag(eye(2*m),k)
            assert Matrix.hstack(sub,B*sub).rank()==sub.cols

# Profile calculation on the true root-only analogue. Privately scalar units were checked above.
def u(j,n=7):
    A=zeros(n)
    for i in range(n):A[(i+j)%n,i]=6**((i+j)//n)
    return A
def smith(A):
    B=smith_normal_form(A,domain=ZZ)
    return [abs(int(B[i,i])) for i in range(min(B.shape)) if B[i,i]]
J=Matrix.vstack(Matrix.hstack(u(5),zeros(7)),Matrix.hstack(-u(5),u(7)))
def row_span_phase(J):
    n=J.rows//2
    P0=diag(eye(n),zeros(n));P1=eye(2*n)-P0
    return hnf(Matrix.hstack(P0*J,P1*J))
assert row_span_phase(J)==hnf(diag(u(5),u(5)))
for Q0 in (diag(u(4),u(5)),diag(u(5),u(4))):
    assert row_span_phase(Q0)==hnf(Q0)
assert smith(J).count(6)-smith(row_span_phase(J)).count(6)==2
# Rank-two selected-private ray paired joint obstruction is the exact off-diagonal difference.
x,y,w=symbols('a b w', nonzero=True)
M=Matrix([[x+y,x/w+y],[x*w+y,x+y]])
assert (M[1,0]-M[0,1]-x*(w-1/w)).simplify()==0
print(f"strict X/Y grade bounds; six compatible A charts; {unit_checks} robust private-ray unit checks; paired old rank4/rank3-cut joint matrices and exact global section/projected profiles passed")
