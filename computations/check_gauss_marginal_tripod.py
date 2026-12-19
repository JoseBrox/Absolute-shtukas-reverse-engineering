"""Exact compression, marked contractions and tripod coefficient controls."""
from itertools import product
from fractions import Fraction


def nonzero(a):
    return {k:x for k,x in a.items() if x}


def marked_tensor(c):
    F={}
    for i,ci in enumerate(c):
        for v in product((0,1), repeat=3):
            idx=tuple(i+3*k for k in v)
            F[idx,1]=ci*(-1)**(3-sum(v))
        F[(i,i,i),0]=1
    return F


def contract(F,axis):
    out={}
    for (idx,j),a in F.items():
        key=idx[:axis]+idx[axis+1:],j
        out[key]=out.get(key,0)+a
    return nonzero(out)


A,B=map(marked_tensor,((3,6,6),(4,4,7)))
assert A.keys()==B.keys()
for axis in range(3):
    assert contract(A,axis)==contract(B,axis)=={((i,i),0):1 for i in range(3)}
def norm_bits(F):
    K={idx for idx,j in F}
    return tuple(sum(F.get((idx,j),0)*F.get((idx,k),0) for idx in K)
                 for j,k in ((0,0),(0,1),(1,1)))
assert norm_bits(A)==norm_bits(B)==(3,-15,648)
assert (1+2*Fraction(1,2))>(1+2*Fraction(1,2)**2)


def vp(n,p):
    k=0
    while n%p==0:
        k+=1
        n//=p
    return k


for integer in (2,3,6,11,30):
    for U in (Fraction(1,7),Fraction(1),Fraction(5,3),Fraction(-2)):
        q=2*integer**2*U
        C=[2*integer**(2+2*m) for m in (1,2)]
        D=(1-C[0]*U)*(1-C[1]*U)
        for m in (1,2):
            tm=integer**m
            a=(1-q*tm**2)/(1+q*tm**2)
            b=2*tm/(1+q*tm**2)
            assert a*a+q*b*b==1
            lhs=[D/a * a**(3-k)*(-q*b)**k+D*q/b * b**(3-k)*a**k
                 for k in range(4)]
            K=integer**(2-m)*U*(1-C[2-m]*U)*(1-6*C[m-1]*U+C[m-1]**2*U**2)
            assert lhs==[D,0,q*D,K]
        for p in (2,3,5,7,11):
            assert [sum(vp(x,p) for x in val) for val in product((1,integer),repeat=2)].count(
                2*vp(integer,p))==(4 if integer%p else 1)

# Equal endpoint statistics, different actual Gauss curves.
P,Q=(2,9,9,28),(3,4,14,27)
assert sum(P)==sum(Q)==48
assert sum(x*x for x in P)==sum(x*x for x in Q)==950
assert P[0]*P[1]*P[2]*P[3]==Q[0]*Q[1]*Q[2]*Q[3]==4536
for p in (2,3,7):
    v=[sorted(vp(x,p) for x in L) for L in (P,Q)]
    assert v[0].count(0)==v[1].count(0) and sum(v[0])==sum(v[1])
    if p==3:
        for z in (Fraction(1,2),Fraction(1,3),Fraction(7,8)):
            assert sum(z**e for e in v[1])-sum(z**e for e in v[0])==z*(1-z)**2>0
    else:
        assert v[0]==v[1]

# In the chosen digit base all multiplicities are less than the base.
for p in (2,3,5,7):
    base=p**3
    vals={}
    for counts in product(range(5),repeat=4):
        if sum(counts)>4:
            continue
        x=sum(Fraction(d,base**j) for j,d in enumerate(counts))
        assert x not in vals
        vals[x]=counts
print("Three marked pair restrictions, exact norm controls, all-prime tripod fixtures and histogram digits.")
