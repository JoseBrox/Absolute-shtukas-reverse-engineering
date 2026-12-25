from fractions import Fraction as F
from itertools import product
from math import gcd

assert F(2,5)*F(41,100) < F(1,6)
assert F(39,100)*(F(9,20)-F(9,20)**3/6) > F(1,6)
assert F(398,1000)**2*F(44,7) < 1  # phi(0)>0.398 from pi<22/7
assert F(398,1000)*F(92,100) > F(36,100)
assert F(2,3)*F(4,10)*F(36,100)>F(9,100)
assert F(2,3)*F(4,10)*F(1,2)==F(2,15)
assert F(9,100)-F(23,60)/16>0
assert F(9,100)*5>F(23,60)*(1+F(1,128))
assert F(7,8)+F(23,60)<F(17,30)*3
assert F(2,15)*F(41,8)/F(17,30)==F(41,34)
assert F(41,34)<2-F(1,8192)
r0=F(1,192000000)
assert F(21,8)*r0<F(1,100) and F(9,20)+F(21,8)*r0<F(1,2)

def contains(L,S):
    return L[0]<=S[0]<=S[1]<=L[1]

checks=0
for n,t,th in ((n,t,th) for n in range(9,31) for t in range(1,(n+1)//2)
               for th in (-F(1,32768),F(0),F(1,32768))):
    om,lam,kap=F(1,9),F(1,256),F(1,16)  # all in units of r
    s=[i*om/n for i in range(n+1)]
    H=(-F(3,2)-th,F(3,2)+om+th)
    A=[(H[0]+x,F(3,2)+th+x) for x in s]
    Ts=[(-1+kap*x+th,1-kap*x-th) for x in s]
    T=(-lam/2+th,lam/2-th)
    C=(A[t][0],A[n-t][1])
    B=(C[0]-H[0],H[1]-C[1])
    assert B==(om*t/n,om*t/n) and 2*t<n
    assert contains(C,(-F(1,8),F(1,8)))
    assert contains(T,(-lam/4,lam/4))
    for i,(a,ti) in enumerate(zip(A,Ts)):
        assert contains(H,a) and contains(ti,T)
        assert contains(a,(-F(1,8),F(1,8)))
        assert contains(ti,(-F(13,16),-F(11,16)))
        assert contains(C,a)==(t<=i<=n-t)
        if i<n:
            o=(A[i+1][0],a[1])
            bridge=(Ts[i+1][0],ti[1])
            assert contains(a,o) and contains(A[i+1],o)
            assert contains(ti,bridge) and contains(bridge,Ts[i+1])
            assert Ts[i][0]<bridge[0]<bridge[1]==ti[1]
            assert Ts[i+1][1]<bridge[1]
    roster=A[:t]+[C]+A[n-t+1:]
    assert len(roster)==2*t+1
    assert all(x[0]<y[0]<x[1]<y[1] for x,y in zip(roster,roster[1:]))
    assert all(A[i][1]<C[1] for i in range(t))
    assert all(A[i][0]>C[0] for i in range(n-t+1,n+1))
    checks+=1

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def det(A):
    A=[list(map(F,r)) for r in A]
    ans=1
    for i in range(len(A)):
        p=A[i][i]
        assert p
        ans*=p
        for j in range(i+1,len(A)):
            q=A[j][i]/p
            for k in range(i+1,len(A)):
                A[j][k]-=q*A[i][k]
            A[j][i]=0
    return ans

detchecks=0
for s,b in product(range(1,7),range(5)):
    nc=4*s+2+b*(s+1)
    A=[]
    def row(*terms):
        q=[0]*nc
        for idx,c in terms:
            q[idx]=c
        A.append(q)
    row((0,1),(1,-1))
    for i in range(s):
        k=2+4*i
        row((k,1),(k+1,-1))
        row((0,1),(k,-1),(k+2,-1),(k+3,-1))
    for i in range(s+1):
        col=0 if i==0 else 2+4*(i-1)
        for j in range(b):
            row((col,1),(4*s+2+i*b+j,-1))
    assert len(A)==2*s+1+b*(s+1)
    gram=[[dot(r,t)+(i==j) for j,t in enumerate(A)] for i,r in enumerate(A)]
    a=F(b+3,2)
    assert det(gram)==2**((b+1)*(s+1))*(3*a+1)**s*a*(1+F(s,1)/(3*a+1))
    detchecks+=1

rows=0
for p,q,z,p0,w0 in product(range(-1,2),repeat=5):
    A,B,C,D,E,G=-3*p,z-q,6*p,p0,-z-2*p,w0+3*z
    assert (A+B+C+E,2*A+C+D,C+3*E+G)==(p-q,p0,w0)
    rows+=1

def kernel_images(a,b,m,n):
    g=gcd(b,m)
    mb=m//g
    out=set()
    for x in range(m):
        v=-a*x
        if v%g: continue
        y0=0 if mb==1 else (v//g)*pow(b//g,-1,mb)%mb
        out.update((x%n,(y0+i*mb)%n) for i in range(g))
    return out

def vp(x,p):
    k=0
    while x%p==0:
        k+=1
        x//=p
    return k

floors=0
for p,j,k,a,b in product((2,3,7),(1,2),(0,1),(0,1,2,3,7,9,14),(1,2,3,7,9,14)):
    low,high=p**j,p**(j+k)
    g=gcd(a,b)
    K0={(i*(b//g)%low,-i*(a//g)%low) for i in range(low)}
    K1=kernel_images(a,b,high,low)
    d=vp(g,p)
    assert K0<=K1 and len(K1)==len(K0)*p**(min(d,j+k)-min(d,k))
    X0={x for x,y in K0}
    X1={x for x,y in K1}
    assert X0<=X1 and len(X1)*len(K0)<=len(K1)*len(X0)
    floors+=1

print("original derivative/cube guards and exact nested moving-head tests:",checks)
print("literal DJ row checks:",rows,"; exact guarded pp determinants:",detchecks)
print("finite ambient-kernel carry and coordinate-contraction controls:",floors)
print("no replacement W stock or inherited real form is asserted")
