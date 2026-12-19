"""Exact corrected word, mask, averaging and duplicate controls."""
from fractions import Fraction as F
from itertools import product
from math import comb

Z=(F(0),)*7
ONE=(F(1),)+(F(0),)*6
def e(j):return tuple(F(int(i==j)) for i in range(7))
def sc(k,a):return tuple(k*v for v in a)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return add(a,sc(-1,b))
def mul(a,b):return tuple(sum(comb(n,j)*a[j]*b[n-j] for j in range(n+1)) for n in range(7))
def log(w):
    a=[F(0)]
    for n in range(1,7):a.append(w[n]-sum(comb(n-1,j)*w[j]*a[n-j] for j in range(1,n)))
    return tuple(a)
def exp(v):
    a=[F(1)]
    for n in range(1,7):a.append(sum(comb(n-1,j)*a[j]*v[n-j] for j in range(n)))
    return tuple(a)
def f(w):return sub(sc(6,w),log(w))
def inv(q):
    w=Z
    for _ in range(6):w=sc(F(1,5),add(q,sub(log(w),w)))
    return w
def mat(A,B):return [[sum(x*y for x,y in zip(a,b)) for b in zip(*B)] for a in A]
def lin(A,W):return [tuple(sum(c*x for c,x in zip(a,b)) for b in zip(*W)) for a in A]
def Qmap(A,Q):return [f(sub(exp(v),ONE)) for v in lin(A,[log(inv(q)) for q in Q])]
def J(W):return tuple(map(sum,zip(*W)))
def mod(x,n):return F(x).numerator*pow(F(x).denominator,-1,n)%n
def first(v,n):return next((i for i,x in enumerate(v) if mod(x,n)),7)
P1=[[1,0,0],[0,F(1,2),F(1,2)],[0,F(1,2),F(1,2)]]
P2=[[F(1,2),0,F(1,2)],[0,1,0],[F(1,2),0,F(1,2)]]
P0=[[F(1,3)]*3 for _ in range(3)]
R=mat(P1,P2);S=mat(P2,P1)
for a,b,c in product(range(-1,2),repeat=3):
    q=add(add(sc(a,e(2)),sc(b,e(3))),sc(c,e(4))); Q=[q,sc(-1,q),Z]
    q2=mul(q,q);q3=mul(q2,q)
    assert lin(P0,[log(inv(x)) for x in Q])==[sc(F(-2,125),q2)]*3
    assert Qmap(P1,Qmap(P2,Q))==Qmap(R,Q)
    assert J(lin(R,Q))==J(lin(P0,Q))==Z
    full=list(map(sub,Qmap(R,Q),Qmap(P0,Q)))
    correction=list(map(sub,full,lin(R,Q)))
    assert correction==[add(sc(F(1,20),q2),sc(F(21,5000),q3))]+[add(sc(F(-1,400),q2),sc(F(3,40000),q3))]*2
    assert J(full)==add(sc(F(9,200),q2),sc(F(87,20000),q3))
    assert sub(J(Qmap(R,Q)),J(Qmap(S,Q)))==sc(F(87,10000),q3)
    if (a,b,c)==(1,1,0):
        assert J(full)[4:]==(F(27,100),F(9,10),F(2583,2000))
        assert correction[1][6]==F(-173,4000)
        assert [first(sc(16,J(full)),2**h) for h in range(1,5)]==[6,6,4,4]
        assert [first(J(full),3**h) for h in range(1,5)]==[7,7,5,4]
q=sc(4,add(e(2),e(3)));Q=[q,sc(-1,q),Z]
for T in (P1,P2,R,S,P0):
    assert all(5**8*x==int(5**8*x) for row in lin(T,[log(inv(x)) for x in Q]) for x in row)
assert sub(J(Qmap(R,Q)),J(Qmap(P0,Q)))[4:]==(F(108,25),F(72,5),F(4932,125))
assert sub(J(Qmap(R,Q)),J(Qmap(S,Q)))[6]==F(6264,125)
O=[[1,0,0,0],[0,1,0,0],[0,0,1,1]]
I=[[1,0],[0,0],[0,1],[0,0]];D=[[1,0,0],[0,0,1]]
assert mat(D,mat(O,I))==[[1,0],[0,1]]
assert [row for row in O if not(row[1] or row[3])]==[[1,0,0,0]]
def mask(S,n):return [[int(i==j and i in S) for j in range(n)] for i in range(n)]
Y=[[int(i==j==0) for j in range(5)] if i<4 else [0,1,1,1,1] for i in range(5)]
P=mask({0,2,4},5)
for k,p,h,j,x in [(4,2,2,6,F(18,5)),(3,3,2,5,F(12,5))]:
    Q=[Z,Z,e(2),e(k),Z]
    a=Qmap(P,Qmap(Y,Q));b=Qmap(Y,Qmap(P,Q))
    corr=sub(sub(a[4],lin(mat(P,Y),Q)[4]),sub(b[4],lin(mat(Y,P),Q)[4]))
    assert corr[j]==x and first(corr,p**h)==j
L=[[1,0,1,0],[0,1,0,0],[0,0,0,1]];V=[list(r) for r in zip(*L)]
assert mat(L,V)==[[2,0,0],[0,1,0],[0,0,1]]
for i,j in product(range(16),range(8)):
    A=mask({r for r in range(4) if i>>r&1},4);B=mask({r for r in range(3) if j>>r&1},3)
    whole=all(((i>>s)&1)==((j>>t)&1) for t in range(3) for s in range(4) if L[t][s])
    assert (mat(B,L)==mat(L,A))==whole==(mat(A,V)==mat(V,B))
for m,expected in [(2,[7,7,4,4,7,5,4,4]),(3,[7,7,4,4,7,7,5,4]),(4,[7,7,7,4,7,7,5,4])]:
    for (p,h),want in zip(product((2,3),range(1,5)),expected):
        found=[]
        for a,b,c in product(range(2),repeat=3):
            w=add(add(sc(a,e(2)),sc(b,e(3))),sc(c,e(4))); q=f(w)
            d=sub(Qmap([[m]],[q])[0],sc(m,q))
            assert d==add(sc(6*comb(m,2),mul(w,w)),sc(6*comb(m,3),mul(mul(w,w),w)))
            found.append(first(d,p**h))
        assert min(found)==want
print('Weighted value/ordered routes, literal drop/zero, nested masks and actual fold/duplication depth passed.')
