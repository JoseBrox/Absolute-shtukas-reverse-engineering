from fractions import Fraction as Q
from itertools import product

sigma=Q(1)
eps=sigma/48000000
r=eps/4
Delta=eps*1000
assert 4*r<Q(1,5)*sigma
assert Q(66,100)-2*r-(Q(44,100)+r/2+r/64)>Q(1,5)
assert 2*(2-Q(98,100))>Q(9,5)
assert 2*Q(66,100)-4*r>Q(13,10)
assert sum(x*x for x in (2,1,1))==6
assert sum(x*x for x in (1,3,1))==11
assert sum(x*x for x in (1,1,1))==3

def contains(outer,inner,strict=False):
    a,b=outer
    s,t=inner
    return a<s<t<b if strict else a<=s<t<=b

guards=0
for a0,tm,dr,er in product((Q(43,100),Q(44,100)),(Q(96,100),Q(98,100)),(64,128),(16,32)):
    t0=tm-Delta/2
    delta=r/dr
    eta=delta/er
    for theta in (-eta/8,0,eta/8):
        tau=-r+theta
        a=a0-3*r/2-theta
        b=a0-r/2+delta+theta
        a34=a0-r/2-delta-theta
        J=(a0-3*r/2+eta,a0-r/2-3*delta/2)
        H=(a,b)
        B=(a,a34)
        J0=(a0-r-r/8,a0-r+r/8)
        rightneck=(a0-r/2-2*delta,a0-r/2+2*delta)
        leftneck=(a0-3*r/2-2*eta,a0-3*r/2+2*eta)
        assert contains(B,J,True) and contains(J,J0,True)
        assert contains(rightneck,(J[1],b),True)
        assert contains(leftneck,(a,J[0]),True)
        assert a34<b and J[1]<a34
        T=(t0+tau,t0-tau)
        I=(t0-r/8,t0+r/8)
        assert contains(T,I,True) and contains((t0-2*r,t0+2*r),T,True)
        assert 2*r-tau<4*r
        Xlower=2*sigma+eta+r-eta/16
        assert Xlower>2*sigma and 2*(Xlower-t0)>Q(9,5)
        guards+=1

# Free coordinates for the genuine ordinary cross carry and both original tuples.
I=tuple(tuple(int(i==j) for j in range(3)) for i in range(3))
za,x,zr=I
z=tuple(sum(t) for t in zip(za,x,zr))
zero=(0,)*3
def s(*v):return tuple(sum(t) for t in zip(*v))
def m(k,v):return tuple(k*t for t in v)
def synth(C):
    a,b,c,d,e,f=C
    return s(a,b,c,e),s(m(2,a),c,d),s(c,m(3,e),f)
full=(m(3,za),m(-1,zr),m(-6,za),zero,s(z,m(2,za)),m(-2,z))
early=(m(-3,x),zero,m(6,x),zero,m(-2,x),z)
assert synth(full)==synth(early)==(x,zero,z)
assert (full[4][1],full[5][1])==(1,-2) # genuine head reads
raw=0
for prime,h in product((2,3,5,7,11),(1,2,3,4)):
    mod=prime**h
    for i in range(3):
        q=tuple(tuple(c[i]%mod for c in row) for row in (full,early))
        outputs=[]
        for a,b,c,d,e,f in q:
            outputs.append(((a+b+c+e)%mod,(2*a+c+d)%mod,(c+3*e+f)%mod))
        assert outputs[0]==outputs[1]==(x[i]%mod,0,z[i]%mod)
        assert outputs[0][2]==1
        raw+=1

# Exact Gram and coarea verification, no physical norm simulated.
def tr(M):return tuple(zip(*M))
def mm(A,B):return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in tr(B)) for r in A)
def sub(A,B):return tuple(tuple(x-y for x,y in zip(r,s)) for r,s in zip(A,B))
def plus(A,B):return tuple(tuple(x+y for x,y in zip(r,s)) for r,s in zip(A,B))
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def inv(A):
    a,b=A[0];c,d=A[1];f=det(A)
    return ((Q(d,f),Q(-b,f)),(Q(-c,f),Q(a,f)))
grams=0
for u,v in product(range(-4,5),repeat=2):
    A=((2,u),(u,u*u+3))
    E=((v*v+4,v),(v,5))
    P=inv(plus(inv(A),inv(E)))
    ref=sub(E,mm(mm(E,inv(plus(A,E))),E))
    assert det(A)>0 and det(E)>0 and P==ref
    grams+=1
coareas=0
for u,v in product(range(-3,4),repeat=2):
    H=((1,0,u),(0,1,v))
    Ginv=((Q(1,2),0,0),(0,Q(1,3),0),(0,0,Q(1,5)))
    ref=((2,1),(1,3))
    intrinsic=mm(mm(H,Ginv),tr(H))
    cov=mm(intrinsic,ref)
    assert det(inv(intrinsic))*det(cov)==det(ref)
    coareas+=1
print(f"{guards} genuine terminal/neutral-neck/right-roster guards; {raw} unit-third-row primitive lift checks")
print(f"{grams} exact harmonic Gram controls; {coareas} terminal quotient/coarea controls")
print("No finite control asserts a common physical W realization or evaluates its real norm.")
