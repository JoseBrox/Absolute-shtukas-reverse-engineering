from fractions import Fraction as Q
from itertools import product

sigma=Q(1)
Delta=Q(1,48000)
epsilon=Delta/1000
r=epsilon/4
L,R=-r/2,r/2
a0=Q(43,100)
t0=Q(97,100)-Delta/2
lo_total=Q(0)
assert Q(2)*Q(22,7)*Q(68,25)*Q(6,25)**2<1  # phi(1)>.24 using pi<22/7,e<2.72
assert 2*Q(157,50)*Q(2,5)**2>1            # phi(0)<.4 using pi>3.14
assert Q(17,30)*2*r>r/2
assert Q(2,5)*max(3*r/2,2*r,Delta/2)<Q(1,48000)

guards=0
for m, dd, sign in product((2,3,7,23,257),(129,512,1024),(-1,0,1)):
    delta=r/dd
    eta=delta/17
    theta=sign*eta/8
    shifts=[Q(i,m-1) for i in range(m)]
    ll=[L+delta*s/4 for s in shifts]
    oo=[L+delta+(r-delta)*s for s in shifts]
    assert len(set(ll+oo))==2*m
    assert ll[0]==L and oo[-1]==R
    minus=[a0+l-r for l in ll]
    plus=[a0+o+r for o in oo]
    assert max(minus)<min(plus) and min(minus)==a0-3*r/2 and max(plus)==a0+3*r/2
    assert oo[0]+theta-ll[-1]+theta>0
    JA=(L+delta/2-delta/16,L+delta/2+delta/16)
    assert max(ll)-theta<JA[0]<JA[1]<min(oo)+theta
    assert -r+theta<-r/8<r/8<r-theta
    assert L-delta<L-theta<L+delta+theta<L+2*delta<r/4-r/16
    assert t0-r/8-(a0+R+theta)>0 and t0+r/8-(a0+L-theta)<1
    assert Q(24,100)*(2*r-2*theta)-Q(4,10)*(r+2*theta)>Q(7,100)*r
    assert Q(4,10)*delta/4<Q(7,100)*r
    for i in range(1,m):
        assert ll[i]-theta<oo[i-1]+theta<oo[i]+theta
        width=oo[i]-oo[i-1]
        assert width==(r-delta)/(m-1)
        for t in (theta-width/8,theta,theta+width/8):
            center=(oo[i]+oo[i-1])/2+t
            assert oo[i-1]+theta<center-width/4<center+width/4<oo[i]+theta
        guards+=1

def add(*a):return tuple(sum(k) for k in zip(*a))
def scale(a,b):return tuple(a*x for x in b)
A0=(1,0,0,0,0);H0=(0,1,0,0,0);R0=(0,0,1,0,0)
p=(0,0,0,1,0);w=(0,0,0,0,1)
raw=0
for prime,h,a,b,c in product((2,3,5,7),(1,2,3),(0,1),(1,2),(0,3)):
    A=scale(-3*a,A0); B=scale(c,R0); C=scale(6*a,A0)
    z=add(scale(a,A0),scale(b,H0),scale(c,R0))
    E=add(scale(-1,z),scale(-2*a,A0)); F=add(w,scale(3,z))
    m=prime**h
    rows=(add(A,B,C,E),add(scale(2,A),C,p),add(C,scale(3,E),F))
    assert tuple(tuple(x%m for x in row) for row in rows)==tuple(tuple(x%m for x in row) for row in (scale(-b,H0),p,w))
    if prime==3 and h==1:assert 3*b%m==0
    if prime==3 and h>=2:assert 3*b%m!=0
    raw+=1

def restrict(a,I):
    return tuple(a[i] for i in I)
compat=0
for prime,h,seed in product((2,3,5),(1,2),range(4)):
    if prime==5 and h==2:continue
    mod=prime**h
    cols=tuple((i+seed,(i+1)*(i+seed+1)) for i in range(5))
    T=list(product(range(mod),repeat=2))
    def P(t):
        return tuple(3*(x*t[0]+y*t[1])%mod for x,y in cols)
    def K(A):
        return {t for t in T if not any(restrict(P(t),A))}
    F=tuple(P(t) for t in T)
    heads=((0,1),(1,2,3),(2,3,4))
    paid=tuple(sorted({3*z%mod for z in range(mod)}))
    oldZ={tuple(restrict(f,heads[0])) for f in F};oldM=oldZ
    for i in range(1,3):
        prev=tuple(range(heads[i-1][-1]+1))
        current=tuple(range(heads[i][-1]+1))
        overlap=tuple(sorted(set(prev)&set(heads[i])))
        new=tuple(sorted(set(current)-set(prev)))
        local=tuple({restrict(f,H) for f in F} for H in heads[:i+1])
        Z={s for s in product(paid,repeat=len(current))
                    if all(restrict(s,H) in Q0 for H,Q0 in zip(heads,local))}
        M={restrict(f,current) for f in F}
        assert {restrict(s,prev) for s in Z}==oldZ
        assert {restrict(s,prev) for s in M}==oldM
        Ko,Ka,Kp=K(overlap),K(heads[i]),K(prev)
        A={restrict(P(s),new) for s in Ko}
        B={restrict(P(s),new) for s in Kp}
        KS={((x+xx)%mod,(y+yy)%mod) for x,y in Ka for xx,yy in Kp}
        assert B<=A and KS<=Ko
        assert len(Z)==len(oldZ)*len(A) and len(M)==len(oldM)*len(B)
        assert len(A)*len(KS)==len(B)*len(Ko)
        oldZ,oldM=Z,M
        compat+=1

print(f"{guards} genuine many-head interval and conditional-cell guards; {raw} literal whole-row prime-depth controls")
print(f"{compat} exact successive overlap quotient controls; fixed anchor density comparison checked")
print("No finite test represents a native W transition or evaluates any original kernel sum.")
