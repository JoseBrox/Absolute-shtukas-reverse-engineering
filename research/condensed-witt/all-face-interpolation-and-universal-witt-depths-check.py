"""Exact independent finite checks of the supplied evaluation-order hierarchy.
No native overlap is constructed. Python 3 standard library only.
"""
from fractions import Fraction as F
from itertools import combinations, product
from functools import lru_cache
from random import Random
from math import prod

INF=10**9
counts={}
def ck(ok, category):
    if not ok:
        raise AssertionError(category)
    counts[category]=counts.get(category,0)+1

def v(x,p):
    if x==0:return INF
    e=0
    while x%p==0:x//=p;e+=1
    return e
def vf(x,p):
    return v(x.numerator,p)-v(x.denominator,p) if x else INF

# Raw p-local Smith elimination with tracked *row* transformation, no
# greedy ordering or Newton evaluation used by this reference.
def smith(M,p,track=False):
    M=[list(map(F,row)) for row in M]
    m,n=len(M),len(M[0])
    U=[[F(int(i==j)) for j in range(m)] for i in range(m)] if track else None
    d=[]
    for j in range(min(m,n)):
        a,i,k=min((vf(M[i][k],p),i,k) for i in range(j,m) for k in range(j,n))
        if a==INF:break
        d.append(a);M[j],M[i]=M[i],M[j]
        if track:U[j],U[i]=U[i],U[j]
        for row in M:row[j],row[k]=row[k],row[j]
        for i in range(j+1,m):
            if not M[i][j]:continue
            t=M[i][j]/M[j][j]
            if vf(t,p)<0:raise AssertionError("nonintegral pivot")
            M[i][j]=F(0)
            for k in range(j+1,n):M[i][k]-=t*M[j][k]
            if track:
                for k in range(m):U[i][k]-=t*U[j][k]
        # Subtracting scaled pivot column clears remaining pivot row, changes
        # no trailing entries since all below-pivot column entries are zero.
        for k in range(j+1,n):M[j][k]=F(0)
    return d,U

@lru_cache(None)
def constraints(T,p):
    d,U=smith([[x**j for j in range(len(T))] for x in T],p,True)
    assert len(d)==len(T)
    assert all(a>=0 for a in d)
    assert all(vf(c,p)>=0 for row in U for c in row)
    return d,U

def reference(S,r,p,h=None):
    # Every raw face image iff transformed components have corresponding
    # pivot divisibility. Taking all such dual rows computes the entire
    # intersection; clip each *face* pivot first when testing fresh caps.
    rows=[]
    for I in combinations(range(len(S)),r):
        T=tuple(S[i] for i in I)
        d,U=constraints(T,p)
        for a,row in zip(d,U):
            if h is not None:a=min(a,h)
            z=[F(0)]*len(S)
            for i,c in zip(I,row):z[i]=c/F(p**a)
            rows.append(z)
    ds,_=smith(rows,p)
    return sorted(-a for a in ds)

def leaf(S,x,r,p):
    return sum(sorted((v(x-y,p) for y in S if x!=y),reverse=True)[:r-1])
def greedy(S,r,p,sign=1):
    S=list(S);out=[]
    while S:
        x=max(S,key=lambda x:(leaf(S,x,r,p),sign*x))
        out.append(leaf(S,x,r,p));S.remove(x)
    return out[::-1]
def cluster_defect(S,r,p):
    depth=max((v(x-y,p) for x,y in combinations(S,2)),default=0)
    ans=0
    for d in range(1,depth+1):
        C={}
        for x in S:C[x%p**d]=C.get(x%p**d,0)+1
        for c in C.values():
            j=max(0,c-r+1);ans+=j*(j-1)//2
    return ans
def threshold(S,r,p):
    if r==len(S):return INF
    H=INF
    for T in combinations(S,r+1):
        a=min(v(x-y,p) for x,y in combinations(T,2))
        if a>0:H=min(H,max(leaf(T,x,r+1,p) for x in T)-a+1)
    return H

rng=Random(20261228)
cases=set()
for n in (2,3,4,5):
    for S in combinations(range(7),n):cases.add(S)
for n in (3,4,5,6,7):
    for _ in range(12):
        cases.add(tuple(sorted(rng.sample(range(-90,151),n))))
for S in ((1,3,9,27),(1,3,5,9,17,33),(0,1,3,9,10,27,28),
          (0,1024,1,3,5,7,9),(0,16,32,64,256,257),(1,5,25,125,625,3125)):
    cases.add(tuple(sorted(S)))
for p in (2,3,5):
    for S in sorted(cases):
        native,_=constraints(S,p)
        n=len(S)
        for r in range(1,n+1):
            b=greedy(S,r,p)
            ck(b==greedy(S,r,p,-1)==reference(S,r,p),"raw_full_smith")
            ck(sum(native)-sum(b)==cluster_defect(S,r,p),"cluster_length")
            observed=INF
            for h in range(1,max(native)+2):
                ref=reference(S,r,p,h)
                ck(ref==[min(h,a) for a in b],"raw_fresh_smith")
                dd=sum(min(h,a) for a in native)-sum(ref)
                ck(dd>=0,"ambient_quotient_sign")
                if dd and observed==INF:observed=h
            ck(observed==threshold(S,r,p),"first_detecting_cap")
    constraints.cache_clear()

# Elementary polynomial operations over Z[q]; independent exact division.
def trim(a):
    a=list(a)
    while len(a)>1 and a[-1]==0:a.pop()
    return tuple(a)
def plus(a,b):
    return trim([(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0)
                 for i in range(max(len(a),len(b)))])
def neg(a):return tuple(-t for t in a)
def sub(a,b):return plus(a,neg(b))
def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):c[i+j]+=x*y
    return trim(c)
def power(a,t):
    b=(1,)
    for _ in range(t):b=mul(b,a)
    return b
def mon(i):return (0,)*i+(1,)
def exactdiv(a,b):
    a=trim(a);b=trim(b)
    if a==(0,):return (0,)
    if len(a)<len(b):raise AssertionError(("short division",a,b))
    A=list(a);Q=[0]*(len(a)-len(b)+1)
    for k in range(len(Q)-1,-1,-1):
        z,rem=divmod(A[k+len(b)-1],b[-1])
        if rem:raise AssertionError("nonintegral quotient")
        Q[k]=z
        for j,v in enumerate(b):A[k+j]-=z*v
    if any(A):raise AssertionError(("nonzero remainder",a,b))
    return trim(Q)
def ev(a,q):
    z=0
    for x in reversed(a):z=z*q+x
    return z
@lru_cache(None)
def phi(e):
    a=sub(mon(e),(1,))
    for k in range(1,e):
        if e%k==0:a=exactdiv(a,phi(k))
    return a
@lru_cache(None)
def D(j):
    a=(1,)
    for k in range(1,j+1):a=mul(a,sub(mon(k),(1,)))
    return a
@lru_cache(None)
def B(j,r):
    a=(1,)
    for e in range(1,j+1):a=mul(a,power(phi(e),min(j//e,r-1)))
    return a
@lru_cache(None)
def N(i,j):
    if i<j:return (0,)
    a=(1,)
    for k in range(j):a=mul(a,sub(mon(i),mon(k)))
    return exactdiv(a,D(j))

for n in range(2,9):
    ck(all(N(j,j)==mon(j*(j-1)//2) for j in range(n)),"laurent_unimodular")
    for r in range(1,n+1):
        for j in range(n):
            if r==n:ck(B(j,r)==D(j),"laurent_native_factor")
            ratio=(1,)
            for e in range(1,j//r+1):ratio=mul(ratio,phi(e))
            ck(mul(B(j,r),ratio)==B(j,r+1),"laurent_inclusion_factor")
            ck(mul(B(j,r),exactdiv(D(j),B(j,r)))==D(j),"laurent_relative_factor")
            vals=[mul(B(j,r),N(i,j)) for i in range(n)]
            # Reconstruct the actual integral polynomial on every face over
            # Z[q] by direct Newton division with roots q^i.
            for T in combinations(range(n),r):
                C=[]
                for i in T:
                    val=vals[i];P=(1,)
                    for k,c in zip(T,C):
                        val=sub(val,mul(P,c));P=mul(P,sub(mon(i),mon(k)))
                    C.append(exactdiv(val,P))
                ck(True,"laurent_face_interpolation")

for p in (2,3,5,7):
    for q in (-7,-5,-3,2,3,5,7,9,13):
        if q%p==0:continue
        for n in (2,3,4,5,6):
            S=tuple(sorted(q**i for i in range(n)))
            for r in range(1,n+1):
                b=[v(ev(B(j,r),q),p) for j in range(n)]
                ck(b==greedy(S,r,p)==reference(S,r,p),"specialized_global_ordinary")
                h=1+max(b)//2
                ck(reference(S,r,p,h)==[min(h,a) for a in b],"specialized_global_fresh")
    constraints.cache_clear()

# Actual subgroup equality, independent of Smith lengths, over Z/p^h and
# the truncated equal-characteristic polynomial DVR F_p[t]/t^h.
class Ring:
    def __init__(self,p,h,charp):
        self.p=p;self.h=h;self.q=p**h;self.charp=charp
        if charp:
            self.digits=[tuple((x//p**j)%p for j in range(h)) for x in range(self.q)]
    @lru_cache(None)
    def add(self,x,y):
        if not self.charp:return (x+y)%self.q
        return sum(((a+b)%self.p)*self.p**j for j,(a,b) in enumerate(zip(self.digits[x],self.digits[y])))
    @lru_cache(None)
    def mul(self,x,y):
        if not self.charp:return x*y%self.q
        a,b=self.digits[x],self.digits[y]
        return sum(sum(a[k]*b[j-k] for k in range(j+1))%self.p*self.p**j for j in range(self.h))
    def constant(self,c):return c%self.p if self.charp else c%self.q
    def pow(self,x,i):
        a=1
        for _ in range(i):a=self.mul(a,x)
        return a
    def eval(self,a,x):
        z=0
        for c in a[::-1]:z=self.add(self.mul(z,x),self.constant(c))
        return z
    def span(self,G,n):
        V={(0,)*n}
        for g in G:
            translates={tuple(self.mul(t,v) for v in g) for t in range(self.q)}
            if translates<=V:continue
            V={tuple(self.add(x,y) for x,y in zip(a,b)) for a in V for b in translates}
        return V

def finite(R,u,n):
    X=tuple(R.pow(u,i) for i in range(n))
    ambient=set(product(range(R.q),repeat=n))
    for r in range(1,n+1):
        faces={}
        for T in combinations(range(n),r):
            faces[T]=R.span([tuple(R.pow(X[i],j) for i in T) for j in range(r)],r)
        true={a for a in ambient if all(tuple(a[i] for i in T) in V for T,V in faces.items())}
        pred=R.span([tuple(R.mul(R.eval(B(j,r),u),R.eval(N(i,j),u)) for i in range(n))
                     for j in range(n)],n)
        ck(true==pred,"actual_ambient_subgroup")

for p,h,us,n in ((2,1,(1,3,-1),5),(2,2,(1,3,-1,5),5),
                 (2,3,(1,3,-1,5),4),(3,1,(1,-1,2),5),
                 (3,2,(1,-1,2,4),3),(5,1,(1,-1,2,3),4)):
    R=Ring(p,h,False)
    for u in us:finite(R,u%R.q,n)
for p,h,n in ((2,2,4),(2,3,4),(3,2,3),(3,1,4),(5,1,3)):
    R=Ring(p,h,True)
    U={1,p-1}
    if h>1:U.add(1+p)
    for u in sorted(U):finite(R,u,n)

for key in sorted(counts):print(key,counts[key])
print("total",sum(counts.values()))
print("PASS: exact finite evaluation controls; no native overlap or full-theorem Lean verification")
