from fractions import Fraction as Q
from itertools import product


def tr(a):
    return tuple(zip(*a))


def mul(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in tr(b)) for r in a)


def kron(a,b):
    return tuple(tuple(x*y for x in r for y in s) for r in a for s in b)


def diag(v):
    return tuple(tuple(x if i==j else Q(0) for i in range(len(v))) for j,x in enumerate(v))


def invert(a):
    n=len(a)
    A=[list(map(Q,r))+list(I) for r,I in zip(a,diag([Q(1)]*n))]
    for j in range(n):
        k=next(k for k in range(j,n) if A[k][j])
        A[k],A[j]=A[j],A[k]
        lead=A[j][j]
        A[j]=[x/lead for x in A[j]]
        for k in range(n):
            if k!=j:
                lead=A[k][j]
                A[k]=[x-lead*y for x,y in zip(A[k],A[j])]
    return tuple(tuple(r[n:]) for r in A)


def add(a,b):
    return tuple(tuple(x+y for x,y in zip(r,s)) for r,s in zip(a,b))


def scale(a,x):
    return tuple(tuple(x*y for y in r) for r in a)


def eq_coeff(t):
    return ((1,0,1,1),(0,1,1,t))


def table(q):
    return ((1,0,0,1-Q(7,q)),(0,1,0,0),(0,0,1,0),(0,0,0,Q(7,q)))


weights=(9,36,4)
for q,trace,det in ((2,Q(39,2),Q(49,4)),(7,Q(2),Q(1)),(3,Q(74,9),Q(49,9))):
    D=table(q)
    assert mul(eq_coeff(q),D)==eq_coeff(7)
    a,b=1-Q(7,q),Q(7,q)
    W=((Q(1),a),(a,a*a+b*b))
    assert W[0][0]+W[1][1]==trace
    assert W[0][0]*W[1][1]-W[0][1]**2==det
    assert trace*trace-4*det==({2:Q(1325,4),7:0,3:Q(3712,81)}[q])

# Literal score gaps. Values test the exact W inequalities, not W's Gaussian quantiles.
score=0
for c,dv,A,V in product((Q(1,100),Q(1,20),Q(1,10)),(Q(-1,200),0,Q(1,200)),
                       (Q(19,20),Q(6,5)),(Q(0),Q(1,2))):
    assert min(2*c,0,c-dv,c+dv)>=0 and A-V>0
    score+=1
r=Q(1,192000000)
assert 4*r<Q(1,5)
assert Q(66,100)-2*r-(Q(44,100)+r/2+r/64)>Q(1,5)
assert 2*Q(66,100)-4*r>Q(13,10)
assert 2*(2-Q(98,100))>Q(9,5)

# The old 4-term source produces the full coefficient tensor for each linked label,
# including the otherwise invisible label 2, at 1--3 sites and varied physical inputs.
C=((1,1,1,0,1,0),(2,0,1,1,0,0),(0,0,1,0,3,1))
tensor_rows=0
for n in (1,2,3):
    left=eq_coeff(7)
    for _ in range(n-1): left=kron(left,eq_coeff(7))
    copies=[]
    for q in (2,7,3):
        transfer=table(q)
        synthesis=eq_coeff(q)
        for _ in range(n-1):
            transfer=kron(transfer,diag([Q(1)]*4))
            synthesis=kron(synthesis,eq_coeff(7))
        copies.append(mul(synthesis,transfer))
    assert copies==[left]*3
    a,b,c=copies
    zero=scale(left,0)
    for x,z in product((-3,0,7),(-1,1,5)):
        tags=(scale(a,-3*x),zero,scale(b,6*x),zero,scale(c,-2*x),scale(left,z))
        out=[]
        for row in C:
            R=zero
            for coeff,tag in zip(row,tags): R=add(R,scale(tag,coeff))
            out.append(R)
        assert tuple(out)==(scale(left,x),zero,scale(left,z))
        tensor_rows+=len(left[0])

# Exact tensor-quotient checks with full rectangular maps, not native model data.
def quotient(M,G):
    return invert(mul(mul(M,invert(G)),tr(M)))

qtest=0
for u,v,q in product(range(-2,3),range(-2,3),(2,3,7)):
    R=((1,0,u),(0,1,v))
    B=eq_coeff(q)
    GR=((3,1,0),(1,4,0),(0,0,2))
    GL=((3,1,0,0),(1,2,0,0),(0,0,4,-1),(0,0,-1,5))
    assert quotient(kron(R,B),kron(GR,GL))==kron(quotient(R,GR),quotient(B,GL))
    qtest+=1

# Test the kernel-excess inversion and positive-product rule in nonorthogonal
# coordinates with an exact common congruence. Ordered ratios are unchanged.
spectral=0
U=((1,2),(0,1))
V=((1,-1),(0,1))
for k0,k1,g0,g1,b0,b1 in product((0,2),(0,3),(1,4),(1,5),(1,2),(1,3)):
    L=diag((Q(2),Q(3)))
    E=diag((Q(g0+k0*k0),Q(g1+k1*k1)))
    N=mul(mul(tr(U),scale(L,4)),U)
    D=mul(mul(tr(U),add(L,E)),U)
    B0=mul(tr(V),V)
    B1=mul(mul(tr(V),diag((Q(b0),Q(b1)))),V)
    pairs=(4*L[0][0]/(L[0][0]+E[0][0]),4*L[1][1]/(L[1][1]+E[1][1]))
    W=kron(U,V)
    w=tuple(x*y for x in pairs for y in (Q(b0),Q(b1)))
    assert mul(mul(mul(W,invert(kron(D,B0))),kron(N,B1)),invert(W))==diag(w)
    assert all(x<=1 for x in pairs)==(E[0][0]>=3*L[0][0] and E[1][1]>=3*L[1][1])
    spectral+=1

print(f"3 exact linked substitutions/spectral constants; {score} left score-order guards; {tensor_rows} full left/right coefficient checks")
print(f"{qtest} exact tensor-quotient checks; {spectral} kernel-excess and relative-spectrum checks")
print("No numerical finite W form or actual W spectrum is asserted.")
