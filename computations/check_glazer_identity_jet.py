"""Independent exact controls for the identity-chart graph-jet family. Python stdlib only."""
from fractions import Fraction as Q
from itertools import product,combinations
from math import comb,factorial,lcm

def inv(A):
    n=len(A)
    a=[[Q(x) for x in row]+[Q(int(i==j)) for j in range(n)] for i,row in enumerate(A)]
    for j in range(n):
        k=next(k for k in range(j,n) if a[k][j])
        a[j],a[k]=a[k],a[j]
        v=a[j][j];a[j]=[x/v for x in a[j]]
        for k in range(n):
            if k!=j:
                v=a[k][j];a[k]=[x-v*y for x,y in zip(a[k],a[j])]
    return [s[n:] for s in a]

def jet(nodes,ms,n):
    return [0 if h>n else factorial(h)*comb(n,h)*x**(n-h) for x,m in zip(nodes,ms) for h in range(m)]

def mul(P,Q_):
    R=[0]*(len(P)+len(Q_)-1)
    for i,x in enumerate(P):
        for j,y in enumerate(Q_):R[i+j]+=x*y
    return R

def predicted(nodes,ms,i,h):
    B=[1]
    for j,(b,m) in enumerate(zip(nodes,ms)):
        if j!=i:
            for _ in range(m):B=mul(B,[nodes[i]-b,1])
    D=[Q(1,B[0])]
    for k in range(1,ms[i]-h):
        D.append(-sum((B[u]*D[k-u] for u in range(1,min(k,len(B)-1)+1)),Q(0))/B[0])
    c=factorial(h)*lcm(*(d.denominator for d in D))
    return c

def check(nodes,ms):
    n=sum(ms);A=[jet(nodes,ms,k) for k in range(n)]
    B=inv(A)
    actual=[lcm(*(t.denominator for t in s)) for s in B]
    expect=[predicted(nodes,ms,i,h) for i in range(len(ms)) for h in range(ms[i])]
    assert actual==expect
    # Cayley-Hamilton recurrence verifies all higher moment rows have integral expressions.
    poly=[1]
    for x,m in zip(nodes,ms):
        for _ in range(m):poly=mul(poly,[-x,1])
    for n0 in range(3):
        J=[jet(nodes,ms,n0+j) for j in range(n+1)]
        assert all(sum(a*b for a,b in zip(poly,col))==0 for col in zip(*J))
    return actual

cnt=0
for r in (1,2,3):
    for nodes in combinations(range(-2,3),r):
        for ms in product(range(1,4),repeat=r):
            check(nodes,ms);cnt+=1
# Exact scalar denominator changes with unit residues despite identical pairwise collision depths.
assert check((0,5,10),(2,1,1))[0]==500
assert check((0,5,-5),(2,1,1))[0]==25
# Test optimality on the *image* of the integral input lattice, not arbitrary independently noisy rows.
# For full image J=E Z_p^n, jet differences in p^N Z_p^n must lie in J.
def indist(A,p,N,k,s):
    mod=p**N
    for v in product(range(p**max(N,k)),repeat=len(A)):
        if v[s]%p**k and all(sum(x*y for x,y in zip(row,v))%mod==0 for row in A):return True
    return False
for nodes,ms,p in [((0,2),(1,1),2),((0,3),(1,1),3),((2,),(3,),2)]:
    A=[jet(nodes,ms,k) for k in range(sum(ms))];cost=check(nodes,ms)
    for s,c in enumerate(cost):
        v=0
        while c%p==0:c//=p;v+=1
        assert not indist(A,p,1+v,1,s)
# Sharp change from realizable mod-2 shortcut to full inverse loss for odd output digit parity.
A=[jet((0,2),(1,2),n) for n in range(3)]
assert A==[[1,1,0],[0,2,1],[0,4,4]]
for a,b,c in product(range(4),repeat=3):
    y=[sum(x*z for x,z in zip(row,(a,b,c))) for row in A]
    assert 2*c==y[2]-2*y[1] and c%2==y[1]%2
for k in range(2,30):
    v=(2**(k-2),-2**(k-2),2**(k-1))
    assert [sum(x*z for x,z in zip(row,v)) for row in A]==[0,0,2**k]
# maximal contact with a genuinely mixed test
c=[1,-2,0,-1,1]
vals=[sum(a*b for a,b in zip(c,jet((0,1,2),(1,3,1),k))) for k in range(6)]
assert vals==[0,0,0,0,2,10], vals
print(cnt,"Hermite systems; independent exact row denominators and annihilating recurrences; mixed sharp contact and residue controls passed.")
def ray(r,D,H,N):
    K=2+2*max(H,N); q=max(2,D+1)
    return (1,)+tuple(K**(q**i) for i in range(r-1))
boxes=0
for r,D in [(2,2),(3,2),(3,1),(3,0)]:
    N=1;H=1;v=ray(r,D,H,N)
    frequencies=[sum(a*b for a,b in zip(nu,v)) for nu in product(range(-N,N+1),repeat=r)]
    assert len(frequencies)==len(set(frequencies))==(2*N+1)**r
    for j in range(D+1):
        alpha=[aa for aa in product(range(j+1),repeat=r) if sum(aa)==j]
        from math import prod
        vv=[prod(w**e for w,e in zip(v,aa)) for aa in alpha]
        codes=[sum(a*b for a,b in zip(coef,vv)) for coef in product(range(-H,H+1),repeat=len(alpha))]
        assert len(codes)==len(set(codes));boxes+=len(codes)
print(boxes,'homogeneous coefficient configurations checked for injectivity; frequency grids distinct.')


# Separate dual and tail controls, with no use of the Hermite inverse above.
def table(nodes,multiplicities):
    columns=[(a,j) for a,m in zip(nodes,multiplicities) for j in range(m)]
    def f(n,a,j):
        return 0 if n<j else factorial(n)//factorial(n-j)*a**(n-j)
    E=[[f(n,a,j) for a,j in columns] for n in range(len(columns))]
    return E,columns,f

cases=[((0,2),(1,2),2,5), ((0,3),(1,2),3,3), ((0,2,4),(1,1,1),2,5),
       ((-1,1,3),(1,1,1),2,5), ((2,),(3,),2,4), ((0,3),(1,1),3,4)]
control=0
for nodes,mult,p,nmax in cases:
    E,cols,fn=table(nodes,mult); d=len(cols)
    for n in range(1,nmax+1):
        q=p**n
        dual_im=set(); primal_budget=[n]*d
        for v in product(range(q),repeat=d):
            y=tuple(sum(a*b for a,b in zip(row,v))%q for row in E)
            dual_im.add(tuple(sum(a*b for a,b in zip(row,v))%q for row in zip(*E)))
            if any(y): continue
            for j,a in enumerate(v):
                s=0
                while a and a%p==0:
                    s+=1; a//=p
                if a: primal_budget[j]=min(primal_budget[j],s)
        for k in range(1,n+1):
            for j in range(d):
                target=tuple(p**(n-k)*int(i==j) for i in range(d))
                assert (primal_budget[j]>=k)==(target in dual_im)
                control+=1
print(control, "dual cokernel / primal kernel agreements")

# Signed dyadic/rational inputs at the improved safe radius, exact partial
# sums enclosed via an elementary geometric tail. This is a control, not
# the general bound proof.
ex=[((0,1,2),(1,3,1),[1,-2,0,-1,1]),((-13,17),(2,2),[-3,4,-2,1]),
    ((1000,),(1,),[1]),((0,),(5,),[0,0,0,0,5]),((-2,3),(1,1),[0,-4]),
    ((1,4),(2,2),[-1,1,1,-1]),((-1,1),(3,2),[1,2,-1,-1,0])]
cases=0
for nodes,mult,c in ex:
    E,cols,fn=table(nodes,mult); d=len(cols); H=max(map(abs,c)); A=max(map(abs,nodes)); M=max(1,A)
    R=Q(1,4*d*H*min(3**A,M**d)*factorial(d-1))
    first=next(n for n,row in enumerate(E) if sum(a*b for a,b in zip(c,row)))
    for x in (R,-R,R/3,-R/3):
        L=d+9
        s=sum(Q(sum(a*fn(n,*col) for a,col in zip(c,cols)),factorial(n))*x**n for n in range(L+1))
        erm=abs(x)*M
        err=d*H*erm**(L+1)/(1-erm)
        leading=sum(a*b for a,b in zip(c,E[first]))*x**first
        assert (s if leading>0 else -s)-err >= abs(x)**first/(2*factorial(first))
        cases+=1
print(cases,"exact finite partial-sum enclosures at larger radii")
