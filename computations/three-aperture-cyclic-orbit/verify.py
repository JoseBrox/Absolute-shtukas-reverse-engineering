"""Exact controls for the three-aperture cyclic weighted Gram (Python standard library)."""
from itertools import product, permutations, combinations
from functools import reduce
from fractions import Fraction as F
from math import gcd

def determinant(A):
    if not A:return 1
    A=[list(row) for row in A]; n=len(A); z=1; sign=1
    for i in range(n-1):
        m=next((x for x in range(i,n) if A[x][i]),None)
        if m is None:return 0
        if m!=i:A[i],A[m]=A[m],A[i];sign=-sign
        a=A[i][i]
        for j in range(i+1,n):
            for k in range(i+1,n):
                A[j][k]=(A[j][k]*a-A[j][i]*A[i][k])/z
            A[j][i]=0
        z=a
    return sign*A[-1][-1]

def matrix(cols,T):
    return [[F(c[t]) for c in cols] for t in T]
def detcols(cols,T):
    return determinant(matrix(cols,T))

def gram(T,cos):
    return [[sum(z*F(c[i])*c[j] for c,z in cos) for j in T] for i in T]

bp=((1,2,0),(1,1,1),(1,0,3));bm=((1,0,0),(0,1,0),(0,0,1))
b=tuple(x for p in zip(bp,bm) for x in p); q=(2,7,7,2,2,7)
C={(r,i):tuple(a*z for a in b[r] for z in [(1,0),(0,1),(1,1),(1,q[r])][i])
    for r,i in product(range(6),range(4))}
R=((0,2,4),(1,2,4),(1,3,4),(1,3,5))
v,u,m,w=map(F,('2/3','5/6','101/120','17/20'))
leaves=((0,3),(0,2))
high=leaves+((0,2),(0,2),(1,2))
mid=leaves+((0,2),(1,2),(1,2))
low=leaves+((1,2),(1,2),(1,2))
tr=(F(2,3),F(1,12),F(1,12),F(1,6))
tl=(v,u-v,m-u,w-m,1-w)
lr=(F(5,6),F(1,12),F(1,12),F(5,6))
ll=(1-w+v,u-v,m-u,w-m,1-w+v)
delta=min(1-lr[0],1-(lr[0]+lr[1])*(1-(w-m)),w-u)
assert delta==F(1,60)
assert F(114,125)/F(13,5)>F(7,20)
assert (1+F(18,25)/(1-F(18,50)))/30 < F(1,12)
sectors=[]
def val(n,p):
    assert n != 0
    n=abs(int(n));v=0
    while n%p==0:v+=1;n//=p
    return v
for r,l in product(range(4),range(5)):
    ids=tuple((j,i) for j in R[r] for i in (high if j<2 else mid if j<4 else low)[l])
    cols=[C[i] for i in ids]
    dt=detcols(cols,range(6)); expected=detcols([b[i] for i in R[r]],range(3))**2
    if l==0:
        expected*=reduce(lambda x,y:x*y,(q[i] for i in R[r]),1)
    expected*=(-1)**sum((j,1) in ids for j in R[r])
    assert dt==expected
    lam=lr[r]*ll[l]+(delta if (r,l)==(0,0) else 0)
    sectors.append((tr[r]*tl[l],lam,ids,dt))
assert sum(t for t,_,_,_ in sectors)==1
for j in C:
    cap=sum(y for x,y,ids,d in sectors if j in ids)
    assert cap<=1
assert sum(y for x,y,ids,d in sectors if (4,0) in ids)==1 # 3+, left label 1
assert lr[0]*ll[0]==F(245,360) and sectors[0][1]==F(251,360)
# The conditional row allocations have their own original leaf marginals.
for j,i in C:
    dr=(F(2,3),F(1,3),F(3,4),F(1,4),F(5,6),F(1,6))[j]
    U=(w,m,u)[j//2]
    dl=(U,1-U,F(1,3),F(2,3))[i]
    assert sum(t for t,l,ids,dt in sectors if (j,i) in ids)==dr*dl
print('signed right determinants',tuple(int(detcols([b[i] for i in rr],range(3))) for rr in R))
print('same sector minor index totals',[(p,str(sum(x*val(d,p) for x,y,ids,d in sectors))) for p in (2,3,7)])
for p,n in ((2,F(7,6)),(3,F(1,3)),(7,F(5,6))):
    assert sum(x*val(d,p) for x,y,ids,d in sectors)==n
print('boosted upper sector capacity',str(sectors[0][1]),'gain ratio',str(sectors[0][1]/(lr[0]*ll[0])))

def partitions(xs):
    if not xs:yield ();return
    a,*rest=xs
    for pre in partitions(rest):
        yield ((a,),)+pre
        for i in range(len(pre)): yield pre[:i]+((a,)+pre[i],)+pre[i+1:]

def allocate(ids,U):
    for perm in permutations(ids):
        off=0; ret=[]
        for T in U:
            idsT=perm[off:off+len(T)];off+=len(T)
            if not detcols([C[i] for i in idsT],T):break
            ret.append(idsT)
        else:return ret
    raise AssertionError('no nonzero Laplace allocation')

# Three artificial deletions and nonfactorable positive prices; this is a finite
# matrix stress test, not a model of the Gaussian exact-count frequency law.
gate={(1,2),(2,3),(3,0)}
z={(r,i):F(2+r*r+i*r+i,1+(r+i)%3) for r,i in C}
eps=F(1,17); Z=sum(l for t,l,ids,dt in sectors)
Npart=Nblocks=Nminors=0
for U in partitions(list(range(6))):
    Npart+=1;Nblocks+=len(U)
    collected=[[]for T in U]
    for th,lam,ids,dt in sectors:
        A=allocate(ids,U)
        for t,(idx,T) in enumerate(zip(A,U)):
            use=[j for j in idx if j not in gate]; cols=[(C[j],z[j])for j in use]
            unit=[[int(k==j) for k in range(6)] for j in T]
            k=len(T)-len(use)
            P=next(P for P in combinations(unit,k) if detcols([c for c,w in cols]+list(P),T))
            cols+= [(p,eps/Z) for p in P]; sq=detcols([c for c,w in cols],T)**2
            g=gram(T,cols)
            assert determinant(g)==sq*reduce(lambda x,y:x*y,(w for c,w in cols),1)
            collected[t].append((th,lam,g))
            Nminors+=1
    for T,Ls in zip(U,collected):
        G=gram(T,[(C[j],z[j])for j in C if j not in gate]+[([int(k==j)for k in range(6)],eps)for j in T])
        diff=[[G[i][j]-sum(l*g[i][j] for a,l,g in Ls) for j in range(len(T))]for i in range(len(T))]
        # PSD by checking actual diagonal-padding remainder plus unused column weights;
        # cross-check numerically independent via every principal minor.
        for n in range(1,len(T)+1):
            for S in combinations(range(len(T)),n):
                assert determinant([[diff[i][j]for j in S]for i in S])>=0
        den=1440
        assert all((den*a).denominator==1 for a,l,g in Ls)
        assert determinant(G)**den >= reduce(lambda x,y:x*y,
            ( (determinant(g)*(l/a)**len(T))**int(den*a) for a,l,g in Ls),F(1))
assert Npart==203 and Nblocks==674 and Nminors==13480
print('all row partitions',Npart,'projected blocks',Nblocks,'selected minors',Nminors)
