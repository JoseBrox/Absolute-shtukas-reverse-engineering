from fractions import Fraction as F
from random import Random

r=F(1,48000*4000)
guard=0
for delta in (r/129,r/1000):
    for theta in (-delta/128,0,delta/128):
        last=None
        for k in range(1,8):
            m=2**k+1
            L=-r/2; R=r/2
            lv=[L+delta*F(i,4*(m-1)) for i in range(m)]
            rv=[L+delta+(r-delta)*F(i,m-1) for i in range(m)]
            assert lv[0]==L and rv[0]==L+delta and rv[-1]==R
            assert all(lv[i+1]-theta < rv[i]+theta for i in range(m-1))
            assert all(rv[i+1]-rv[i]==(r-delta)/2**k for i in range(m-1))
            if last:
                assert lv[::2]==last[0] and rv[::2]==last[1]
                assert [u+theta for u in rv[::2]]==[u+theta for u in last[1]]
            last=(lv,rv)
            guard+=1

def tr(a):return tuple(zip(*a))
def mm(a,b):return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in tr(b)) for r in a)
def ident(n):return tuple(tuple(F(i==j) for j in range(n)) for i in range(n))
def zmat(m,n):return tuple(tuple(F(0) for _ in range(n)) for _ in range(m))
def add(a,b):return tuple(tuple(x+y for x,y in zip(r,s)) for r,s in zip(a,b))
def sub(a,b):return tuple(tuple(x-y for x,y in zip(r,s)) for r,s in zip(a,b))
def det(a):
    rows=[list(map(F,r)) for r in a];s=F(1)
    for i in range(len(rows)):
        k=next((k for k in range(i,len(rows)) if rows[k][i]),None)
        if k is None:return F(0)
        if k!=i:rows[i],rows[k]=rows[k],rows[i];s=-s
        d=rows[i][i];s*=d
        for k in range(i+1,len(rows)):
            t=rows[k][i]/d
            rows[k]=[x-t*y for x,y in zip(rows[k],rows[i])]
    return s
def inv(a):
    n=len(a)
    A=[list(map(F,r))+list(s) for r,s in zip(a,ident(n))]
    for i in range(n):
        k=next(k for k in range(i,n) if A[k][i])
        A[k],A[i]=A[i],A[k];q=A[i][i];A[i]=[x/q for x in A[i]]
        for k in range(n):
            if k!=i:
                t=A[k][i];A[k]=[x-t*y for x,y in zip(A[k],A[i])]
    return tuple(tuple(r[n:]) for r in A)
def cols(a):return len(a[0]) if a else 0
def gram(a):return mm(tr(a),a)
def basis(a,n):
    b=[]
    for r in a:
        if det(gram(tr(b+[r]))):b.append(r)
    return tr(b) if b else zmat(n,0)
def proj(a):return mm(mm(a,inv(gram(a))),tr(a)) if cols(a) else zmat(len(a),len(a))
def trace(a):return sum(r[i] for i,r in enumerate(a))
def sq(a):return sum(x*x for r in a for x in r)
def pdi(n,J):return tuple(tuple(F(i==j and i in J) for j in range(n)) for i in range(n))

def psd(a):
    rows=[list(r) for r in a]
    while rows:
        if any(rows[i][i]<0 for i in range(len(rows))):return False
        j=next((i for i in range(len(rows)) if rows[i][i]),None)
        if j is None:return not any(x for r in rows for x in r)
        inds=[i for i in range(len(rows)) if i!=j]
        rows=[[rows[i][k]-rows[i][j]*rows[j][k]/rows[j][j] for k in inds] for i in inds]
    return True
def sm(c,a):return tuple(tuple(c*x for x in r) for r in a)

rng=Random(17017); tests=zero=small=prefixchecks=0
for t in range(112):
    n=6
    cols0=[tuple(F(rng.randint(-2,2)) for i in range(n)) for j in range(1+t%4)]
    if t%7==0:cols0=[ident(n)[0],ident(n)[3]]
    X=basis(cols0,n);q=cols(X);PX=proj(X)
    grids=[{0},{1,2},{3},{4,5}] if t%2 else [{0,1},{2,3},{4},{5}]
    ps=[pdi(n,I) for I in grids]
    pref=zmat(n,n); old=PX; Le=F(0);direct=F(0);gamma=F(1);a2=F(1); leading=[]
    for Pi in ps:
        Cold=mm(mm(PX,pref),PX)
        E=basis(tr(Cold),n)
        if cols(E):
            dt=det(mm(mm(tr(E),Cold),E))/det(gram(E))
            assert 0<dt<=1
            a2=min(a2,dt)
        Le+=trace(mm(Pi,sub(PX,old)))
        pref=add(pref,Pi); C=mm(mm(PX,pref),PX)
        support=proj(basis(tr(C),n))
        new=sub(PX,support);leading.append((C,support))
        W=basis(tr(sub(old,new)),n); d=cols(W)
        if d:
            Y=mm(Pi,W); pivot=det(gram(Y))/det(gram(W))
            assert 0<pivot<=1
            direct+=d-trace(mm(Pi,proj(W)))
            gamma*=pivot
        old=new
    pin=sum(sq(mm(mm(ps[i],PX),ps[j])) for i in range(len(ps)) for j in range(i))
    assert 4*pin==sum(sq(sub(mm(Pi,PX),mm(PX,Pi))) for Pi in ps)
    assert Le==direct and pin<=Le<=pin/a2
    assert (gamma==1)==(pin==0)
    for C,support in leading:
        assert psd(sub(C,sm(gamma,support)))
        prefixchecks+=1
    if Le<1:
        assert gamma>=1-Le
        small+=1
    zero+=int(pin==0);tests+=1

# Pure line in a single fixed coordinate algebra, merely verifying the finite formula.
x=(0,2,0,-1,0,3,0,1);N=len(x);mass=sum(v*v for v in x)
rat=[]
for k in range(4):
    d=N//2**k
    cells=[sum(v*v for v in x[i:i+d]) for i in range(0,N,d)]
    rat.append(F(next(z for z in cells if z),mass))
assert all(a>=b for a,b in zip(rat,rat[1:]))
assert rat[-1]==F(4,mass) and rat[1]<1

print(f"ER OK: {guard} exact original dyadic guards and {tests} projector/leakage identities on algebra controls.")
print(f"{zero} zero-pinch, {small} small-leakage, and {prefixchecks} leading visibility controls; line ratios verified.")
print("No finite control constructs a native physical model or evaluates a W endpoint metric.")
