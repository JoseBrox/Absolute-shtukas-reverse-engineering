"""Exact rank-three order/schedule and entropy checks for the coherent triad cap."""
from fractions import Fraction as F
from itertools import product

a,b,j=(1,0,0),(0,1,0),(0,0,1)
def add(u,v):
    return tuple(x+y for x,y in zip(u,v))


def flag(sign,switched,g,w):
    high,low=(a,b) if sign==1 else (b,a)
    basis=(high,add(j,low) if switched else j,low)
    return tuple(zip((w,g,0),basis))


def rank(cols):
    A=[list(map(F,z)) for z in zip(*cols)]
    r=0
    for j in range(len(cols)):
        k=next((i for i in range(r,len(A)) if A[i][j]),None)
        if k is None:
            continue
        A[k],A[r]=A[r],A[k]
        for i in range(r+1,len(A)):
            v=A[i][j]/A[r][j]
            for h in range(j,len(cols)):
                A[i][h]-=v*A[r][h]
        r+=1
        if r==len(A):
            break
    return r


def cuts(flag):
    g=sorted({x for x,v in flag},reverse=True)
    return [(u-v,[row for t,row in flag if t>=u]) for u,v in zip(g,g[1:])]


def comp(A,B):
    # Unnormalized pair score product; centering cancels in comparisons.
    ma=min(s for s,v in A)
    mb=min(s for s,v in B)
    return sum(x*y*(len(u)+len(v)-rank(u+v)) for x,u in cuts(A) for y,v in cuts(B)) + \
       ma*sum(t for t,v in B) + mb*sum(t-ma for t,v in A)


w=F(4)
for g in (F(-3),F(0),F(2),w,F(5),F(7),F(10)):
    sig=[-1,1]
    for s,t in product((0,1),repeat=2):
        same=comp(flag(1,0,g,w),flag(1,0,g,w))-comp(flag(1,s,g,w),flag(1,t,g,w))
        assert same==(g*g if g>0 and s!=t else 0)
        op=comp(flag(1,0,g,w),flag(-1,0,g,w))-comp(flag(1,s,g,w),flag(-1,t,g,w))
        if g<=w:
            assert op==0
        elif s+t==0:
            assert op==0
        elif s+t==1:
            assert op==g*(g-w)
        else:
            assert op==g*g-w*w
    if g>w:
        values=[g*g*F((S==1)+(T==1),2)-g*(g-w)*F(S+T,2)+(g-w)**2*F(S*T,4)
                for S,T in product(range(3),repeat=2)]
        assert max(values)==(g+w)**2/4

def log_integer(n,N=24):
    x=F(n-1,n+1)
    s=2*sum((x**(2*k+1)/(2*k+1) for k in range(N)),F(0))
    return s,s+2*x**(2*N+1)/((2*N+1)*(1-x*x))

a,b=log_integer(2)
c,d=log_integer(3)
plo,phi=1-F(3,8)*d/a,1-F(3,8)*c/b
s6=F(2449489742,10**9)
assert s6*s6<6
cap=2*phi*phi/(3*(5+2*s6))
required=plo*(5*plo-2)
assert cap<F(1108149,10**8)<F(1143711,10**8)<required
print("Exact rank-order/schedule cases passed; third-edge cap vs required:",float(cap),float(required))
