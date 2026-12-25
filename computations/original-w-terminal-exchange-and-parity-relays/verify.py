from itertools import product
from random import Random

def mat(rows):return tuple(tuple(a for a in row) for row in rows)
def eye(n):return mat([[(i==j) for j in range(n)] for i in range(n)])
def zero(n,k):return mat([[0]*k for _ in range(n)])
def add(A,B):return mat([[a+b for a,b in zip(u,v)] for u,v in zip(A,B)])
def mul(A,B):return mat([[sum(a*b for a,b in zip(u,v)) for v in zip(*B)] for u in A])
def scale(A,k):return mat([[a*k for a in u] for u in A])
def block(A,B,C,D):return tuple(a+b for a,b in zip(A,B))+tuple(c+d for c,d in zip(C,D))
def reduce(A,m):return mat([[a%m for a in u] for u in A])
def app(A,v,m):return tuple(sum(a*b for a,b in zip(u,v))%m for u in A)
def sub(A,B):return add(A,scale(B,-1))
def inv_upper(A):
    N=sub(A,eye(len(A)));out=eye(len(A));power=eye(len(A))
    for k in range(1,len(A)):
        power=mul(power,scale(N,-1));out=add(out,power)
    assert mul(out,A)==eye(len(A))
    return out

n=4; rng=Random(27)
def stack(y):
    # The leading three coordinates in each fibre are the original
    # left, overlap, right head; the last is a genuine corridor.
    return tuple(y[i+j] for i in (0,n) for j in (0,1,1,2,1))
def hg(y):return tuple(y[i+j] for i in (0,n) for j in (0,1,2))
def image(A,V,m,M=lambda y:y):
    return {M(app(A,x,m)) for x in V}
def random_upper():
    return mat([[int(i==j) if j<=i else rng.randint(-3,3) for j in range(n)] for i in range(n)])
def stack_w(A):
    return tuple(A[i+j] for i in (0,n) for j in (0,1,1,2,1))
def reduce_full(V,m):
    return tuple(tuple(b%m for b in a) for a in V)
def ranks(A,V,m):
    return len(image(A,V,m)),len(image(A,V,m,stack))
n0=n1=n2=n3=eq=neq=0
for h,trial in product((1,2,3),range(26)):
    m=3**h
    V=tuple(product(range(m), repeat=2))
    U=random_upper()
    B=mat([[rng.randint(-5,5)] for _ in range(n)])
    if trial%4==0:
        U=eye(n)  # equal transported ranks in this control
    UB=mul(scale(inv_upper(U),-1),B)
    Gc=block(zero(n,n),inv_upper(U),U,zero(n,n))
    D=((0,1),(1,0))
    G=block(zero(n,1),UB,B,zero(n,1))
    R=mul(G,D)
    assert add(mul(Gc,G),mul(G,D))==zero(2*n,2)
    assert reduce(mul(Gc,mul(R,D)),m)==reduce(scale(R,-1),m)
    one=tuple((a,0) for a in range(m)); two=tuple((0,a) for a in range(m))
    a1,a2=(len(image(R,S,m,stack)) for S in (one,two))
    h1,h2=(len(image(R,S,m)) for S in (one,two))
    n0+=1;eq+=a1==a2;neq+=a1!=a2
    v=tuple((0,x[1]) for x in R)  # earlier E in first fibre
    rtotal,mtotal=ranks(R,V,m)
    assert rtotal==h1*h2 and h1==h2 # uses the full earlier prefix
    assert mtotal==a1*a2
    anch1,anch2=ranks(v,V,m),ranks(sub(v,R),V,m)
    assert anch1==(h2,a2) and anch2==(h1,a1)
    if a1==a2: assert anch1[1]**2==mtotal
    inv2=pow(2,-1,m)
    mid=reduce(scale(R,inv2),m)
    assert image(mid,V,m,stack)==image(R,V,m,stack)
    assert ranks(mid,V,m)==ranks(R,V,m)
    assert {x for x in V if not any(stack(app(mid,x,m)))}=={x for x in V if not any(stack(app(R,x,m)))}
    assert image(scale(R,3),V,m*3,stack)=={tuple(3*a for a in y) for y in image(R,V,m,stack)}
    n1+=1
    for noise in (zero(2*n,2),mat([[rng.randrange(m),rng.randrange(m)] for _ in range(2*n)])):
        Z=reduce(scale(add(R,add(noise,mul(Gc,mul(noise,D)))),inv2),m)
        if noise==zero(2*n,2):assert Z==mid
        assert reduce(sub(Z,mul(Gc,mul(Z,D))),m)==reduce(R,m)
        k0=sum(not any(app(Z,x,m)) for x in V)
        k1=sum(app(Z,x,m)==app(R,x,m) for x in V)
        r0,ma=ranks(Z,V,m);r1,mb=ranks(sub(Z,R),V,m)
        assert k0*r0==len(V)==k1*r1 and r0==r1 and r0*r0>=rtotal
        assert ma*mb>=mtotal
        # The physical H head and actual corridor contribution,
        # not a head-only involution.
        Zmid=tuple(row if i in (n-1,2*n-1) else (0,0) for i,row in enumerate(Z))
        relay=mul(Gc,mul(Zmid,D))
        assert mtotal<=len(image(Z,V,m,hg))**2*len(image(relay,V,m,hg))
        n2+=1
        n3+=len(image(relay,V,m,hg))>1
print(f"{n0} regular inverse-return controls, {eq} equal and {neq} unequal marked-fibre controls")
print(f"{n1} midpoint, unchanged marked kernel, and paid injection checks")
print(f"{n2} transverse graph debits; {n3} genuinely nonzero finite corridor envelopes")
print("finite controls do not evaluate the original W kernel-sum sign or norm")
