#!/usr/bin/env python3
"""AP27AB finite literal graph and rational variational checks, no Gaussian simulation."""
from fractions import Fraction as Q
from itertools import product
from statistics import NormalDist

R=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
qs=(2,3,7,2,3,7)
n=18
E=tuple(tuple(int(i==j) for i in range(n)) for j in range(n))
def graph(k):
    z=list(E[k])
    if k>=9:
        z[17-k]+=1
        if k>=13: z[10]+=2
        if k==15: z[12]+=1
    return tuple(z)
G=tuple(graph(k) for k in range(n))
def tensor(a,b): return tuple(x*y for x in a for y in b)
def strict(cols,thr):
    for r,col in zip(range(6),cols):
        t=thr[r//2]
        if r%2==0:
            for k in range(t): yield r,tensor(col,E[k])
        else:
            for k in range(t,n): yield r,tensor(col,(E if r==5 else G)[k])
def det(cols):
    A=[list(a) for a in zip(*cols)]; d=1; sign=1
    for k in range(len(A)-1):
        lead=next((i for i in range(k,len(A)) if A[i][k]),None)
        if lead is None:return 0
        if lead!=k: A[k],A[lead]=A[lead],A[k]; sign=-sign
        for i in range(k+1,len(A)):
            for j in range(k+1,len(A)):
                z=A[i][j]*A[k][k]-A[i][k]*A[k][j]
                assert z%d==0; A[i][j]=z//d
            A[i][k]=0
        d=A[k][k]
    return sign*A[-1][-1]
def rank(cols,p):
    A=[[x%p for x in a] for a in zip(*cols)]; k=0
    for j in range(len(cols)):
        i=next((i for i in range(k,len(A)) if A[i][j]),None)
        if i is None:continue
        A[i],A[k]=A[k],A[i]
        u=pow(A[k][j],-1,p)
        for i in range(k+1,len(A)):
            s=A[i][j]*u%p
            if s: A[i][j:]=[(x-s*y)%p for x,y in zip(A[i][j:],A[k][j:])]
        k+=1
    return k
def val(d):
    j=0; d=abs(d); assert d
    while d%3==0: j+=1; d//=3
    return j
checks=0; spill=0
for a,t,bits in product(((9,12,16),(10,13,16)),((10,12,15),(11,13,15)),
                         ((0,0),(1,0),(0,1),(1,1))):
    A=tuple(c for _,c in strict(R,a))
    Bs=tuple((r,c) for r,c in strict(R,t))
    d=(1,3**bits[0],1,1,3**bits[1],1)
    full=tuple(c+(0,)*(3*n) for c in A)+tuple(c+tuple(d[r]*x for x in c) for r,c in Bs)
    # This first pivot can genuinely fail to contain the earlier component of the e2 source at 3.
    rb=rank(A,3)
    spill+=any(rank(A+(c,),3)>rb for r,c in Bs)
    assert val(det(full))==(a[2]-a[0])+(t[2]-t[0])+bits[0]*(n-t[0])+bits[1]*t[2]
    checks+=1
assert spill>0
print(checks,'literal two-pivot finite determinant cases;',spill,'have noncontained earlier spill')

# Rational Bregman identity for scores in true opposite intervals.
law=((-3,Q(1,10)),(-1,Q(1,5)),(0,Q(2,5)),(1,Q(1,5)),(3,Q(1,10)))
def g(t):return sum(w*abs(z+t) for z,w in law)
def sign(t):return 1 if t>0 else -1
for t,tp in product((Q(1,3),Q(4,3),Q(10,3)),repeat=2):
    central=sum(w*sign(z+tp) for z,w in law)
    actual=sum(w*(z+t)*sign(z+tp) for z,w in law)
    assert actual==g(tp)+(t-tp)*central
    assert g(t)-actual>=0
# Rational loose bounds used analytically for positive κ difference on actual 0→b pair.
b=Q(1,48000); L=40*b/(31+36*b)
phi_min=Q(7,8)/Q(13,5); phi_max=Q(2,5)
right_squared_deriv=(phi_min-Q(2,5)*phi_max)/2
left_abs_squared_deriv=5*L/18
assert L>Q(5,4)*b and L<Q(3,10**5)
assert right_squared_deriv/2-left_abs_squared_deriv/Q(2,5)>Q(1,25)
# Exact coefficient comparisons after denominators and inverse-ellipsoid weights.
for v in (Q(2,3),Q(2,3)+L,Q(2,3)-Q(2,5)*L):
    assert (2+3*v)/6-(2+v)**2/12==(2*v-v*v)/12>0
for d in (Q(1,3),Q(5,6)): assert d-d*d>0
print('9 exact opposite-score identities; strict rational coefficient-sign and gap bounds.')
p=NormalDist(); f=lambda v:p.pdf(p.inv_cdf(v))
for L0 in (0,float(L)):
    v1=2/3+L0; v3=2/3-.4*L0
    kr=((f(2/3)*(2+3*v1)+f(5/6)*(2+3*v3))/6)**.5
    kl=(((1/3)*f(v1)+(5/6)*f(v3))/6)**.5
    print('illustrative Gaussian κ:',kr,kl,kr+kl)
