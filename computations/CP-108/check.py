"""Exact finite checks for CP108. Use Python 3 with SymPy and assertions enabled."""
from itertools import combinations as choose, product
from math import comb, factorial
from fractions import Fraction
import sympy as s
from sympy.matrices.normalforms import smith_normal_form

T, y = s.symbols('T y')
I = s.eye
mat = s.Matrix
H = mat([[0,1,1],[1,0,1],[1,T,0]])
D = [s.diag(T,1,T),s.diag(T,1,1),I(3)]
E = [s.diag(1,1,T),I(3),s.diag(1,T,T)]
def constant_ray(v):
    j = next(z for z in v if z != 0)
    return all(not s.cancel(z/j).has(T) for z in v)

for i in range(3):
    for j in range(3):
        if i != j:
            assert constant_ray(H[j,:]*D[i])
            assert constant_ray(E[i].inv()*H[:,j])
u = mat([1,1,-1])
e1, e2, e3 = [I(3)[:,i] for i in range(3)]
for M, eig in [
    (D[0].inv(), [(e2,1),(e1,1/T),(e3,1/T)]),
    (H, [(e1,1),(e3,1),(u,(1+T)/2)]),
    (E[2].inv()*H, [(e1,1/T),(e2,1),(u,(1+1/T)/2)])]:
    A = M.subs(T,1).inv()*M
    for v,l in eig:
        assert (A*v-l*v).applyfunc(s.cancel)==s.zeros(3,1)
print("G2: six face charts and three overlap eigenbases verified")
for n in [3,5,7,11,13,17,19]:
    shift = I(n)[:,list(range(1,n))+[0]]
    assert (I(n)+2*shift).det() == 1+2**n
print("G3: seven cyclic double determinants verified")

# Pencils and a separate jet count. Twice the threshold is h in integer units.
a,b,c,d=1-2*y,y**2,2-3*y,y**3
assert s.expand(a*d-b*c+2*y**2*(1-y)**2)==0
for v in [b,d,a+b,c+d]:
    assert s.rem(v,y**2 if v in [b,d] else (y-1)**2,y)==0
assert s.degree(a,y)<=1 and s.degree(c,y)<=1
# F(24c)F(6c)/F(sqrt(2)c) < 1/10 using a<1/3, exp(c^2)<2, sqrt(2)>7/5.
assert Fraction(144**3*2*5,3*200**3*2*7)<Fraction(1,10)
trials=0
for m,l in product(range(7),repeat=2):
    for h in range(1,2*m+l+2):
        if 3*h<=3*m+l and 3*(h-l)<=2*m:
            continue
        # The zero and infinity conditions leave monomials. At one use binomial jets.
        mons=[(i,j) for i in range(m+1) for j in range(l+1) if h<=2*i+j<=2*m+l-h]
        if not mons:
            continue
        A=mat([[comb(i,k)*comb(j,t) for i,j in mons]
               for k in range(m+1) for t in range(l+1) if 2*k+t<h])
        assert A.rank()==len(mons)
        trials+=1
print("R: exact pencil, tail separation and",trials,"nonempty excluded jet systems verified")

v=[mat([1,0]),mat([0,1]),mat([1,1])]
tensor=s.kronecker_product
C=[tensor(x,I(2)) for x in v]
P=[tensor(I(2),x) for x in v]
L=[tensor(x,x) for x in v]
def cols(*A):
    return mat.hstack(*A)
def proj(B,indices):
    return B[:,indices]*B.inv()[indices,:]
def preserves(A,U):
    return cols(U,A*U).rank()==U.cols
minor_count=0
G=mat([[2,-1],[-1,2]])/s.sqrt(3)
GG=tensor(G,G)
def verify_gram(B, metric):
    K=B.T*GG*B
    assert s.simplify(K.det())==s.simplify(metric.det())==1
    assert s.simplify((metric.inv()*K).trace() - s.Rational(16,3))<=0

for i in range(3):
    j,k=[a for a in range(3) if a!=i]
    F=cols(P[j],P[k])
    B=cols(P[i],L[j],L[k])
    for chart,blocks,marks in [(F,[[0,1],[2,3]],C+[L[j],L[k]]),
                               (B,[[0,1],[2],[3]],L+[C[j],C[k]])]:
        assert abs(chart.det())==1
        for indices in blocks:
            for U in marks:
                assert preserves(proj(chart,indices),U)
    for x,z in choose(v,2):
        verify_gram(cols(P[i]*cols(x,z),L[j],L[k]),I(4))
    verify_gram(B,s.diag(G,I(2)))
    for a,h in [(j,k),(k,j)]:
        other=cols(P[a],L[i],L[h])
        A=proj(other,[2])
        assert A*L[i]==L[i] and A*tensor(v[h],v[i])==s.zeros(4,1)
    M=cols(L[i],C[i]*v[1 if i==0 else 0],C[1 if i==0 else 0])
    assert abs(M.det())==1
    for h in range(1,5):
        for rows,columns in product(choose(range(4),h),repeat=2):
            assert abs(M.extract(rows,columns).det())<=1
            minor_count+=1
print("D: six integral deletions, six cross projections, twelve metric tests and",
      minor_count,"adapted minors verified")

def smith(A):
    return [abs(v) for v in smith_normal_form(A,domain=s.ZZ).diagonal() if v]
Q=mat([[0,1],[1,0],[1,-1]])
U=cols(Q,s.diag(1,1,-1)*Q)
assert smith(Q)==[1,1] and smith(U)==[1,1,2]
B=mat([[1,0,1],[1,1,0],[0,1,1]])
assert smith(tensor(B,I(4)))==[1]*8+[2]*4

# Actual integral big-Witt substitution H_j -> product of H_i over the support
# of the j-th column of B. Independent of a change to Smith or ghost bases.
from collections import Counter
def monomials(d,start=0):
    if d==0:
        yield ()
    for a in range(start,3*d):
        for tail in monomials(d-1-a//3,a):
            yield (a,)+tail
for d in range(1,6):
    basis=list(monomials(d))
    c=sum(sum(a%3==0 for a in m) for m in basis)
    A=s.zeros(len(basis))
    idx={m:i for i,m in enumerate(basis)}
    for j,m in enumerate(basis):
        f={():1}
        for a in m:
            h=a//3+1
            x,z=[i for i in range(3) if B[i,a%3]]
            g=Counter()
            for u,b in f.items():
                for q in range(h+1):
                    terms=([3*(q-1)+x] if q else [])+([3*(h-q-1)+z] if q<h else [])
                    g[tuple(sorted(list(u)+terms))]+=b
            f=g
        for u,b in f.items():
            A[idx[u],j]=b
    assert abs(A.det(method="domain-ge"))==2**c
    print("W: weight",d,"rank",len(basis),"2-length",c)

# Complete homogeneous-degree counts with finite Smith weights. Here p=2, x=1/2.
# For one label of valuation 1 use the spectrum of CP-S17-W.
def single(limit,a):
    res=[Fraction(0)]*(limit+1)
    def visit(i,left,cost):
        if i>limit:
            res[limit-left]+=Fraction(1,2**cost)
            return
        for n in range(1+left//i):
            e=0 if not (a and i%2) else n+n-n.bit_count()
            visit(i+1,left-n*i,cost+e)
    visit(1,limit,0)
    return res
def times(A,B):
    return [sum(A[i]*B[j-i] for i in range(j+1)) for j in range(len(A))]
def power(A,n):
    X=[1]+[0]*(len(A)-1)
    while n:
        if n%2:
            X=times(A,X)
        A=times(A,A)
        n//=2
    return X
d=6
zero=single(d,0)
mix=times(times(zero,zero),single(d,1))
for b in (3,30,300,3000):
    r=3*b
    Z=power(mix,b)
    N=power(zero,r)
    for k in range(1,d+1):
        S=Fraction(5*b,2)
        assert S**k/factorial(k)*s.prod(1-h/S for h in range(k))<=Z[k]<=N[k]
        # Bound transform error by failed distinct-label mass and coupling error.
        assert abs(Z[k]/N[k]-Fraction(5,6)**k)<=1-Fraction(comb(r,k),N[k])+Fraction(comb(k,2),r)
print("W: 24 exact Laplace and collision bounds verified")
