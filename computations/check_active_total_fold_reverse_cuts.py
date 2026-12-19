#!/usr/bin/env python3
"""Exact reverse-cut, Walsh-anchor and nonreduced checks on CP-356 (stdlib)."""
from collections import Counter
from itertools import product, combinations

edges=list(combinations(range(4),2))
def anchor_reaches(E,B,j):
    reach={j}
    for _ in range(3):
        for a,b in E:
            if a in reach or b in reach:reach.update((a,b))
    return bool(reach & B)

def dual_certificate(E,B,j):
    """Either an integral row certificate, or a component witness."""
    paths={j:()}
    for _ in range(3):
        for a,b in E:
            if a in paths and b not in paths:paths[b]=paths[a]+((a,b),)
            if b in paths and a not in paths:paths[a]=paths[b]+((b,a),)
    roots=B & paths.keys()
    if roots:
        root=min(roots)
        row=[int(k==root) for k in range(4)]
        for a,b in paths[root]:
            row[a]+=1;row[b]-=1
        assert row==[int(k==j) for k in range(4)]
        return False
    witness=[int(k in paths) for k in range(4)]
    assert witness[j]==1 and all(not witness[k] for k in B)
    assert all(witness[a]==witness[b] for a,b in E)
    return True

# Doubled actual grades from the original one-minus bits and rotating
# target residuals, not from the claimed support tables.
bits=[tuple(1-2*(k==i) for k in range(4)) for i in range(4)]+[(1,1,1,1)]*2
graphs=[tuple(e for e,on in zip(edges,wp) if on) for wp in product((False,True),repeat=6)]
marked=Counter()
for minority,i,sg in product((1,2,3),(1,2,3),(-1,1)):
    ki=1-2*(minority==i)
    C=[2*b[0]+b[i] for b in bits]
    for tau,t in ((1,4),(-1,5)):C[t]+=4*sg*tau*ki
    target=4 if sg*ki==1 else 5
    assert C==[-1 if j==0 else 1 if j==i else 3 if j<4 else 7 if j==target else -1 for j in range(6)]
    for j in (1,2,3):
        rev=[2*b[j]+b[0] for b in bits]
        assert [x for x,c in enumerate(rev) if c>=1]==[x for x in range(6) if x!=j]
        assert [x for x,c in enumerate(rev) if c>=3]==[x for x in range(6) if x not in (0,j)]
        for cut in (1,3,7):
            support={x for x,c in enumerate(C) if c>=cut}
            B=set(range(4))-support
            assert 0 in B and target in support
            count=sum(dual_certificate(E,B,j) for E in graphs)
            assert count==(16 if cut==1 else 10 if cut==3 and i!=j else 0)
            marked[cut]+=len(graphs)
assert marked=={1:3456,3:3456,7:3456}

# Recover the quadratic arithmetic used below from the pinned cyclotomic formula.
def scale(P,a):
    return {i:a*c for i,c in P.items() if a*c}
def add(*Ps):
    P={}
    for A in Ps:
        for i,c in A.items():P[i]=P.get(i,0)+c
    return {i:c for i,c in P.items() if c}
def mul(P,Q):
    return add(*({i+j:c*d for i,c in P.items()} for j,d in Q.items()))
def remainder(P):
    Phi={8:1,7:1,5:-1,4:-1,3:-1,1:1,0:1}  # Phi_30
    while P and max(P)>=8:
        j=max(P);P=add(P,{i+j-8:-P[j]*c for i,c in Phi.items()})
    return P
w=remainder({0:1,6:1,24:1})
assert remainder(add(mul(w,w),scale(w,-1),{0:-1}))=={}
a=add({0:1},scale(w,2));b=add({0:3},scale(w,-2))
assert remainder(mul(a,b))=={0:-1} and add(a,b)=={0:4}

case=0
for mod in (2,3,4,8,9):
    for bits in product((False,True),repeat=6):
        E=[e for e,on in zip(edges,bits) if on]
        for mask in product((False,True),repeat=3):
            off={0}|{i+1 for i,on in enumerate(mask) if not on}
            sols=[(0,*y) for y in product(*(range(mod) if on else (0,) for on in mask))
                    if all((0,*y)[a]==(0,*y)[b] for a,b in E)]
            for j in (1,2,3):
                assert {y[j] for y in sols}==({0} if anchor_reaches(E,off,j) else set(range(mod)))
                # H_j maps onto P by the literal lift x-s*ell, s=x_j;
                # the lift leaves every selected equality unchanged.
                for x in sols:
                    lift=tuple((u-x[j])%mod for u in x)
                    assert lift[j]==0 and all(lift[a]==lift[b] for a,b in E)
                    assert tuple((u-lift[0])%mod for u in lift)==x
                case+=1

# w=(1+sqrt(5))/2 in the actual quadratic coefficient order, w^2=w+1.
class Quad:
    def __init__(self,m):
        self.m=m
        self.el=list(product(range(m),repeat=2))
        self.z=(0,0);self.o=(1,0)
    def cn(self,a):return (a%self.m,0)
    def add(self,x,y):return ((x[0]+y[0])%self.m,(x[1]+y[1])%self.m)
    def neg(self,x):return ((-x[0])%self.m,(-x[1])%self.m)
    def sub(self,x,y):return self.add(x,self.neg(y))
    def mul(self,x,y):
        a,b=x;c,d=y
        return ((a*c+b*d)%self.m,(a*d+b*c+b*d)%self.m)
    def inv(self,x):return next(y for y in self.el if self.mul(x,y)==self.o)
    def basis(self,i):return [self.o if j==i else self.z for j in range(6)]
    def total(self,x):
        r=self.z
        for y in x:r=self.add(r,y)
        return r
    def ell(self,tilt=False):
        a=(1%self.m,2%self.m);b=(3%self.m,(-2)%self.m)
        assert self.add(a,b)==self.cn(4) and self.mul(a,b)==self.cn(-1)
        return [self.cn(1+2*tilt),self.cn(1-2*tilt),self.o,self.o,self.neg(a),self.neg(b)]
    def rank(self,cols):
        if not cols:return 0
        A=[list(row) for row in zip(*cols)];r=0
        for j in range(len(cols)):
            k=next((k for k in range(r,len(A)) if A[k][j]!=self.z),None)
            if k is None:continue
            A[k],A[r]=A[r],A[k]; f=self.inv(A[r][j]);A[r]=[self.mul(f,c) for c in A[r]]
            for k in range(r+1,len(A)):
                f=A[k][j];A[k]=[self.sub(x,self.mul(f,y)) for x,y in zip(A[k],A[r])]
            r+=1
        return r
    def quotient(self,x,v):
        c=self.mul(x[0],self.inv(v[0]))
        return [self.sub(u,self.mul(c,w)) for u,w in zip(x[1:],v[1:])]

# Residue ranks over F4 and F9 using the actual quadratic coefficients.
rcase=0
for m in (2,3):
    R=Quad(m);v=R.ell()
    assert R.total(v)==R.z
    J=[R.quotient(R.basis(i),v) for i in range(6)]
    for i,j in product((1,2,3),repeat=2):
        if i==j:continue
        for t in (4,5):
            H=[k for k in range(6) if k!=j]
            M=[k for k in range(1,4) if k!=i]+[t]
            assert R.rank([J[k] for k in H])==5
            assert R.rank([J[k] for k in M])==3
            assert R.rank([J[k] for k in H if k in M])==2
            rcase+=1

R=Quad(4);v=R.ell(True)
assert R.total(v)==R.z
for i in range(6):assert R.mul(v[i],R.inv(v[i]))==R.o
for a,b in edges:
    d=R.sub(v[a],v[b])
    ideal={R.mul(c,d) for c in R.el}
    assert len(ideal)==(1 if (a,b) in ((0,1),(2,3)) else 4)
    assert (d[0]%2,d[1]%2)==(0,0)
for m in (2,4):
    R=Quad(m);v=R.ell(True)
    def H(x):return any(R.add(x[2],R.mul(u,v[2]))==R.z for u in R.el)
    outer=actual=0
    for z2,z3,t in product(R.el,repeat=3):
        x=[R.z,R.z,z2,z3,t,R.z]
        assert H(x)
        # Existence of a preimage on W_02 independent of the image-ideal shortcut.
        if any(R.add(x[0],R.mul(u,v[0]))==R.add(x[2],R.mul(u,v[2])) for u in R.el):
            outer+=1
        if z2==R.z:actual+=1
    assert (outer,actual)==((16,16) if m==2 else (1024,256))
print(f"PASS: {sum(marked.values())} actual grade/dual checks, {case} arbitrary support tests, {rcase} residue-rank contradictions, quadratic unit identities and hidden 2R mixed defect.")
