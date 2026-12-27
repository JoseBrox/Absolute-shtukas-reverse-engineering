#!/usr/bin/env python3
"""Replay the genuine marked head, level-one conditioning, and sign-relay gap."""
from fractions import Fraction as Q
from math import isqrt, factorial
from itertools import product

axes3=list(product((0,1),repeat=3))
axes3=sorted(axes3,key=lambda w:sum(b<<i for i,b in enumerate(w)))
axes4=[w+(r,) for r in (0,1) for w in axes3]
def vec(n,f):
    return tuple(map(f,axes3 if n==3 else axes4))

def N(v,i,reverse=False):
    a=1<<i
    return tuple(v[k^a] if bool(k&a)!=reverse else 0 for k in range(len(v)))

def Add(*v):
    return tuple(map(sum,zip(*v)))

def Sc(v,c):
    return tuple(c*x for x in v)

def E_p(v,p):
    return Add(Sc(v[:8],1-p),Sc(v[8:],p))

def S(v):
    def L(t):
        return Add(N(t,0),N(N(t,1),0,True))
    def U(t):
        return Add(N(t,0),N(t,1),N(N(t,1),0))
    left=L(v[:8])
    return left+Add(U(v[:8]),U(v[8:]),Sc(left,-1))

def ell(v):
    co=[]
    for a in range(8):
        co.append(sum((-1)**((a^b).bit_count())*v[b] for b in range(8) if a&b==b))
    return co[2]-co[3]-co[6]+Q(co[5]+co[7],2)

def mono(w):
    return w[0]*w[1]*w[2]

def F(v):
    return Add(S(v),N(v,2),S(N(v,2)))

unit=(1,)*16
v=F(F(F(unit)))
w4=F(v)
odd=vec(3,lambda w:w[0]*w[1]+3*(1-w[0])*w[1]*w[2])
assert v==vec(4,lambda w:6*mono(w)+(1-2*w[3])*(w[0]*w[1]+3*(1-w[0])*w[1]*w[2]))
assert w4==vec(4,lambda w:4*(1-2*w[3])*mono(w))
assert ell(odd)==Q(-11,2)
assert (E_p(v,Q(1,2)),ell(E_p(v,Q(1,2))))==(vec(3,lambda w:6*mono(w)),3)
# A genuine finite level-1 label sees one of the marked head fibre values.
for p in (Q(0),Q(1)):
    assert E_p(v,p)[3]%3
    assert E_p(w4,p)[7]%3
# Exhaust independently chosen 3-local weights on a finite exact depth window.
for h in range(1,9):
    q=3**h
    counts=[0,0,0]
    for p in range(max(q,9)):
        raw=E_p(v,p)
        fresh=all(x*3**(h-1)%q==0 for x in raw)
        ordinary=all(x%q==0 for x in E_p(w4,p))
        z=ell(raw)/3-1
        correct=fresh and z.denominator%3!=0 and z.numerator%3==0
        e=1-2*p
        assert (fresh,correct,ordinary)==(e%3==0,e%9==0,e%q==0)
        counts=[a+int(b) for a,b in zip(counts,(fresh,correct,ordinary))]
    if h==8:
        assert counts==[2187,729,1]
print("head branch check: fresh mod 3, divided mark mod 9, ordinary mod 3^h (depths 1–8)")

# A reserved actual letter and unchanged full-word suffix. The chosen suffix
# observers are the full read or literal selectors of genuinely named bits.
for n in (1,2,3):
    suffix=list(product(axes4,repeat=n-1))
    for select in range(1+4*(n-1)):
        mask=tuple(1 if select==0 else w[(select-1)//4][(select-1)%4] for w in suffix)
        for h in range(1,19):
            v_h=Sc(v,3**(h-1))
            ch=Q(1,3**h)
            assert ch*ell(E_p(v_h,Q(1,2)))==1
            q0=tuple(ch*ell(E_p(Sc(v_h,a),Q(1,2))) for a in mask)
            assert q0==mask
            assert tuple(ch*x for x in E_p(v_h,Q(1,2)))==vec(3,lambda w:2*mono(w))
            head_delta=tuple(int(i==7) for i in range(16))
            assert ch*ell(E_p(head_delta,Q(1,2)))==Q(1,4*3**h)
print("literal marked head pairing = 1, preserved across unchanged suffix labels (depths 1–18)")
print("ambient divided row detected on the actual 111,r=0 delta: not 3-integral")

def arctan(x,k):
    lo=sum(((-1)**i*x**(2*i+1)/Q(2*i+1) for i in range(k)),Q(0))
    assert k%2==0
    return lo,lo+x**(2*k+1)/Q(2*k+1)

def roots(x,n=42):
    den=10**n
    lo=isqrt((x.numerator*den*den)//x.denominator)
    assert Q(lo,den)**2<=x<Q(lo+1,den)**2
    return Q(lo,den),Q(lo+1,den)

def alternating(k,m):
    assert k%2==0
    lo=sum((Q((-1)**i,2**i*factorial(i)*(2*i+1 if m else 1)) for i in range(k)),Q(0))
    return lo,lo+Q(1,2**k*factorial(k)*(2*k+1 if m else 1))

# Exact sign-relay switch gap at s=sigma: sigma[(exp(-1/2)+int_0^1 exp(-u^2/2)du)/sqrt(2*pi)-1/2].
k=56
a,b=arctan(Q(1,5),k),arctan(Q(1,239),k)
pi=16*a[0]-4*b[1],16*a[1]-4*b[0]
ex,integral=alternating(k,False),alternating(k,True)
log2_lo=sum((2*Q(1,3)**(2*i+1)/Q(2*i+1) for i in range(k)),Q(0))
log2_hi=log2_lo+2*Q(1,3)**(2*k+1)/(Q(2*k+1)*(1-Q(1,9)))
siglo,sighi=roots(log2_lo)[0],roots(log2_hi)[1]
sqrtlo,sqrthi=roots(2*pi[0])[0],roots(2*pi[1])[1]
gap_lo=siglo*((ex[0]+integral[0])/sqrthi-Q(1,2))
gap_hi=sighi*((ex[1]+integral[1])/sqrtlo-Q(1,2))
assert pi[0]>2 and 0<gap_lo<=gap_hi
den=10**12
lo=gap_lo.numerator*den//gap_lo.denominator
hi=(gap_hi.numerator*den+gap_hi.denominator-1)//gap_hi.denominator
assert hi-lo<=2
print(f"actual hinge at s=sigma vs centered two-sign relay: (0.{lo:012d}, 0.{hi:012d})")
