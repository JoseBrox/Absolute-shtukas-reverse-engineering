#!/usr/bin/env python3
"""AP27W: exact compensated native fixture and unchanged coefficient capacities."""
from fractions import Fraction as Q
from itertools import product, permutations

B=Q(1,48000); A=tuple(Q(i,480) for i in (408,404,400))
V0=Q(2,3); R0=(Q(2,3),Q(3,4),Q(5,6)); Qs=(2,3,7,2,3,7)
RIGHT=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
TRIPLES=((0,2,4),(1,2,4),(1,3,4),(1,3,5))
P=(2,3,7)
RATE=(Q(11,18),Q(10,9),Q(11,18))
EPS=(Q(11,108),Q(5,27),Q(11,108))
assert Q(8,7)*256*B<Q(1,120)
assert Q(17,240)<Q(9,10)*(Q(1,12)-2*B)
assert (Q(5,6)+B)*Q(17,20)<Q(5,7)

def det(cols):
    n=len(cols)
    s=0
    for p in permutations(range(n)):
        d=1
        for j,k in enumerate(p): d*=cols[j][k]
        s+=d*(-1)**sum(p[j]>p[k] for j in range(n) for k in range(j+1,n))
    return s

def trans(m): return tuple(zip(*m))
def solve(a):
    x,u,z=(i-j for i,j in zip(a,R0))
    M=((a[0],1-a[1],0),(1-a[0],0,a[2]),(0,a[1],1-a[2]))
    rhs=(-Q(2,3)*(x-u),Q(8,3)*(x-z),-Q(2,3)*(u-z))
    cols=trans(M)
    d=det(cols)
    assert d==-(a[0]*a[1]*a[2]+(1-a[0])*(1-a[1])*(1-a[2]))
    assert -d>Q(1,8)
    h=tuple(det(cols[:j]+(rhs,)+cols[j+1:])/d for j in range(3))
    assert tuple(sum(M[i][j]*h[j] for j in range(3)) for i in range(3))==rhs
    assert max(map(abs,h))<=128*B
    return tuple(V0+t for t in h)

def tensor(x,y): return tuple(u*v for u in x for v in y)
def vp(n,p):
    n=abs(n); assert n
    ans=0
    while n%p==0: n//=p; ans+=1
    return ans
def gram(cols,weights):
    n=len(cols[0])
    return tuple(tuple(sum(w*c[i]*c[j] for c,w in zip(cols,weights)) for j in range(n)) for i in range(n))

C=tuple(tensor(r,l) for r,q in zip(RIGHT,Qs)
                      for l in ((1,0),(0,1),(1,1),(1,q)))
values=[]
total=0
for d in product((-B,Q(0),B),repeat=3):
    a=tuple(i+j for i,j in zip(R0,d))
    v=solve(a)
    right_width=(a[0],a[1]-a[0],a[2]-a[1],1-a[2])
    cuts=sorted(set((Q(0),*v,*A,Q(1))))
    marginal=[Q(0)]*24
    pp=[Q(0)]*3
    gc=[[Q(0) for _ in range(6)] for i in range(6)]
    z=tuple(Q(1+((k+4)*(k+13))%29,k+2) for k in range(24))
    for D,rw in zip(TRIPLES,right_width):
        for lo,hi in zip(cuts,cuts[1:]):
            if hi<=lo: continue
            t=(lo+hi)/2
            active=tuple(4*r+i for r in D for i in
                         ((0,3) if t<v[r//2] else (0,2) if t<A[r//2] else (1,2)))
            theta=rw*(hi-lo)
            cols=tuple(C[k] for k in active)
            sg=det(cols)
            assert sg!=0
            for k in active: marginal[k]+=theta
            for i,p in enumerate(P): pp[i]+=vp(sg,p)*theta
            W=gram(cols,tuple(z[k] for k in active))
            for i,j in product(range(6),repeat=2): gc[i][j]+=Q(7,5)*theta*W[i][j]
            total+=1
    rr=tuple(t for x in a for t in (x,1-x))
    expected=tuple(rr[r]*t for r in range(6) for t in (A[r//2],1-A[r//2],1-v[r//2],v[r//2]))
    assert tuple(marginal)==expected and sum(marginal)==6
    assert tuple(pp)==RATE
    spend=tuple(Q(7,5)*t for t in marginal)
    assert all(0<=u<=1 for u in spend)
    G=gram(C,z)
    R=gram(C,tuple((1-u)*price for u,price in zip(spend,z)))
    assert all(G[i][j]-gc[i][j]==R[i][j] for i,j in product(range(6),repeat=2))
    eta2=(a[2]-a[0])*(max(v[0],v[2])+A[0]-A[2])/6
    assert 0<eta2<EPS[1]/2
    values.append((a,v,eta2,tuple(marginal)))

# Check nonfactorized N=2 original prices against two distinct readings.
prices=tuple(Q(1+(i*j+3*i+j)%31,2+i+j) for i,j in product(range(24),repeat=2))
assert prices[0]*prices[25]!=prices[1]*prices[24]
tcols=tuple(tensor(x,y) for x,y in product(C,repeat=2))
G2=gram(tcols,prices)
for a,v,eta2,marginal in (values[0],values[-1]):
    capacities=tuple(Q(49,25)*r*s for r,s in product(marginal,repeat=2))
    assert all(0<=s<=1 for s in capacities)
    W=gram(tcols,tuple(p*s for p,s in zip(prices,capacities)))
    residual=gram(tcols,tuple(p*(1-s) for p,s in zip(prices,capacities)))
    assert all(G2[i][j]-W[i][j]==residual[i][j] for i,j in product(range(36),repeat=2))
v_base=next(q for q in values if q[0]==R0)
v_outer=next(q for q in values if q[0]==(R0[0],R0[1],R0[2]+B))
assert v_outer[2]>v_base[2]
print(f'{len(values)} rational readings; {total} signed six-column sectors; {24*len(values)} original capacity and incidence checks; exact ordinary determinant rates {RATE}')
print(f'{len(values)} exact one-slot Gram residual identities; 2 nonfactorized two-slot Gram residual identities')
print('fixed means but 3-depth-two mass moves on the original terminal-only pair:',v_base[2], '->', v_outer[2])
