#!/usr/bin/env python3
"""BP exact ordered collar, actual-slot algebra, and finite mesh/rank controls."""
from fractions import Fraction as Q
from itertools import product, combinations

b=Q(1,48000)
mu=Q(9,10**13)/256000*(b/500)**2
s=mu/100
assert mu/4-Q(16,5)*s > mu/5
assert Q(3,2)*s<2*s
assert 5*s/4 < 12*b/25
print("exact BN collar/trim and independent AV half-net margins passed")

def terminal_cells(markers,lo,hi,tau):
    clips=[]
    for j in range(len(markers)+1):
        left=lo if j==0 else max(lo,markers[j-1]+tau)
        right=hi if j==len(markers) else min(hi,markers[j]-tau)
        if left<right:clips.append((j,left,right))
    return clips

mesh_cases=0
for k in range(2,7):
    for marks in combinations(tuple(Q(i) for i in range(-1,13)),k):
        for tau in (Q(3,4),Q(1),Q(5,4)):
            l,r=Q(0),Q(10)
            cs=terminal_cells(marks,l,r,tau)
            edges=sorted({l,r}|{q for t in marks for q in (t-tau,t+tau) if l<q<r})
            direct=sum((y-x for x,y in zip(edges,edges[1:])
                        if all(abs((x+y)/2-t)>tau for t in marks)),Q(0))
            assert direct==sum((y-x for _,x,y in cs),Q(0))
            if marks[0]<=l<=r<=marks[-1] and max(y-x for x,y in zip(marks,marks[1:]))<=2*tau:
                assert not cs
            mesh_cases+=1
print(f"{mesh_cases} exact finite terminal-collar clipping/cover controls passed")

def rank(rows, p=None):
    if not rows:return 0
    M=[list(map(Q,r)) if p is None else [x%p for x in r] for r in rows]
    lead=0
    for j in range(len(M[0])):
        k=next((k for k in range(lead,len(M)) if M[k][j]),None)
        if k is None:continue
        M[k],M[lead]=M[lead],M[k]
        factor=1/M[lead][j] if p is None else pow(M[lead][j],-1,p)
        M[lead]=[x*factor if p is None else x*factor%p for x in M[lead]]
        for k in range(lead+1,len(M)):
            z=M[k][j]
            M[k]=[x-z*y if p is None else (x-z*y)%p for x,y in zip(M[k],M[lead])]
        lead+=1
        if lead==len(M):break
    return lead

# Pure finite marked readout controls; matrices are not a common scalar frame.
# Three true terminal slab coordinates and two receiver cells bearing actual projections.
matrix_cases=0
for vals in product((-1,0,1),repeat=6):
    X=(vals[:3],vals[3:])
    for form in ((1,1,1),(1,2,3),(3,2,1),(1,0,2),(0,3,1)):
        tails=[]
        runs=[]
        diag=[]
        for i,k in enumerate(form):
            for r in range(2):
                if k>>r&1: tails.append(tuple(X[r][j] if j>=i else 0 for j in range(3)))
            diag.append(int(any(k>>r&1 and X[r][i] for r in range(2))))
        for r in range(2):
            ii=[i for i,k in enumerate(form) if k>>r&1]
            for i,k in zip(ii,ii[1:]+[3]):
                runs.append(tuple(X[r][j] if i<=j<k else 0 for j in range(3)))
        for p in (None,2,3,7):
            assert rank(tails,p)==rank(runs,p)
            assert rank(tails,p)>=sum(diag)
            if form==(1,1,1):
                assert rank(tails,p)==sum(1 for x in X[0] if x)
            matrix_cases+=1
# A concrete observer control showing why paired rows cannot be checked slabwise.
X=((1,1),(1,0))
z=(1,-1)
assert X[0][0]*z[0]+X[0][1]*z[1]==0 and X[1][1]*z[1]==0
assert X[0][0]*z[0]!=0 and X[0][1]*z[1]!=0
print(f"{matrix_cases} exact ordered tail/run and Cartesian rank controls passed")

R=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def sc(k,x):return tuple(k*a for a in x)
def dot(x):return sum(a*a for a in x)
def out(v):
    return tuple(tuple(sum(R[k][i]*v[k][j] for k in range(6))
                 for j in range(len(v[0]))) for i in range(3))
slot_cases=0
for p0,p1,r0,r1 in product(range(-2,3),repeat=4):
    # Four actual tags retaining different physical components, not renamed scores.
    p=(p0,p1,0,0)
    r=(p0,p1,r0,r1)
    zearly=(0,0,r1,-r0)
    z=add(zearly,r)
    zero=(0,)*4
    src=(sc(-3,p),add(r,sc(-1,p)),sc(6,p),zero,add(zearly,sc(-2,p)),sc(3,r))
    assert out(src)==(z,zero,sc(3,z))
    slot_cases+=1
for p,h in product((2,3,7),range(1,5)):
    m=p**h
    got={3*k%m for k in range(m)}
    assert len(got)==p**(h-(p==3))
print(f"{slot_cases} exact literal mixed strict inverses and 12 paid-depth controls passed")
