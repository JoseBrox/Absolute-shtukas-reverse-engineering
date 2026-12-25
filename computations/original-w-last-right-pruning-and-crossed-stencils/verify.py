from fractions import Fraction as F
from itertools import product
from random import Random

kappa=F(1,16)
assert F(199,500)*(1-F(1,8)+F(1,128)-F(1,3072))>F(7,20)
u=F(23,25)
assert F(2,5)*(u-u**3/6+u**5/40)<F(1,3)
v=F(81,200)
assert F(2,5)/(1+v+v*v/2)<F(7,25)
assert 2*kappa*F(7,25)==F(7,20)/10

geometry=0
for n,t,theta in ((n,t,th) for n in range(9,27)
                  for t in range(1,(n+1)//2)
                  for th in (-F(1,65536),F(0),F(1,65536))):
    om=F(1,9)
    ss=[om*i/n for i in range(n+1)]
    a=[-F(3,2)+z-theta for z in ss]
    b=[ F(3,2)+z+theta for z in ss]
    f=[-1+kappa*z+theta for z in ss]
    e=[ 1-kappa*z-theta for z in ss]
    aC,bC=a[t],b[n-t]
    first=n-t+1
    assert aC<a[n]<bC<b[n]
    G=a[n]-a[first]
    assert G==om*(t-1)/n and b[n]-bC==om*t/n
    for i in range(first,n):
        assert aC<a[i]<a[n]<bC<b[i]<b[n]
        assert f[i]<f[n]<e[n]<e[i]
        assert (f[n]-f[i])+(e[i]-e[n])==2*kappa*(a[n]-a[i])
        assert a[n]-a[i]<=G
        geometry+=1
    if t==1:
        assert G==0 and first==n

def proj(x,I):
    return tuple(x[i] for i in I)

def add(x,y,q):
    return tuple((a+b)%q for a,b in zip(x,y))

def neg(x,q):
    return tuple(-a%q for a in x)

def span(vectors,q):
    result={(0,)*6}
    for v in vectors:
        terms=[tuple(a*c%q for a in v) for c in range(q)]
        result={add(x,y,q) for x,y in product(result,terms)}
    return result

def keys(x,R,q):
    return min(add(x,y,q) for y in R)

D=(0,)
Gs=((1,2),(2,))
Zs=((3,),(3,4))
BR=(3,4,5)
G=(1,2)
rng=Random(613765)
joint=individual=floors=strict=absorbed=0
for p,h,seed in product((2,3,7),(1,2),range(12)):
    if p==7 and h==2:
        continue
    q=p**h
    draw=lambda: tuple(rng.randrange(q) for _ in range(6))
    v=(0,)+draw()[1:]
    low=span([v,draw()],q)
    mid=span([v,draw()],q)
    mid={add(x,y,q) for x,y in product(low,mid)}
    hi=span([draw()],q)
    hi={add(x,y,q) for x,y in product(mid,hi)}
    S={x for x in low if x[0]==0}
    N={proj(x,BR) for x in S}
    common_G={proj(x,G) for x in S}
    invisible={proj(x,G) for x in S if not any(proj(x,BR))}
    tests=[]
    for T,g,z in zip((hi,mid),Gs,Zs):
        corridor=D+z
        small={x for x in low if not any(proj(x,corridor))}
        large={x for x in T if not any(proj(x,corridor))}
        R0={proj(x,g) for x in small}
        R={proj(x,g) for x in large}
        A={proj(x,g) for x in S}
        FZ={proj(x,z) for x in S}
        J={(proj(x,g),proj(x,z)) for x in S}
        assert len(J)==len(FZ)*len(R0) and R0<=R&A
        allowed={proj(x,z) for x in T if not any(proj(x,D+g))}
        good={proj(x,BR) for x in S if proj(x,z) in allowed}
        assert good=={proj(x,BR) for x in S if proj(x,g) in R}
        assert len(N)==len(good)*(len(A)//len(R&A))
        assert len(R&A)*len(small)<=len(large)*len(R0)
        assert len(large)*len(low)<=len(T)*len(small)
        assert len(R)*len(small)<=len(large)*len(R0)
        if len(R&A)>len(R0):
            absorbed+=1
        tests.append((g,z,R,allowed))
        individual+=1
    C={}
    for x in S:
        b=proj(x,BR)
        qclass=tuple(keys(proj(x,g),R,q) for g,z,R,_ in tests)
        assert C.setdefault(b,qclass)==qclass
    fine={b for b,c in C.items() if not any(v for tup in c for v in tup)}
    true={proj(x,BR) for x in S if all(proj(x,z) in allowed for _,z,_,allowed in tests)}
    assert fine==true
    classes=set(C.values())
    assert len(N)==len(fine)*len(classes)
    assert len(classes)*len(invisible)<=len(common_G)
    if len(classes)>1:
        strict+=1
    for j in range(1,h+1):
        m=p**j
        old={tuple(u%m for u in b) for b in N}
        passed={tuple(u%m for u in b) for b in fine}
        floor={C[b] for b in N if not any(u%m for u in b)}
        assert len(old)*len(floor)==len(passed)*len(classes)
        floors+=1
    joint+=1

print("original right-strip/collar guards:",geometry,"; certified Gaussian density comparison")
print("joint residual controls:",joint,"; single-pair credits:",individual,"; ambient floors:",floors)
print("strict joint controls:",strict,"; absorbed degree controls:",absorbed)
print("finite controls only; no native W obstruction sign measured")
