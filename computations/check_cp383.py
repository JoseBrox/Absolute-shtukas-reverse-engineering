"""Independent exact controls for the three scoped CP383 proofs."""
from fractions import Fraction as Q
from itertools import product, combinations

def check_arc(P):
    g=[P[i+1]-P[i] for i in range(4)]+[1+P[0]-P[4]]
    lower=sum(min(P[j]-P[i],1-P[j]+P[i])**2 for i,j in combinations(range(5),2))
    H=sum(max(0,2*g[i]-1)+max(0,2*(g[i]+g[(i+1)%5])-1) for i in range(5))
    actual=[]
    for i,gi in enumerate(g):
        if not gi:
            continue
        lift=[x+(j<=i) for j,x in enumerate(P)]
        a=sum((y-x)**2 for x,y in combinations(lift,2))-lower
        assert a==3-2*(g[(i-1)%5]+3*g[i]+g[(i+1)%5])+H
        actual.append(a)
    out=min(actual)
    assert 0<=out<=1
    assert (out==1)==all(g0==Q(1,5) for g0 in g)
    assert (out==0)==(max(g)>=Q(1,2))
for n in (5,8,12,16,20):
    for k in combinations(range(n+3),4):
        check_arc([Q(0)]+[Q(x-i,n) for i,x in enumerate(k)])

def I(k,h,embedded):
    return ({3*(k+i)+7*a for i,a in product(range(7),range(h)) if 3*(k+i)+7*a<7*h}
            if embedded else set(range(3*k,7*h)))
for h in range(1,9):
    for embedded in (True,False):
        tagged=I(8,h,embedded)-I(10,h,embedded)
        dst=I(10,h,embedded)-I(12,h,embedded)
        blind={v for v in tagged if v+6 not in dst}
        exp=({4:{24,27},5:{31,34},6:{38,41}} if embedded
             else {4:{24,25,26,27},5:{29}})
        assert blind==exp.get(h,set())
        assert all(v>=7*h for v in exp.get(h+1,set()))
words=dict(zip("abcdef",(3,5,6,9,10,12)))
masks={tuple(k for k,w in words.items() if all(a<0 or ((w>>(3-i))&1)==a
                  for i,a in enumerate(l))) for l in product((-1,0,1),repeat=4)
       if l!=(-1,)*4}
assert tuple('c') in masks
assert set().union(*(set(x) for x in masks if 'd' in x))==set('abdef')

# Exact real-quadratic arithmetic and ideal-squarefree controls.
def add(x,y): return x[0]+y[0],x[1]+y[1]
def mul(x,y): return x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def sc(k,x): return k*x[0],k*x[1]
def cj(x): return x[0],-x[1]
def norm(x): return abs(x[0]**2-2*x[1]**2)
def sign(x):
    a,b=x
    if b<0: return -sign(sc(-1,x))
    if a>=0: return int(a+b>0)
    if b==0: return -1
    z=2*b*b-a*a
    return (z>0)-(z<0)
def cmp(x,y): return sign(add(x,sc(-1,y)))
def div_pi(x,sgn):
    a,b=mul(x,(3,-sgn))
    return (a//7,b//7) if a%7==b%7==0 else None
def prime_factors(n):
    p=2
    while p*p<=n:
        if n%p==0:
            e=0
            while n%p==0: n//=p;e+=1
            yield p,e
        p=3 if p==2 else p+2
    if n>1: yield n,1
for upper,us in enumerate((((624,441),(494,349),(23342,16505)),
                            ((50,35),(12730,9001),(50348,35601)))):
    for k,u in enumerate(us):
        b=add(u,(1,0)); c=add(sc(2,u),(1,0))
        assert u[0]%2==0 and u[1]%2==1
        assert cmp(cj(u),(Q(1,2) if upper else Q(1,4),0))>0
        assert cmp(cj(u),(Q(2,3) if upper else Q(1,2),0))<0
        assert div_pi(add(u,(-1,0)),-1) is not None
        a=u
        for _ in range(k):
            a=div_pi(a,1)
            assert a is not None
        if k:
            assert div_pi(a,1) is None
        else:
            assert div_pi(add(u,(-1,0)),1) is not None
        for z in (u,b,c):
            for p,f in prime_factors(norm(z)):
                if p in (2,7):
                    continue
                if p%8 not in (1,7):
                    assert f==2
                else:
                    # Explicit lift of both split roots; no square is allowed.
                    roots=[r for r in range(p) if (r*r-2)%p==0]
                    for r in roots:
                        rr=r+p*((-(r*r-2)//p)*pow(2*r,-1,p)%p)
                        assert (z[0]+z[1]*rr)%(p*p)
        v=u; t=cj(u)
        H=sc(2,mul(v,b)); C=cj(c)
        Y=mul(cj(b),sc(2,t)) if upper else cj(b)
        xt=[c,sc(2,mul(u,b)),mul(u,c),b]
        assert all(cmp(H,z)>=0 for z in xt)
        assert all(cmp(C,cj(z))>0 for z in xt[1:])
        assert all(cmp(Y,cj(z))>=0 for z in xt[1:])
        cap=Q(2*norm(mul(u,mul(b,c)))**2,7 if k==2 else 1)
        # exp(2[max - h_y]) equals H^3 Y² C / exp(2 Rclip).
        ratio=sc(1/cap,mul(mul(H,mul(H,H)),mul(mul(Y,Y),C)))
        assert cmp(ratio,(14 if upper else Q(224,3),0))<0
print("CP383 exact arc loads, physical cut clocks, and real quadratic strip controls passed.")
