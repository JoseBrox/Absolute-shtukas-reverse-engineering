from fractions import Fraction as Q
from itertools import product
from random import Random

def zeros(m, n): return tuple((0,)*n for _ in range(m))
def sub(a,b): return tuple(tuple(x-y for x,y in zip(u,v)) for u,v in zip(a,b))
def neg(a): return tuple(tuple(-x for x in u) for u in a)
def mm(a,b): return tuple(tuple(sum(x*y for x,y in zip(u,v)) for v in zip(*b)) for u in a)
def mv(a,v): return tuple(sum(x*y for x,y in zip(u,v)) for u in a)
def eye(n): return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))

def solve(a, b):
    # Independent scalar inversion: integral signed pivots, not formula (5).
    x = [0]*len(b)
    for i in range(len(b)-1,-1,-1):
        assert abs(a[i][i])==1
        x[i] = a[i][i]*(b[i]-sum(a[i][j]*x[j] for j in range(i+1,len(b))))
    return tuple(x)

def inv(a): return tuple(zip(*(solve(a,d) for d in eye(len(a)))))
def indices(n):
    ends=[0]
    for k in n: ends.append(ends[-1]+k)
    return tuple(tuple(range(l,h)) for l,h in zip(ends,ends[1:]))
def blk(a, ind, i, j): return tuple(tuple(a[r][s] for s in ind[j]) for r in ind[i])
def crop(x,ind,j): return tuple(x[i] for i in ind[j])
def insert(x,ind,j):
    out=[0]*sum(map(len,ind))
    for k,v in zip(ind[j],x): out[k]=v
    return tuple(out)
def mod(x,m): return tuple(z%m for z in x)
def span(a,m): return {mod(mv(a,x),m) for x in product(range(m), repeat=len(a[0]))}

def analyze(a,n):
    ind=indices(n)
    v=lambda i,j: blk(a,ind,i,j)
    d=lambda i: inv(v(i,i))
    j12=mm(v(1,2),d(2))
    j44=mm(d(4),v(4,5))
    F=sub(v(1,3),mm(j12,v(2,3)))
    G0=sub(v(1,5),mm(j12,v(2,5)))
    W4=sub(v(1,4),mm(j12,v(2,4)))
    G=sub(G0,mm(W4,j44))
    B0=v(3,5)
    B=sub(B0,mm(v(3,4),j44))
    f3=mm(F,d(3))
    N=sub(G,mm(f3,B))
    N0=sub(G0,mm(f3,B0))
    err=neg(mm(sub(W4,mm(f3,v(3,4))),j44))
    assert sub(N,N0)==err
    direct=inv(a)
    for j in range(6):
        assert mm(d(j),v(j,j))==eye(n[j])
        for i in range(j+1,6): assert v(i,j)==zeros(n[i],n[j])
    assert blk(direct,ind,1,3)==neg(mm(d(1),f3))
    assert blk(direct,ind,1,5)==neg(mm(mm(d(1),N),d(5)))
    # Check the literal earlier-prefix K_t -> terminal T- -> earlier H return.
    for e in eye(n[5]):
        q5=mv(v(5,5),e)
        z=solve(a,insert(q5,ind,5))
        earlier_prefix=tuple(x if i in sum(ind[:4],()) else 0 for i,x in enumerate(z))
        q_return=crop(mv(a,earlier_prefix),ind,3)
        assert q_return==mv(neg(B),e)
        h_return=crop(solve(a,insert(q_return,ind,3)),ind,1)
        assert tuple(u-w for u,w in zip(crop(z,ind,1),h_return))==mv(neg(mm(d(1),G)),e)
    return ind,F,G,N,N0,err,direct

def lengths(p,m):
    out=0
    while m>1:
        assert m%p==0
        m//=p
        out+=1
    return out

# Rational corner margins on the fixed DO normalized quantile box.
Delta=Q(1,48000); r=Delta/4000
geometry=0
for a0,tm,eta,qtheta in product((Q(2,5),Q(11,25)), (Q(19,20),Q(1)), (r/64,r/32), (Q(-1,8),Q(0),Q(1,8))):
    th=eta*qtheta; t0=tm-Delta/2
    a,b=a0-r/2-th,a0+r/2+th
    s,t,u,v=t0-Q(7,8)*r+th,t0-r/2-th,t0+r/2+th,t0+Q(7,8)*r-th
    assert 0<a<b<s<t<u<v
    assert b-a==u-t==r+2*th
    assert s-b==t0-a0-Q(11,8)*r
    assert t-s==v-u==Q(3,8)*r-2*th
    geometry+=1

rng=Random(270407)
cases=[]
for i in range(48):
    n=(1+i%2,1+(i//2)%2,1+(i//4)%2,1+i%2,1+(i//8)%2,1+(i//3)%2)
    d=sum(n)
    a=tuple(tuple(rng.choice((-1,1)) if j==i else rng.randrange(-8,9) if i<j else 0 for j in range(d)) for i in range(d))
    cases.append((a,n))
# Nonzero candidate Z but complete signed cancellation in the final read.
a=[list(x) for x in eye(6)]
a[1][3]=a[1][5]=a[3][5]=1
cases.append((tuple(map(tuple,a)),(1,)*6))
_,F,G,N,_,_,_=analyze(*cases[-1])
assert F==G==((1,),) and N==((0,),)
# Ambient reduction of ordinary intersection is zero, fresh mod 3 overlap nonzero.
a=[list(x) for x in eye(7)]
a[1][4]=a[1][6]=1
a[2][6]=3
cases.append((tuple(map(tuple,a)),(1,2,1,1,1,1)))
_,F,G,N,_,_,_=analyze(*cases[-1])
assert F==((1,),(0,)) and G==N==((1,),(3,))
assert F[0][0]*N[1][0]-N[0][0]*F[1][0]==3
assert len(span(F,3)&span(N,3))==3
assert {tuple(3*z for z in x) for x in span(F,3)&span(N,3)}=={(0,0),(3,0),(6,0)}

tests=positive=strict=0
for a,n in cases:
    ind,F,G,N,N0,err,direct=analyze(a,n)
    for p,h in ((2,1),(2,2),(2,3),(3,1),(3,2),(3,3),(5,1),(5,2),(7,1),(7,2)):
        m=p**h
        first=span(blk(direct,ind,1,3),m)
        second=span(blk(direct,ind,1,5),m)
        imF=span(F,m)
        meet={mod(mv(neg(inv(blk(a,ind,1,1))),mv(N,z)),m)
              for z in product(range(m),repeat=n[5]) if mod(mv(G,z),m) in imF}
        assert meet==first&second
        # Direct 3-paid images at absolute depth h, no division by 3.
        actual_paid={mod(tuple(3*z for z in x),m) for x in first}&{mod(tuple(3*z for z in x),m) for x in second}
        if p==3:
            j=3**(h-1)
            lowered=span(blk(direct,ind,1,3),j)&span(blk(direct,ind,1,5),j)
            assert actual_paid=={tuple(3*z for z in x) for x in lowered}
        else:
            assert len(actual_paid)==len(meet)
        gap=abs(lengths(p,len(imF&span(N,m)))-lengths(p,len(imF&span(N0,m))))
        assert gap<=lengths(p,len(span(err,m)))
        tests+=1
        positive+=len(meet)>1
        strict+=gap>0
print(f"{geometry} exact compensated endpoint corner controls")
print(f"{len(cases)} integral triangular inverses and exact signed prefix returns")
print(f"{tests} direct fresh common and paid image checks; {positive} nonzero common controls")
print(f"{tests} single-gap error bounds; {strict} strict gap effects; ordinary/fresh distinction and complete signed cancellation")
