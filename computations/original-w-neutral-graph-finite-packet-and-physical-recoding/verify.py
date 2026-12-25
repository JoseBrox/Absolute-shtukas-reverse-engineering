from fractions import Fraction as F
from itertools import product
from math import isqrt,ceil

r=F(1,48000*4000)
guard=0
for d,theta_sign,esgn in product((r/64,r/127,r/400),(-1,0,1),(-1,0,1)):
    center=theta_sign*d/256
    eps=d/256
    theta=center+esgn*eps
    def cuts(u):
        return r/2-d-u,3*r/2+u,r/2+d+u,-r+u,r-u
    a,b,b0,f,e=cuts(theta)
    at,bt,b0t,ft,et=cuts(center)
    assert a<b0<b and at<b0t<bt
    assert max(f,ft)<-r/8<r/8<min(e,et)
    assert max(b0,b0t)<7*r/8<9*r/8<min(b,bt)
    assert all(abs(v-w)<=eps for v,w in zip(cuts(theta),cuts(center)))
    assert e < F(1,5) and et < F(1,5)
    guard+=1

def trans(m):return tuple(zip(*m))
def mm(a,b):return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in trans(b)) for row in a)
def ident(n):return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
def add(a,b):return tuple(tuple(x+y for x,y in zip(r,s)) for r,s in zip(a,b))
def rank(a):
    rows=[list(map(F,r)) for r in a]
    j=0
    for i in range(len(rows[0])):
        k=next((k for k in range(j,len(rows)) if rows[k][i]),None)
        if k is None:continue
        rows[k],rows[j]=rows[j],rows[k]
        for k in range(j+1,len(rows)):
            x=rows[k][i]/rows[j][i]
            rows[k]=[u-x*v for u,v in zip(rows[k],rows[j])]
        j+=1
    return j
def determinant(a):
    rows=[list(map(F,r)) for r in a]
    d=F(1)
    for i in range(len(rows)):
        k=next((k for k in range(i,len(rows)) if rows[k][i]),None)
        if k is None:return F(0)
        if k!=i: rows[k],rows[i]=rows[i],rows[k]; d=-d
        d*=rows[i][i]
        for k in range(i+1,len(rows)):
            x=rows[k][i]/rows[i][i]
            rows[k]=[u-x*v for u,v in zip(rows[k],rows[i])]
    return d

for k in range(5):
    rows=[]; j=1; l=6+2*k
    for count in (1,2,1,1)+(2,)*k:
        rows.append(tuple(1 if i==0 else -int(j<=i<j+count) for i in range(l)))
        j+=count
    assert j==l
    for app in (0,1):
        a=tuple(rows)+(((1,)+(0,)*(l-1),) if app else ())
        formula=2**3*3**(k+1)*(F(5+2*app,2)+F(k+1,3))
        assert determinant(add(ident(len(a)),mm(a,trans(a))))==formula

def score(a,s):
    if not a:return 0
    n=len(a)
    k=next((i for i in range(n) if a[i][i]),None)
    if k is None:
        ij=next(((i,j) for i in range(n) for j in range(i) if a[i][j]),None)
        if ij is None:return 0
        i,j=ij
        e=ident(n);e=tuple(tuple(v+(r==j and c==i) for c,v in enumerate(row)) for r,row in enumerate(e))
        a=mm(mm(trans(e),a),e);k=i
    inds=[i for i in range(n) if i!=k]
    pivot=a[k][k]
    rest=tuple(tuple(a[i][j]-a[i][k]*a[k][j]/pivot for j in inds) for i in inds)
    return int(pivot>0)+score(rest,s)
def graph(q, T, B):
    return tuple(tuple(q[row][i] for row in range(4))+
                 tuple((q[row][i] if row in B and i in T else 0) for row in range(4))
                 for i in (*T,3))
def tail(G,s):
    A=tuple(tuple(sum(g[i]*h[i] for i in range(4,8))-s*sum(g[i]*h[i] for i in range(4)) for h in G) for g in G)
    return score(A,s)
angular=0
for u,v in product(range(-2,3),repeat=2):
    q=((1,u,v,1),(0,1,1,v),(0,0,1,u),(0,0,0,1))
    for T,S,B,C in [((1,),(1,2),(0,),(0,1)),
                    ((1,2),(2,),(0,1),(1,)),
                    ((0,1),(1,),(0,),(0,1)),
                    ((0,2),(1,2),(1,),(0,1))]:
        G,H=graph(q,T,B),graph(q,S,C)
        dd=rank(G+H)
        e,d=dd-len(H),dd-len(G)
        assert e<=len(set(T)-set(S))+len(set(B)^set(C))
        assert d<=len(set(S)-set(T))+len(set(B)^set(C))
        for t in (F(0),F(1,4),F(1),F(6,5),F(3)):
            g,h=tail(G,t),tail(H,t)
            assert -d<=g-h<=e
            angular+=1

harmonic=0
for n,k in product((16,37,96),(1,2,3,7)):
    m=[isqrt(n//i) for i in range(1,n+1)]
    assert all(t*t*i<=n<(t+1)**2*i for i,t in enumerate(m,1))
    assert 0<sum(t*t for t in m)<=sum(F(n,i) for i in range(1,n+1))
    assert all(0<=k*ceil(F(i,k))-i<k for i in range(1,k*n+1))
    assert sum(F(1,k*ceil(F(i,k))) for i in range(n+1,k*n+1))<=sum(F(1,i) for i in range(n+1,k*n+1))
    harmonic+=1

print(f"EK OK: {guard} exact original mesh/endpoint checks and 10 primitive packet determinant checks.")
print(f"EK OK: {angular} graph positive-index checks; {harmonic} harmonic weight/count controls.")
print("Only algebraic controls: native cut comparisons are proved separately; no physical realization or spectrum evaluated.")
