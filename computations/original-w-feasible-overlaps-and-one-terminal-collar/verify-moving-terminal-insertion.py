from fractions import Fraction as Q
from itertools import product

sigma=Q(1)
Delta=Q(1,48000)
r=Delta/4000
t0=Q(97,100)-Delta/2
a0=Q(43,100)
kap=Q(1,16)
assert Q(9,100)*5*r>Q(23,60)*(r+kap*r/8)
assert Q(9,100)>kap*Q(23,60)
assert Q(21,8)*r/3+Q(23,60)*r<3*r*Q(17,30)
assert Q(2,5)*max(Q(21,8)*r,3*r,Delta/2+r)<Q(1,48000)
# e^(-.08)>.92, phi(0)>.398 using pi<22/7.
assert Q(1,1)>Q(398,1000)**2*2*Q(22,7)
assert Q(398,1000)*Q(92,100)>Q(36,100)
assert 2*Q(4,10)*Q(36,100)/3>Q(9,100)

def head(a,b,theta):
    return min(a,b)+r-theta,max(a,b)-r+theta

def terminal(a,b,theta):
    return max(a,b)-r+theta,min(a,b)+r-theta

def contained(A,B):
    return A[0]<B[0]<B[1]<A[1]

guards=0
for m,decl,sign,tune in product((1,2,5,16,101),(129,512,1001),(-1,0,1),(9,17,31)):
    lam=r/decl
    eta=lam/17
    theta=sign*eta/8
    omega=r/tune
    sstar=omega/2
    ss=[i*omega/m for i in range(m+1)]
    if not m%2:ss[m//2]+=omega/(4*m)
    assert ss[0]==0 and ss[-1]==omega and sstar not in ss
    assert all(l<u for l,u in zip(ss,ss[1:]))
    L=[(a0-5*r/2+s,t0+kap*s) for s in ss]
    R=[(a0+5*r/2+s,t0-kap*s) for s in ss]
    LS=(a0-5*r/2+sstar,t0+r-lam/2)
    RS=(a0+5*r/2+sstar,t0-r+lam/2)
    original=L+R+[LS,RS]
    H=head(min(x[0] for x in original),max(x[0] for x in original),theta)
    T=terminal(min(x[1] for x in original),max(x[1] for x in original),theta)
    assert H==(a0-3*r/2-theta,a0+3*r/2+omega+theta)
    assert T==terminal(LS[1],RS[1],theta)==(t0-lam/2+theta,t0+lam/2-theta)
    assert contained((t0-lam,t0+lam),T)
    I=(t0-3*r/4-r/16,t0-3*r/4+r/16);J=(a0-r/8,a0+r/8)
    assert I[1]<T[0] and J[1]<I[0]
    A=[head(l[0],q[0],theta) for l,q in zip(L,R)]
    Tm=[terminal(l[1],q[1],theta) for l,q in zip(L,R)]
    B=head(LS[0],RS[0],theta)
    ii=next(i for i,s in enumerate(ss) if s<sstar<ss[i+1])
    assert A[ii][0]<B[0]<A[ii+1][0]<A[ii][1]<B[1]<A[ii+1][1]
    assert contained(B,J)
    for side,special in ((L,LS),(R,RS)):
        Ev=head(side[ii][0],special[0],theta)
        assert Ev[0]>Ev[1] and terminal(side[ii][1],special[1],theta)[0]<terminal(side[ii][1],special[1],theta)[1]
    for i in range(m):
        Ob=head(R[i][0],L[i+1][0],theta)
        Tb=terminal(R[i][1],L[i+1][1],theta)
        assert Ob==(A[i+1][0],A[i][1]) and contained(Ob,J)
        assert Tm[i][0]<Tb[0]==Tm[i+1][0] and Tm[i][1]==Tb[1]>Tm[i+1][1]
        assert contained(Tb,I) and contained(Tm[i],I)
        guards+=1
    assert contained(Tm[-1],I) and contained(Tm[-1],T)
    assert (Tm[-1][1]-Tm[-1][0])-(T[1]-T[0])==2*r-2*kap*omega-lam
    assert 4*lam/5<Q(1,1000)*sigma

def add(*a):return tuple(sum(k) for k in zip(*a))
def scale(a,b):return tuple(a*x for x in b)
p=(0,0,0,1,0);w=(0,0,0,0,1)
raw=0
for prime,h,a,b,c,d in product((2,3,5,7),(1,2,3),(0,1),(1,2),(0,3),(0,1)):
    # x and k share only their actual head coordinate in this coefficient test.
    x=(a,b,c,0,0);k=(d,b,a,0,0)
    q=(d-a,0,0,0,0)
    A=scale(3,q);B=(0,0,c-a,0,0);C=scale(-6,q)
    E=add(k,scale(2,q));F=add(w,scale(-3,k))
    rows=(add(A,B,C,E),add(scale(2,A),C,p),add(C,scale(3,E),F))
    m=prime**h
    assert tuple(tuple(x%m for x in row) for row in rows)==tuple(tuple(x%m for x in row) for row in (x,p,w))
    if prime==3: assert (3*b%m!=0)==(h>=2)
    raw+=1

# Separate finite coefficient modules: two literal terminal inputs, a thin
# coordinate input and a swept detector; verify the image quotient and paid layers.
quot=0
for p,h,a,b,d in product((2,3,7),(1,2,3),range(3),range(3),range(3)):
    if p==7 and h==3:continue
    M=p**h
    O={(3*(a*x+b*y)%M,3*d*y%M) for x,y in product(range(M),repeat=2)}
    T={(3*b*y%M,3*d*y%M) for y in range(M)}
    lam={(x,0) for x in range(M)}
    # An unscaled added third visible output is deliberately omitted in the new read.
    X={(u,v,z) for (u,v) in O for z in range(p)}
    good={(u,v,z) for (u,v,z) in X if (u,v) in T}
    assert T<=O and len(X)*len(T)==len(good)*len(O)
    if a==1 and b==0 and d==1 and p==3:
        assert len(O)//len(T)==3**(h-1)
    quot+=1

print(f"{guards} strict nested-path and same-live insertion geometry checks; {raw} literal whole-row prime-depth controls")
print(f"{quot} exact one-collar image quotient controls; no native W model evaluated")
