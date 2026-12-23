#!/usr/bin/env python3
"""3-local ambient meet of the original compensated cyclic 0-to-b pair."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import factorial, prod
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

# Two genuine readings of the left crossed primitive axes. Each upper strip
# contributes two transverse axes of equal rank, not two physical word lists.
u=F(1,48000); v=F(2,3); a=(F(2,3),F(3,4),F(5,6))
A=(F(408,480),F(404,480),F(400,480)); g=A[0]-A[2]
L=40*u/(31+36*u); K=16*u/(31+36*u)
V0=(v,)*3; V1=(v+L,v-24*u/(31+36*u),v-K)
vs=sorted(set(V0+V1))
left=[(vs[0]-g,universe,universe),(2-vs[-1]-g,set(),set())]
for x,y in zip(vs,vs[1:]):
    left.append((y-x,*({j+1 for j,t0 in enumerate(V) if t0>=y} for V in (V0,V1))))
for x,y in zip(A[:0:-1],A[1::-1]):
    mask={j+1 for j,t0 in enumerate(A) if t0>=y}
    left.extend(((y-x,mask,mask),(y-x,universe-mask,universe-mask)))
a1,a2,a3=a
right=((a1,0,0),(a2-a1,1,1),(u,2,1),(a3-a2-u,2,2),(1-a3,3,3))
assert sum(x[0] for x in left)==2 and sum(x[0] for x in right)==1

def common(k,j,P,Q):
    if k==j and k in (0,3):
        C=B(k,set())
        return C,tuple((int(q[nm]==3 and int(nm[0]) in P),
                       int(q[nm]==3 and int(nm[0]) in Q)) for nm in tri[k])
    i0,j0=(int(x in P) for x in (1,3))
    i1,j1=(int(x in Q) for x in (1,3))
    marks=((i0,j0),(i1,j1))
    assert marks[0]==marks[1] or marks in (((0,0),(1,0)),((1,1),(1,0)))
    c=e1 if (0,1) in marks else b3
    r0,r1=1+max(i0,j0),1+max(i1,j1)
    s0,s1=i0*j0,i1*j1
    if k==j:
        return Matrix.hstack(e2 if k==2 else b2,t,c),((0,0),(r0,r1),(s0,s1))
    assert (k,j)==(2,1)
    return Matrix.hstack(e2,b2,c),((0,r1),(r0,0),(s0,s1))

bucket={}
joint=defaultdict(F)
for (w,k,j),(z,P,Q) in product(right,left):
    S,T=floor(B(k,P),9),floor(B(j,Q),9)
    C,axes=common(k,j,P,Q); assert vp(C.det())==0
    for U,exps in zip((S,T),zip(*axes)):
        assert floor(C*diag(*(3**i for i in exps)),9)==U
    for ab in axes: joint[ab]+=w*z/6
    key=(tuple(S),tuple(T))
    if key in bucket:
        old=bucket[key]
        assert Counter(old[3])==Counter(axes)
        bucket[key]=(S,T,old[2]+w*z/2,axes)
    else:
        bucket[key]=(S,T,w*z/2,axes)
assert sum(joint.values())==1
blocks=list(bucket.values())
print('3-local HNF-pair types:',len(blocks))
print('joint one-slot clock:',dict(sorted(joint.items())))

def tensor(mats): return kronecker_product(*mats) if len(mats)>1 else mats[0]
def freeze(axes):
    return tuple(sorted(sum(x) for x in zip(*axes)))

# Compute raw product lattice HNFs and then ordinary meets via scaled duals.
# For comparison, fresh intersection meets the separately floor-enlarged raw
# lattices. It agrees here by the proved ambient pair chart, not by formal exactness.
ordchecks=freshchecks=0
dist={(0,0):F(1)}
for N in (1,2,3):
    upd=defaultdict(F)
    for (x,y),vw in dist.items():
        for (i,j),w in joint.items(): upd[x+i,y+j]+=vw*w
    dist=upd
    cap_exact=[sum(z*min(h,max(i,j)) for (i,j),z in dist.items()) for h in range(1,2*N+1)]
    actual_cap=[F(0)]*(2*N)
    choices=list(combinations_with_replacement(range(len(blocks)),N))
    if N==3: choices=[choices[i*(len(choices)-1)//11] for i in range(12)]
    for indices in choices:
        atoms=[blocks[i] for i in indices]
        multiplicity=factorial(N)//prod(factorial(k) for k in Counter(indices).values())
        w=multiplicity*prod(m[2] for m in atoms)
        S,T=floor(tensor([a[0] for a in atoms]),3**(2*N)),floor(tensor([a[1] for a in atoms]),3**(2*N))
        K0=intersection(S,T,3**(2*N))
        exps=sd(K0)
        expected=tuple(sorted(max(freeze(x)) for x in product(*(a[3] for a in atoms))))
        assert exps==expected
        ordchecks+=1
        for h in range(1,2*N+1):
            ordinary_then_reduced=floor(K0,3**h)
            fresh_meet=intersection(floor(S,3**h),floor(T,3**h),3**h)
            assert ordinary_then_reduced==fresh_meet
            actual_cap[h-1]+=w*sum(min(h,k) for k in exps)/3**N
            freshchecks+=1
    if N<=2: assert actual_cap==cap_exact
    print('N=',N,'normalized ordinary caps at depths 1,...,2N:',cap_exact)
print(ordchecks,'ordinary product meets;',freshchecks,'direct fresh/ordinary HNF comparisons')

# Abstract same-own/same-relative collision (already simultaneously ambient diagonal).
S=diag(1,3,9); U=diag(1,9,3); V=diag(3,1,9)
assert sd(S)==sd(U)==sd(V)==(0,1,2)
assert sd(9*S.inv()*U)==sd(9*S.inv()*V)==(1,2,3)
assert sd(intersection(S,U,9))==(0,2,2) and sd(intersection(S,V,9))==(1,1,2)
print('abstract same-marginals/same-relative depth-1 caps 2 and 3')

# Nearby original u=-b to +b: on a real stable H12 piece the two singly paid
# marks cross, giving a native fresh-vs-ordinary gap. Not a 0-to-b atom.
cmin=v-16*u/(31+36*u); cmax=v+16*u/(31-36*u)
assert v-40*u/(31-36*u)<cmin<cmax<v+40*u/(31+36*u)
assert a1<a2-u
S,T=floor(B(1,{3}),9),floor(B(1,{1}),9)
K0=intersection(S,T,9)
actual,fresh=floor(K0,3),intersection(floor(S,3),floor(T,3),3)
assert vp(actual.det())==2 and vp(fresh.det())==1
print('nearby native -b-to-b stable H12 01-to-10: ordinary/fresh cap 2/1 at depth 1')
