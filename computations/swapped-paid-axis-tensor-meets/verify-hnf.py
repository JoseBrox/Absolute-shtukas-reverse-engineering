#!/usr/bin/env python3
"""3-local ordinary meet of the original cyclic negative-to-positive middle pair."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import factorial, prod
from functools import lru_cache
from sympy import Matrix, ZZ, diag, eye, kronecker_product
from sympy.matrices.normalforms import hermite_normal_form as hnf, smith_normal_form

names=('1+','1-','2+','2-','3+','3-')
q=dict(zip(names,(2,3,7,2,3,7)))
r=dict(zip(names,((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))))
tri=(('1+','2+','3+'),('1-','2+','3+'),('1-','2-','3+'),('1-','2-','3-'))
universe={1,2,3}
masks=[{i+1 for i,t in enumerate(bits) if t} for bits in product((False,True),repeat=3)]
e1,e2,e3=[eye(3)[:,i] for i in range(3)]
b2,b3=Matrix(r['2+']),Matrix(r['3+'])
t=b2-e2
def integer(A):
    assert all(x.q==1 for x in A)
    return A.applyfunc(int)
def B(k,mask):
    return Matrix.hstack(*(Matrix(r[nm])*(q[nm] if int(nm[0]) in mask else 1)
                           for nm in tri[k]))
def vp(a):
    a=abs(int(a)); assert a
    v=0
    while a%3==0:
        a//=3; v+=1
    return v
def sd(A):
    D=smith_normal_form(integer(A),domain=ZZ)
    return tuple(vp(D[i,i]) for i in range(A.rows))
def floor(A,d):
    return hnf(Matrix.hstack(A,d*eye(A.rows)))
def intersection(S,T,d):
    # The ordinary meet by scaled dual sums, not the simultaneous chart.
    R=hnf(Matrix.hstack(integer(d*S.inv().T),integer(d*T.inv().T)))
    return hnf(integer(d*R.inv().T))

# The right atlas is obtained from the literal original sources, with a genuine
# terminal spill on the first two right rows. Finite graph-model ranks here are
# separate from the exact Gaussian quantile weights in the product replay.
n=12; I=eye(n); e=[I[:,j] for j in range(n)]
rg={j:e[j]+e[n-1-j] for j in range(6,n)}
rg[11]+=e[7] # genuine earlier band spill, alongside the reflection part
def col(nm,x,mask):
    c=q[nm] if int(nm[0]) in mask else 1
    return Matrix.vstack(*(c*a*x for a in r[nm]))
t1,t3=6,11
assert rg[t3]!=e[t3]
A0=I.copy(); A2=I.copy()
for j in range(t1,n): A0[:,j]=rg[j]
for j in range(t1,t3): A2[:,j]=rg[j]
R=diag(A0.inv(),A0.inv(),A2.inv()); assert R.det()==1
graph_checks=0
for t2,mask in product((8,9),masks):
    leaves=(e[:t1],[rg[j] for j in range(t1,n)],
            e[:t2],[rg[j] for j in range(t2,n)],e[:t3],e[t3:])
    matrix=Matrix.hstack(*(col(nm,x,mask) for nm,bb in zip(names,leaves) for x in bb))
    atoms=[0]*t1+[1]*(t2-t1)+[2]*(t3-t2)+[3]*(n-t3)
    expected=Matrix.hstack(*(col(nm,e[j],mask) for j,k in enumerate(atoms) for nm in tri[k]))
    assert hnf(integer(R*matrix))==hnf(expected)
    graph_checks+=1
print(graph_checks,'literal original right graph Hermite comparisons, nonzero common terminal spill')


# Prescribed left primitive atoms: only these seven pair-1/3 bit types occur.
d=F(1,48000); v=F(2,3); a1,a2,a3=F(2,3),F(3,4),F(5,6)
AL=(F(408,480),F(404,480),F(400,480)); g=AL[0]-AL[2]
Lm=40*d/(31-36*d); Km=16*d/(31-36*d)
Lp=40*d/(31+36*d); Kp=16*d/(31+36*d)
assert v-Lm<v-Kp<v+Km<v+Lp
V0=(v-Lm,v+24*d/(31-36*d),v+Km)
V1=(v+Lp,v-24*d/(31+36*d),v-Kp)
vs=sorted(set(V0+V1))
left=[(vs[0]-g,universe,universe),(2-vs[-1]-g,set(),set())]
for x,y in zip(vs,vs[1:]):
    left.append((y-x,*({j+1 for j,t0 in enumerate(V) if t0>=y} for V in (V0,V1))))
for x,y in zip(AL[:0:-1],AL[1::-1]):
    mask={j+1 for j,t0 in enumerate(AL) if t0>=y}
    left.extend(((y-x,mask,mask),(y-x,universe-mask,universe-mask)))
rights=((a1,0,0),(a2-d-a1,1,1),(2*d,2,1),(a3-a2-d,2,2),(1-a3,3,3))
assert sum(x[0] for x in left)==2 and sum(x[0] for x in rights)==1
bitweights=defaultdict(F)
for w,P,Q in left:
    bitweights[(tuple(int(j in P) for j in (1,3)),tuple(int(j in Q) for j in (1,3)))]+=w
assert bitweights=={((1,1),(1,1)):v-Lm-g, ((0,1),(1,1)):Lm-Kp,
    ((0,1),(1,0)):Km+Kp, ((0,0),(1,0)):Lp-Km,
    ((0,0),(0,0)):2-v-Lp-g, ((1,0),(1,0)):g, ((0,1),(0,1)):g}

E=diag(1,9); T=Matrix([[1,0],[3,9]])
def common(k,j,P,Q):
    # Source-constrained chart; a twisted 2-plane is the last two axes.
    if k==j and k in (0,3):
        C=B(k,set())
        return C,tuple((int(q[nm]==3 and int(nm[0]) in P),
                       int(q[nm]==3 and int(nm[0]) in Q)) for nm in tri[k]),False
    i0,j0=(int(x in P) for x in (1,3))
    i1,j1=(int(x in Q) for x in (1,3))
    bits=((i0,j0),(i1,j1))
    if bits==((0,1),(1,0)):
        if k==j:
            C=Matrix.hstack(e2 if k==2 else b2,e1,e3)
            return C,((0,0),),True
        assert (k,j)==(2,1)
        return Matrix.hstack(e1+F(3,2)*e2,e2,e2-2*e3),((0,0),(0,2),(2,0)),False
    assert (0,1) not in bits or (1,0) not in bits
    c=e1 if (0,1) in bits else b3
    r0,r1=1+max(i0,j0),1+max(i1,j1)
    s0,s1=i0*j0,i1*j1
    if k==j:
        return Matrix.hstack(e2 if k==2 else b2,t,c),((0,0),(r0,r1),(s0,s1)),False
    assert (k,j)==(2,1)
    return Matrix.hstack(e2,b2,c),((0,r1),(r0,0),(s0,s1)),False

bucket={}
scalar=defaultdict(F); twist=F(0); weighted_atoms=0
for (w,k,j),(z,P,Q) in product(rights,left):
    S0,T0=floor(B(k,P),9),floor(B(j,Q),9)
    C,axes,tw=common(k,j,P,Q); assert C.det().q%3 and vp(C.det().p)==0
    for U,exps,V in zip((S0,T0),zip(*axes),(E,T)):
        U0=diag(*(3**i for i in exps))
        if tw: U0=diag(U0,V)
        # Clear the 3-unit denominator before taking the integer Hermite form.
        assert floor(integer(2*C*U0),9)==U
    for pair in axes: scalar[pair]+=w*z/6
    if tw: twist+=w*z/3
    key=(tuple(S0),tuple(T0))
    if key in bucket:
        old=bucket[key]
        assert Counter(old[3])==Counter(axes) and old[4]==tw
        bucket[key]=(S0,T0,old[2]+w*z/2,axes,tw)
    else:
        bucket[key]=(S0,T0,w*z/2,axes,tw)
    weighted_atoms+=1
assert sum(scalar.values())+twist==1
assert twist==(a3-a1-2*d)*(Km+Kp)/3
for i in (0,1):
    assert sum(ab[i]*w for ab,w in scalar.items())+twist==F(5,27)
blocks=list(bucket.values())
print('physical weighted atoms',weighted_atoms,'3-local HNF-pair types',len(blocks))
print('scalar axis probabilities:',dict(sorted(scalar.items())))
print('twisted 2-plane rank probability:',twist)

def tensor(mats): return kronecker_product(*mats) if len(mats)>1 else mats[0]
@lru_cache(None)
def boolean(k,A,B,meet):
    # T row, S column, ordinary basis, not a fresh modular solve.
    H=Matrix(2**k,2**k,lambda t0,s:
        3**(int(t0).bit_count()+int(s).bit_count()+(max if meet else min)(
            A,B+k-2*int(s).bit_count())) if int(t0)&int(s)==int(t0) else 0)
    if k:
        U,V=boolean(k-1,A,B+1,meet),boolean(k-1,A+1,B,meet)
        assert H==Matrix.vstack(Matrix.hstack(U,V),Matrix.hstack(0*V,3*V))
    return H
def local_smith_bounded(H, bound):
    # All actual exponents are at most bound by the two own conductor floors.
    # Work one level deeper. Pivot at minimum valuation; the unit part of the
    # pivot is inverted, and the p-power divides every entry in the remaining
    # block. The row/column operations are invertible modulo p**(bound+1).
    D=3**(bound+1)
    n=H.rows
    C=[[int(H[i,j])%D for j in range(n)] for i in range(n)]
    vals=[]
    for a in range(n):
        d,i,j=min((vp(C[i][j]),i,j) for i in range(a,n)
                                   for j in range(a,n) if C[i][j])
        assert d<=bound
        if i!=a: C[i],C[a]=C[a],C[i]
        if j!=a:
            for row in C: row[j],row[a]=row[a],row[j]
        p0=3**d
        u=pow(C[a][a]//p0,-1,D)
        row=C[a]
        for j in range(a,n): row[j]=row[j]*u%D
        for i in range(a+1,n):
            q0=C[i][a]//p0
            assert C[i][a]%p0==0
            for j in range(a,n): C[i][j]=(C[i][j]-q0*row[j])%D
        vals.append(d)
    return tuple(vals)

@lru_cache(None)
def signed(k,A,B,meet):
    H=boolean(k,A,B,meet)
    out=local_smith_bounded(H,2*k+max(A,B))
    if k<=3: assert out==sd(H)
    return out

# Independent product lattice check via scaled dual for meet, ordinary sum by HNF.
# At small N this checks every actual unordered product type. The three-slot selection
# includes distinct and repeated types, while the full ambient caps are obtained from
# the independently verified conditional twisted/scalar product law.
ordchecks=rawchecks=0
dist={(0,0,0):F(1)}
for N in (1,2,3):
    upd=defaultdict(F)
    for (k,A,B),m in dist.items():
        upd[k+1,A,B]+=m*twist
        for (i,j),w in scalar.items(): upd[k,A+i,B+j]+=m*w
    dist=upd
    assert sum(dist.values())==1
    meet_caps=[sum(w*sum(min(h,i) for i in signed(k,A,B,True))/2**k
                  for (k,A,B),w in dist.items())
               for h in range(1,2*N+1)]
    fresh_caps=[sum(w*(sum(min(h,A+2*s.bit_count())+min(h,B+2*s.bit_count())
                              for s in range(2**k))
                      -sum(min(h,i) for i in signed(k,A,B,False)))/2**k
                    for (k,A,B),w in dist.items())
                for h in range(1,2*N+1)]
    assert all(f<=m for f,m in zip(fresh_caps,meet_caps))
    assert meet_caps[0]==1-scalar[0,0]**N
    assert fresh_caps[0]==1-(scalar[0,0]+twist/2)**N
    direct=[F(0)]*(2*N); direct_fresh=[F(0)]*(2*N)
    D=3**(2*N)
    choices=list(combinations_with_replacement(range(len(blocks)),N))
    if N==3: choices=[choices[i*(len(choices)-1)//11] for i in range(12)]
    for indices in choices:
        atoms=[blocks[i] for i in indices]
        multiplicity=factorial(N)//prod(factorial(k) for k in Counter(indices).values())
        w=multiplicity*prod(m[2] for m in atoms)
        S,T0=floor(tensor([a[0] for a in atoms]),D),floor(tensor([a[1] for a in atoms]),D)
        ordinary_meet=intersection(S,T0,D)
        ordinary_sum=hnf(Matrix.hstack(S,T0))
        values=[[],[]]
        for modes in product(*(a[3]+('tw',) if a[4] else a[3] for a in atoms)):
            k=sum(m=='tw' for m in modes); axes=[m for m in modes if m!='tw']
            A=sum(x for x,y in axes); B0=sum(y for x,y in axes)
            values[0].extend(signed(k,A,B0,True)); values[1].extend(signed(k,A,B0,False))
        true_meet,true_sum=sd(ordinary_meet),sd(ordinary_sum)
        assert tuple(sorted(values[0]))==true_meet and tuple(sorted(values[1]))==true_sum
        ordchecks+=1
        for h in range(1,2*N+1):
            # Fresh intersection is the meet of enlarged images inside the full ambient.
            fresh=intersection(floor(S,3**h),floor(T0,3**h),3**h)
            reduced=floor(ordinary_meet,3**h)
            assert all(x.q==1 for x in fresh.inv()*reduced)
            fresh_cap=vp(fresh.det())
            expected_fresh=sum(min(h,q) for q in sd(S)+sd(T0))-sum(min(h,q) for q in true_sum)
            assert fresh_cap==expected_fresh
            direct[h-1]+=w*vp(reduced.det())/3**N
            direct_fresh[h-1]+=w*fresh_cap/3**N
            rawchecks+=1
    if N<=2:
        assert direct==meet_caps and direct_fresh==fresh_caps
    print('N',N,'true ordinary ambient caps:',meet_caps)
    print('N',N,'fresh intersection caps:',fresh_caps)
print(ordchecks,'direct ordinary product meet/sum pairs;',rawchecks,'specific fresh-reduction comparisons')

# Repeated and mixed scales on the actual stable-middle swapped two-plane.
for k in range(1,7):
    own=tuple(sorted(2*s.bit_count() for s in range(2**k)))
    ms,ss=signed(k,0,0,True),signed(k,0,0,False)
    ceils=(k+1)//2
    assert min(ms)==ceils
    data=[sum(min(h,i) for i in ms) for h in range(1,2*k+1)]
    fresh=[2*sum(min(h,i) for i in own)-sum(min(h,i) for i in ss) for h in range(1,2*k+1)]
    assert all(x==h*2**k and xf<x for h,(x,xf) in enumerate(zip(data[:ceils],fresh),1))
    print('Repeated twist k',k,'ordinary Smith multiplicities',sorted(Counter(ms).items()),
          'ordinary caps',data,'fresh caps',fresh)
    for A,B0 in ((0,1),(1,0),(0,2),(1,2),(3,3)):
        raw=signed(k,A,B0,True)
        assert min(raw)==max(A,B0,(A+B0+k+1)//2)
