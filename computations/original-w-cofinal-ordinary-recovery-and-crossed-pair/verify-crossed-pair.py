from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, factorial
from random import Random

r=F(1); delta=F(1,256); th=delta/256
lam=lambda s:-r/2+delta*s/4
om=lambda s:-r/2+delta+(r-delta)*s
geo=nest=bound=0
for n in list(range(9,161))+[257,1024,4097]:
    for t in {isqrt(n),n.bit_length()-1,1,(n-1)//2}:
        assert 1<=t<n/2
        for theta in [-th,0,th]:
            A=[(lam(F(i,n))-theta,om(F(i,n))+theta) for i in range(n+1)]
            C=(A[t][0],A[n-t][1])
            assert t<n-t and (t,n-t) not in {(i,i) for i in range(n+1)}
            assert (t,n-t) not in {(i+1,i) for i in range(n)}
            assert A[0][0]<C[0]<C[1]<A[-1][1]
            assert max(a for a,b in A)<min(b for a,b in A)
            maximal=[i for i,(a,b) in enumerate(A) if not(C[0]<=a and b<=C[1])]
            assert maximal==list(range(t))+list(range(n-t+1,n+1))
            L,R=(A[0][0],C[0]),(C[1],A[-1][1])
            assert (L[1]-L[0])+(R[1]-R[0])==(r-3*delta/4)*F(t,n)<r*F(t,n)
            assert all(not(a<L[1] and b>R[0]) for a,b in A)
            geo+=1
    t=isqrt(n)
    for J in [1,3,9,20,400,7001]:
        a=F(7*t,13*n); b=F(22*t,9*J)
        assert min(a,b)**2<=F(2*7*11,13*9*J)
        if J>=9:
            tlog=n.bit_length()-1
            if n<=J: assert tlog<=J.bit_length()-1
            else: assert F(tlog,n)<=F(J.bit_length(),J)
        bound+=1
for i in range(3,12):
    n=factorial(i)**2; N=factorial(i+1)**2
    assert N%n==0 and F(isqrt(N),N)<F(isqrt(n),n)<F(1,2)
    assert all(n%d==0 for d in range(1,i+1))
    nest+=1

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
def eg(a,b):
    if b==0: return (abs(a),1 if a>0 else -1,0)
    g,u,v=eg(b,a%b)
    return g,v,u-(a//b)*v
def iker(A,d):
    B=[tuple(int(i==j) for i in range(d)) for j in range(d)]
    for row in A:
        k=next((i for i,c in enumerate(B) if dot(row,c)),None)
        if k is None: continue
        B[0],B[k]=B[k],B[0]
        for j in range(1,len(B)):
            x,y=dot(row,B[0]),dot(row,B[j])
            if not y: continue
            g,u,v=eg(x,y)
            a,b=B[0],B[j]
            B[0]=tuple(u*s+v*t for s,t in zip(a,b))
            B[j]=tuple((-y//g)*s+(x//g)*t for s,t in zip(a,b))
            assert dot(row,B[j])==0 and dot(row,B[0])==g
        B=B[1:]
    assert all(all(dot(row,c)==0 for row in A) for c in B)
    return B
def floors(A,d,q):
    l=len(A)
    return [v[:d] for v in iker([row+tuple(-q*int(i==j) for j in range(l))
                                 for i,row in enumerate(A)],d+l)]
def im_mod(cols,q,h):
    S={(0,)*h}
    for v in cols:
        W=[tuple(i*x%q for x in v) for i in range(q)]
        S={tuple((a+b)%q for a,b in zip(u,w)) for u in S for w in W}
    return S
def mm(A,v): return tuple(dot(row,v) for row in A)
def det(R):
    if not R: return 1
    return sum((-1)**i*x*det([row[:i]+row[i+1:] for row in R[1:]]) for i,x in enumerate(R[0]) if x)
def content(cols,h):
    for d in range(min(len(cols),h),0,-1):
        m=0
        for c in combinations(cols,d):
            for ix in combinations(range(h),d):
                m=gcd(m,det([tuple(v[i] for i in ix) for v in c]))
                if m==1: return 1
        if m:return m
    return 1

rng=Random(972441)
Hs=[(0,1,2),(1,2,3),(2,3,4)]
Ablocks=[[i for i,A in enumerate(Hs) if c in A] for c in range(5)]
trials=nonzero=numsplit=paid=0
for p,j,J in [(2,1,1),(2,1,2),(2,2,2),(3,1,1),(3,1,2)]:
  q0,q=p**j,p**J
  for rep in range(22 if q<=4 else 8):
    # Disjoint finite integer controls, not models of the original W maps.
    u=1+rep%2
    L=[tuple(rng.randint(-2,2)*(p**rng.randrange(2)) for _ in range(u)) for i in range(5)]
    if rep%4==0:
        L[1]=(p,)+(0,)*(u-1); L[3]=(p,)+(0,)*(u-1)
    if rep%4==1:
        L[2]=(p,)+(0,)*(u-1)
    def row(c,m): return (0,)*(u*m)+L[c]+(0,)*(u*(2-m))
    A=[row(c,m) for m,C in enumerate(Hs) for c in C]
    Dh=[]
    for m in range(2):
        for c in sorted(set(Hs[m])&set(Hs[m+1])):
            Dh.append(tuple(a-b for a,b in zip(row(c,m),row(c,m+1))))
    paste=[row(c,ix[0]) for c,ix in enumerate(Ablocks)]
    D=3*u
    O=im_mod([mm(paste,v) for v in iker(Dh,D)],q0,5)
    R=im_mod([mm(paste,v) for v in floors(Dh,D,q)],q0,5)
    N=[mm(Dh,v) for v in floors(Dh,D,q)]
    FL=[mm(Dh,v) for v in floors(A,D,q0)]
    iz,iw=content(FL,4),content(FL+N,4)
    assert O<=R and len(R)*iw==len(O)*iz
    fresh=[]
    for C in Hs:
        fresh.append(im_mod([tuple(L[c][l] for c in C) for l in range(u)],q,len(C)))
    V={x for x in product(range(q),repeat=5)
       if all(tuple(x[c] for c in C) in local for C,local in zip(Hs,fresh))}
    assert {tuple(x%q0 for x in v) for v in V}==R
    M=im_mod([tuple(L[c][l] for c in range(5)) for l in range(u)],q,5)
    VB={v for v in V if v[1:4]==(0,0,0)}
    MB={v for v in M if v[1:4]==(0,0,0)}
    assert len(V)*len(MB)==len(M)*len(VB)
    BL={v for v in VB if v[4]==0}; BR={v for v in VB if v[0]==0}
    assert len(VB)==len(BL)*len(BR)
    absolute=q*(3 if p==3 else 1)
    for x in sorted(V)[:8]:
        z=next(w for w in M if w[1:4]==x[1:4])
        b=tuple((a-c)%q for a,c in zip(x,z))
        assert b[1:4]==(0,0,0)
        first=tuple(-a%absolute for a in x)
        corrected=tuple((a+c)%absolute for a,c in zip(first,b))
        detector=tuple(-3*a%absolute for a in corrected)
        k=tuple(-a%q for a in z)
        assert tuple((a+3*c)%absolute for a,c in zip(detector,k))==(0,)*5
        paid+=1
    nonzero+=len(R)>len(O); numsplit+=1; trials+=1
assert nonzero>0
print(f"EW: {geo} original crossed-head/true-collar guards; {nest} nested cofinal guards.")
print(f"EW: {bound} exact joint-depth bound checks; {trials} independent integer/fresh floor controls ({nonzero} strict), {numsplit} two-collar splittings, {paid} paid corrections.")
print("No W rank, torsion conductor, or unaugmented-path estimate inferred.")
