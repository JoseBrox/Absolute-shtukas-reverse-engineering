"""Exact transported matching coordinates and named support hulls."""
from itertools import product
from sympy import Matrix, eye, zeros
from sympy.matrices.normalforms import hermite_normal_form

# 0,1 are the common words; 2,3 exclusive to M and 4,5 exclusive to N.
e = [eye(6)[:,i] for i in range(6)]
d=e[0]-e[1]
pair = [(0,2),(1,3),(0,4),(1,5)]
sums = [e[i]+e[j] for i,j in pair]
K=Matrix.hstack(d,*sums)
assert K.rank()==5
normal=Matrix([[1,1,-1,-1,-1,-1]])
assert normal*K==zeros(1,5)
# b0 reads outer-first and shared-last; b1 reads the other two.
def op(which,b):
    s,t=2*which,2*which+1
    i,j = ((pair[s][1],pair[t][0]) if b==0 else (pair[s][0],pair[t][1]))
    return sums[s]*e[i].T+sums[t]*e[j].T
Q=[op(k,b) for k,b in product(range(2),repeat=2)]
assert (Q[2]*Q[0]-Q[0]*Q[2])*d==e[3]-e[5]
assert (Q[3]*Q[1]-Q[1]*Q[3])*d==e[4]-e[2]
assert all(normal*q*K==zeros(1,5) for q in Q)
assert Matrix.hstack(K,e[0]).det() in (-1,1)
assert {0,1,2,3}&{0,1,4,5}=={0,1}
# Monic U^7=6 gives seven actual scalar positions. HNF here checks
# the compressed images and old/widened read profiles at finite depth.
u=zeros(7)
for i in range(6):u[i+1,i]=1
u[0,6]=6

def tensor(col, power):
    return Matrix.vstack(*(int(x)*u**power for x in col))

def same(a,b,q):
    return hermite_normal_form(Matrix.hstack(a,q*eye(a.rows)))==hermite_normal_form(Matrix.hstack(b,q*eye(b.rows)))

for p,n,k in product((2,3,5,7),range(1,4),range(2)):
    offset=2*k
    x,y=e[2+offset],e[3+offset]
    H=Matrix.hstack(tensor(d,4),tensor(e[1]+y,7),tensor(y-x,5))
    I=Matrix([[int(j==i) for j in range(6)] for i in (0,1)])
    from sympy import kronecker_product
    assert same(kronecker_product(I,eye(7))*H,
                Matrix.hstack(tensor(Matrix([1,-1]),4),tensor(Matrix([0,1]),7)),p**n)
    for b in (0,1):
        a,bexp=(5,4) if b==0 else (4,5)
        R=kronecker_product(Q[2*k+b],eye(7))
        assert same(R*H,Matrix.hstack(tensor(sums[offset],a),tensor(sums[offset+1],bexp)),p**n)
        Kh=Matrix.hstack(*(tensor(K[:,i],4) for i in range(5)))
        assert same(R*Kh,Matrix.hstack(tensor(sums[offset],4),tensor(sums[offset+1],4)),p**n)
print("24 finite named-matching controls; both commutators and rank-five/six support pivots.")
