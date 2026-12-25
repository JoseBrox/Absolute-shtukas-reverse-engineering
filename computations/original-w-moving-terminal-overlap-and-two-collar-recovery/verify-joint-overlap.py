"""Exact AP27EX companion checks, not a measured native W carrier."""
from fractions import Fraction as F
from itertools import product
from math import gcd

def det(M):
    A=[list(map(F,r)) for r in M];d=F(1);n=len(A)
    for i in range(n):
        k=next((k for k in range(i,n) if A[k][i]),None)
        if k is None:return F(0)
        if k!=i:A[i],A[k]=A[k],A[i];d=-d
        a=A[i][i];d*=a
        for k in range(i+1,n):
            q=A[k][i]/a
            for j in range(i+1,n):A[k][j]-=q*A[i][j]
            A[k][i]=0
    return d

matchecks=0
for s,b in product(range(1,7),range(3)):
    m=s-1;rows=[];out=[];n=0
    def var():
        global n
        n+=1;return n-1
    zs=[]
    for i in range(s):
        z=var();zs.append(z)
        for a in range(b+1):rows.append({z:1,var():-1})
    for k in range(m):
        us=[]
        for i in (k,k+1):
            u,up,v,w=(var() for t in range(4));us.append(u)
            rows.extend(({u:1,up:-1},{zs[i]:1,u:-1,v:-1,w:-1}))
        out.append({us[1]:1,us[0]:-1})
    rows+=out;d=len(rows)
    assert n==s*(b+2)+8*m and d==s*(b+1)+5*m
    L=[[int(i==j)+sum(a*rows[j].get(x,0) for x,a in rows[i].items())
        for j in range(d)] for i in range(d)]
    K=[[F(b+3,2)+F(73,253)*(int(i>0)+int(i<s-1)) if i==j else
        F(-4,253) if abs(i-j)==1 else F(0) for j in range(s)] for i in range(s)]
    assert det(L)==2**(s*(b+1))*253**m*det(K)
    assert det(L)<=3**(s*(b+1)+3*m)*5**(2*m)
    matchecks+=1

guards=0
for al,be in product(range(-3,4),repeat=2):
    # The true earlier intersection, never a signed difference of masks.
    O={x for x in range(-5,6) if al<x<=be}
    other={x for x in range(-5,6) if x<=al or x>be}
    assert not O&other and O|other==set(range(-5,6))
    if be<=al:assert O==set()
    guards+=1

def vp(x,p):
    x=abs(x);assert x
    a=0
    while x%p==0:x//=p;a+=1
    return a
def lg(x,p):
    k=vp(x,p);assert x==p**k
    return k
def minor(a,b):return a[0]*b[1]-a[1]*b[0]
def subindex(cols,p):
    a=0
    for i in range(len(cols)):
        for t in range(i+1,len(cols)):a=gcd(a,minor(cols[i],cols[t]))
    return vp(a,p)
def image(cols,N):
    x={(0,0)}
    for a,b in cols:
        order=N//gcd(N,gcd(a,b))
        x={((f+a*t)%N,(g+b*t)%N) for f,g in x for t in range(order)}
    return x
def addv(x,y,m):return tuple((a+b)%m for a,b in zip(x,y))

floorchecks=collarchecks=nonzero=0
for p,case,j,k in product((2,3),range(3),(1,2),range(3)):
    # Three interval heads on four coordinates, only an algebra control.
    a,d=p,1
    s0,s1,t1,t2=((p,p,p,p),(p,p*p,p,p),(p*p,p*p,p,p))[case]
    cols=[(-s0,0),(s1,-t1),(0,t2)]
    n=p**j;h=p**(j+k)
    fg=(gcd(a,s0),gcd(s1,t1),gcd(t2,d))
    floor=[p**max(0,j-vp(c,p)) for c in fg]
    cols_floor=[tuple(y*x for y in c) for x,c in zip(floor,cols)]
    H=max(j+k,subindex(cols_floor,p))+1;N=p**H
    C=image(cols,N);CD=image(cols_floor,N)
    cap={z for z in C if all(x%h==0 for x in z)}
    quot=lg(len(cap)//len(cap&CD),p)
    q=set()
    for x1 in range(h):
        u=(s1*x1)%h;v=(t1*x1)%h
        for x0 in range(h):
            if (s0*x0)%h==u:
                for x2 in range(h):
                    if (t2*x2)%h==v:q.add((a*x0%n,u%n,v%n,d*x2%n))
    inv=(s1*t2,s0*t2,s0*t1);g=gcd(*inv)
    x0,x1,x2=(x//g for x in inv)
    qord={(a*x0*l%n,s1*x1*l%n,t1*x1*l%n,d*x2*l%n) for l in range(n)}
    assert qord<=q
    test=lg(len(q)//len(qord),p)
    assert test==quot
    f=lambda dep:2*dep-lg(len(image(cols,p**dep)),p)
    assert test<=f(j+k)-f(k)
    nonzero+=int(test>0);floorchecks+=1
    if x1==1:
        # Use the actual compatible ordinary line as the synthetic common
        # source; it supplies precisely the whole central anchor image.
        M=qord
        assert {(u,v) for a0,u,v,a3 in q}=={(u,v) for a0,u,v,a3 in M}
        QB={x for x in q if x[1]==x[2]==0}
        MB={x for x in M if x[1]==x[2]==0}
        assert len(q)//len(M)==len(QB)//len(MB)
        assert test<=2*j-lg(len(MB),p)
        collarchecks+=1

assert matchecks==18 and guards==49 and floorchecks==36 and nonzero>0 and collarchecks>0
print(f"EX companion: {matchecks} exact signed incidence determinants and {guards} earlier support guards.")
print(f"{floorchecks} ambient floor/overlap-tail checks ({nonzero} strict algebra carries), {collarchecks} shared collar checks.")
print("No native index, conductor, or gluing sign measured.")
