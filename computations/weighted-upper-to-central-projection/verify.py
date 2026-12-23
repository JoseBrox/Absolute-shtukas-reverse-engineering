from fractions import Fraction as Q
from itertools import permutations
from math import floor

def det(cols):
    n=len(cols)
    if n==0:return 1
    return sum((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
               *prod(cols[j][p[j]] for j in range(n)) for p in permutations(range(n)))
def prod(ls):
    a=1
    for b in ls:a*=b
    return a
def tensor(a,b):return tuple(x*y for x in a for y in b)
def ind3(cols,H):
    mod=3**H
    C=[[n%mod for n in r] for r in zip(*cols)]
    ell=0
    for depth in range(H):
        while C:
            h=next(((i,j) for i,r in enumerate(C) for j,v in enumerate(r) if v%3),None)
            if h is None:break
            i,j=h;C[i],C[0]=C[0],C[i]
            if j:
                for r in C:r[0],r[j]=r[j],r[0]
            z=pow(C[0][0],-1,mod)
            C=[[(u-r[0]*z*v)%mod for u,v in zip(r[1:],C[0][1:])] for r in C[1:]]
            ell+=depth
        if not C:return ell
        C=[[x//3 for x in r] for r in C];mod//=3
    return ell+H*len(C)

E=tuple(tuple(int(i==j) for i in range(4)) for j in range(4))
F1=E;F2=E[::-1]
def config(k,T,A,V,x,y):
    level=(A+y,V-x,-V+x,-A-y)
    F3=((1,0,k,1),(0,1,1,0),E[2],E[0])
    for F,G in ((F1,F2),(F1,F3),(F2,F3)):
        for r in range(5):assert abs(det(F[:r]+G[:4-r]))==1
    hs=[]; B=[]
    for col,phys,offset in (((1,0),F1,A),((0,1),F2,-A),((1,1),F3,-V),((1,3),F1,V)):
        for v,s in zip(phys,level):
            B.append(tensor(col,v));hs.append(T*(s+offset))
    strict=[B[i] for i in (0,1,2,4,8,12,13,14)]
    assert abs(det(strict))==27
    return B,hs
def rational_rank(cols):
    A=[list(map(Q,row)) for row in zip(*cols)]; k=0
    for j in range(len(cols)):
        i=next((i for i in range(k,len(A)) if A[i][j]),None)
        if i is None:continue
        A[i],A[k]=A[k],A[i]
        u=1/A[k][j]
        for i in range(k+1,len(A)):
            s=A[i][j]*u
            if s: A[i][j:]=[(x-s*y) for x,y in zip(A[i][j:],A[k][j:])]
        k+=1
    return k
def rank_integral(B,heights):
    old=[];v=0;tot=Q(0)
    for j in sorted(range(len(B)),key=lambda j:-heights[j]):
        t=rational_rank(old+[B[j]])
        if t>v:tot+=heights[j];old.append(B[j]);v=t
    assert v==8
    return tot
def phase_integral(T,A,V,x,y,trace=False):
    B0,H=config(0,T,A,V,x,y);B1,_=config(1,T,A,V,x,y)
    assert rank_integral(B0,H)==rank_integral(B1,H)
    bd=sorted({Q(0),Q(1),*((-h)%1 for h in H)})
    gap=0
    for lo,hi in zip(bd,bd[1:]):
        z=(lo+hi)/2
        vals=[floor(h+z) for h in H];scale=max(vals);depth=scale-min(vals)+10
        def ix(B):return ind3([tuple(3**(scale-v)*c for c in col) for v,col in zip(vals,B)],depth)
        i0,i1=ix(B0),ix(B1);d=i0-i1;gap+=(hi-lo)*d
        if trace: print(lo,hi,i0,i1)
    return gap
A=Q(1);V=Q(1,2)
g=phase_integral(8,A,V,Q(3,32),Q(1,64),True)
assert g==Q(1,8)
k=0
for T in (6,8,12,16,24,64):
    for y in (Q(1,1000),Q(1,100),Q(1,64),Q(1,32),Q(1,16)):
        g=phase_integral(T,A,V,2*y,y)
        assert g==max(0,min(T*y,1-3*T*y))
        k+=1
area=Q(1,2)*Q(1,4)**2 + (Q(1,3)-Q(1,4))*Q(1,8)
assert area==Q(1,24)
print(k,'hinge phase integrals; strict original index 3 and identical generic score volume')
print('leading smooth rank-mixture multiplier =',area)
