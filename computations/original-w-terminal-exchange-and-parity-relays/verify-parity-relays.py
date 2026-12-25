"""Exact EU companion controls. Algebra controls are not native W matrices."""
from fractions import Fraction as F
from itertools import product
from random import Random
from math import gcd

D = F(1, 48000); r = D/4000
guards = 0
for delta in (r/65, r/128, r/1024):
    for theta in (-delta/128, F(0), delta/128):
        a0, t0 = F(1,3), F(2,3)-D/2 # certified gap/level lower margins
        cuts = (a0-4*r-theta,a0-delta-theta,a0+theta,a0+4*r+theta,
                t0-r+theta,t0+r-theta)
        assert 0<cuts[0] and all(x<y for x,y in zip(cuts,cuts[1:]))
        assert a0-2*delta < cuts[1] < cuts[2] < a0+2*delta
        guards+=1
for x,y in product(range(2),repeat=2):
    X,Y=x,x^y
    assert (X,X^Y)==(x,y) and (X,Y,X^Y)==(x,x^y,y)
def rz(v): x,y=v;return (x-y,-y)
assert [rz(v) for v in [(1,0),(0,1),(1,1)]]==[(1,0),(-1,-1),(0,-1)]

def eye(n):return [[int(i==j) for j in range(n)] for i in range(n)]
def mm(a,b):return [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]
def mv(a,v,m):return tuple(sum(x*y for x,y in zip(row,v))%m for row in a)
def image(mat,src,m):return {mv(mat,x,m) for x in src}
def log3(n):
    k=0
    while n%3==0:n//=3;k+=1
    assert n==1;return k
def defect(a,b,t):return log3(len(a)*len(b)//len(t))
def dd(c,k,m):
    L,O,R=c
    joint=image([L,R],k,m)
    return ({x for x,y in joint},{y for x,y in joint},joint)

rng=Random(270325)
n=6
counts=[0,0,0]
for trial in range(144):
    d=[rng.choice((-1,1)) for _ in range(n)]
    Dg=[[d[i]*int(i==j) for j in range(n)] for i in range(n)]
    U=eye(n)
    for i in range(n):
        for j in range(i+1,n):
            U[i][j]=rng.choice((-3,-2,-1,0,1,2,3))
    V=eye(n)
    for i in reversed(range(n)):
        for j in range(i+1,n):V[i][j]=-sum(U[i][k]*V[k][j] for k in range(i+1,j+1))
    g=mm(mm(U,Dg),V); assert mm(g,g)==eye(n)
    c=[row[4:] for row in g[:3]]; f=[row[4:] for row in g[4:]]
    da=c[1]; div=gcd(*da)
    for m in (3,9):
        j=log3(m); allv=list(product(range(m),repeat=2))
        def add(a,b):return (a+b)%m
        even=[]; relay=[]; J=[]
        for i in range(3):
            even.append(tuple((x+d[i]*y)*pow(2,-1,m)%m for x,y in zip(c[i],mm([c[i]],f)[0])))
            relay.append(tuple(sum(g[i][k]*g[k][l] for k in range(i+1,4))%m for l in range(4,6)))
            assert tuple((2*e+d[i]*b)%m for e,b in zip(even[i],relay[i]))==(0,0)
            Ji={x[0] for x in image([even[i]],allv,m)}
            assert Ji=={x[0] for x in image([relay[i]],allv,m)};J.append(Ji)
        rep=[{x:min((x+y)%m for y in Ji) for x in range(m)} for Ji in J]
        cv={x:mv(c,x,m) for x in allv}
        def bar(x):return tuple(rep[i][v] for i,v in enumerate(cv[x]))
        for x in allv:
            bx=bar(x); bfx=bar(mv(f,x,m))
            assert all(bfx[i]==rep[i][-d[i]*bx[i]%m] for i in range(3))
        K=[x for x in allv if cv[x][1]==0]
        Ks=[x for x in allv if cv[x][1] in J[1]]
        a,b,v=dd(c,K,m); d0=defect(a,b,v)
        v0={(bar(x)[0],bar(x)[2]) for x in K}
        dv0=defect({l for l,r0 in v0},{r0 for l,r0 in v0},v0)
        ex=log3(len(a&J[0])*len(b&J[2])//len({(l,r0) for l,r0 in v if l in J[0] and r0 in J[2]}))
        assert d0-dv0==ex
        v1={(bar(x)[0],bar(x)[2]) for x in Ks}
        dbar=defect({l for l,r0 in v1},{r0 for l,r0 in v1},v1)
        C={z[1] for z in cv.values()}; t=log3(len(C&J[1]))
        assert t==log3(len(Ks)//len(K))
        assert dbar-t<=d0<=dbar+t+log3(len(J[0])*len(J[2]))
        parts=0
        for sign in (-1,1):
            vp={(bar(x)[0],bar(x)[2]) for x in Ks if mv(f,x,m)==tuple(sign*x0%m for x0 in x)}
            parts+=defect({l for l,r0 in vp},{r0 for l,r0 in vp},vp)
        assert parts==dbar
        Ko=list(dict.fromkeys([(da[1]//div*k%m,-da[0]//div*k%m) for k in range(m)] if div else allv))
        ao,bo,vo=dd(c,Ko,m)
        ord_den={(l,r0) for l,r0 in v if l in ao and r0 in bo}
        dor=defect(ao,bo,ord_den)
        fc=(j if div else 0)-log3(len(C))
        assert 0<=d0-dor<=fc
        assert dor>=dbar-t-fc>=dbar-(j if div else 0)
        counts[0]+=1; counts[1]+=int(d0>dor); counts[2]+=int(dbar>0)

assert counts[0]==288 and counts[1]>0 and counts[2]>0
print(f"EU companion: {guards} exact original band guards, four physical letters, and signed zero-arm checks.")
print(f"{counts[0]} finite-length identities at 3 and 9; {counts[1]} fresh excess and {counts[2]} positive parity algebra controls.")
print("No native parity value or whole-source gluing sign is measured.")
