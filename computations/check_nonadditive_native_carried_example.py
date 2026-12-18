"""Eight-state exact primitive graph test of a single non-additive carry."""
from fractions import Fraction as F
from itertools import product

states=list(product((-1,1),repeat=3))
n=len(states)
q=F(1,100)
delta=F(3,2)*q/(1-2*q)
cx=1+delta
cy=F(1,2)+delta


def row(i):
    return [int(j==i) for j in range(n)]


def flag(edge,graph=False,lift=False):
    vals=[]
    for i,b in enumerate(states):
        x,y,z=b
        t=cx*x+cy*b[edge]
        if lift:
            t+=b[3-edge]
        v=row(i)
        if graph and x==b[edge]==1:
            u=list(b)
            u[0]=u[edge]=-1
            j=states.index(tuple(u))
            v[j]+=1
        vals.append((t,v))
    return vals


def bit(k):
    return [(b[k],row(i)) for i,b in enumerate(states)]


def J(edge):
    return [(b[0]+b[edge],row(i)) for i,b in enumerate(states)]


def rank(cols):
    rows=[list(map(F,r)) for r in zip(*cols)]
    curr=0
    for j in range(len(cols)):
        p=next((i for i in range(curr,len(rows)) if rows[i][j]),None)
        if p is None:
            continue
        rows[curr],rows[p]=rows[p],rows[curr]
        for i in range(curr+1,len(rows)):
            m=rows[i][j]/rows[curr][j]
            if m:
                for k in range(j,len(cols)):
                    rows[i][k]-=m*rows[curr][k]
        curr+=1
        if curr==len(rows):
            break
    return curr


def cuts(A):
    ts=sorted({t for t,_ in A},reverse=True)
    return tuple((t-ts[i+1],[v for u,v in A if u>=t])
                 for i,t in enumerate(ts[:-1]))


def cov(A,B):
    out=F(0)
    for dx,a in cuts(A):
        for dy,b in cuts(B):
            out+=dx*dy*(F(len(a)+len(b)-rank(a+b),n)-F(len(a)*len(b),n*n))
    return out


def average(fn):
    return (1-q)*fn(False)+q*fn(True)


M=cx*cx+cy*cy
v=F(3,2)-M
Ccross=average(lambda g:cov(flag(1,g),flag(2,g)))
Lcross=average(lambda g:cov(flag(1,g),flag(2,g,lift=True)))
r=F(3,2)-Lcross
assert v>abs(r)
for e in (1,2):
    assert average(lambda g:cov(flag(e,g),bit(0)))==1
    assert average(lambda g:cov(flag(e,g),bit(e)))==F(1,2)
    assert average(lambda g:cov(flag(e,g),J(e)))==F(3,2)
    assert average(lambda g:cov(flag(e,g),bit(3-e)))==0
    assert average(lambda g:cov(flag(e,g),flag(e,g)))==M
    assert average(lambda g:cov(flag(e,g,lift=True),flag(e,g,lift=True)))==M+1
    assert average(lambda g:cov(flag(e,g),flag(e,g,lift=True)))==M
    assert average(lambda g:cov(bit(3-e),flag(e,g,lift=True)))==1
    assert average(lambda g:cov(flag(3-e,g),flag(e,g,lift=True)))==Lcross

cross=Ccross+r
defect=1-cross
assert cross==F(3821501,3841600)
assert defect==Lcross-Ccross-F(1,2)>0
print("core norm², fill variance:",M,v)
print("core pair and lifted comparisons:",Ccross,Lcross,"; cross filler",r)
print("exact total carried comparison and plain pair:",F(3,2),cross)
print("positive compared carry defect:",defect)
