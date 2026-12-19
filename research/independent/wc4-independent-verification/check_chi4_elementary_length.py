#!/usr/bin/env python3
"""Independent rational WC4 mass method, no Arb, floats, or external modules."""
from fractions import Fraction as Q

def ap(x, n=20):
    """Bounds for atan on [-1/2,1/2]; even n starts with a lower sum."""
    if x < 0:
        l,u=ap(-x,n)
        return -u,-l
    assert 0 <= x <= Q(1,2) and n%2==0
    s=sum(((-1)**j*x**(2*j+1)/ (2*j+1) for j in range(n)),Q(0))
    return s,s+x**(2*n+1)/(2*n+1)
a,b=ap(Q(1,5)); c,d=ap(Q(1,239))
P=(16*a-4*d,16*b-4*c) # Machin's formula

def atan_bounds(x):
    if x>1:
        l,u=atan_bounds(1/x)
        return P[0]/2-u,P[1]/2-l
    if x>Q(1,2):
        l,u=ap((x-1)/(x+1))
        return P[0]/4+l,P[1]/4+u
    return ap(x)

def log_bounds(x, n=22):
    z=(x-1)/(x+1)
    assert 0 <= z < 1
    s=2*sum((z**(2*j+1)/(2*j+1) for j in range(n)),Q(0))
    return s,s+2*z**(2*n+1)/((2*n+1)*(1-z*z))

# H_k-log k-1/(2k) < gamma < H_k-log k-1/(2(k+1)).
k=2048
H=sum((Q(1,j)for j in range(1,k+1)),Q(0))
l2,u2=log_bounds(Q(2))
gam=(H-11*u2-Q(1,2*k),H-11*l2-Q(1,2*(k+1)))
# log(2 pi) = 2 log 2 + log(pi/2); bound the argument on both sides.
Clo=P[0]/2-gam[1]-2*u2-log_bounds(P[1]/2)[1]
Chi=P[1]/2-gam[0]-2*l2-log_bounds(P[0]/2)[0]
assert Q(-17,20)<Clo<Chi<0

N,D=1024,10**18
cs=[Q(j)+Q(3,4) for j in range(N)]
a=Q(N)+Q(3,4)
tail=a**-3+Q(1,2)/a**2
def dn(q): return q.numerator//q.denominator
def up(q): return -dn(-q)
def S(y):
    t=(y/2)**2
    ll=sum(dn(D*t/(c*(c*c+t))) for c in cs)
    uu=sum(up(D*t/(c*(c*c+t))) for c in cs)
    return (Clo+Q(ll,D), Chi+Q(uu,D)+t*tail)

def G(y):
    ll=uu=0
    for c in cs:
        l,u=atan_bounds(y/(2*c))
        ll += dn(D*(y/c-2*u))
        uu += up(D*(y/c-2*l))
    return (y*Clo+Q(ll,D), y*Chi+Q(uu,D)+y**3*tail/12)

def mass(beta,lo,hi):
    sl,su=S(lo); tl,tu=S(hi); gl,gu=G(lo)
    assert su<beta<tl
    # w=beta-S on [0,lo]; from lo to the root, monotone w <= beta-S(lo).
    return (beta*lo-gl+(hi-lo)*(beta-sl))/P[0]

assert log_bounds(Q(3), n=30)[0]>Q(1)
B=mass(Q(19,25),Q(3371,1000),Q(843,250)) # 3.371, 3.372
assert Q(19,25)-Q(93230,10**5)*B > Q(3,10**6)
assert Q(19,25)-Q(4,5)*B > Q(107,1000)

rlo=Q(336969,100000)
rhi=Q(336972,100000)
assert G(rlo)[1]<0<G(rhi)[0]
assert Q(93230,10**5)<P[0]/rhi<P[1]/rlo<Q(93231,10**5)

# The beta=1 figure from PR60 also has a wholly separate rigorous positive length.
B1=mass(Q(1),Q(4279,1000),Q(107,25)) # 4.279, 4.280
assert 1-Q(9,10)*B1>Q(4,1000)

# Independently audit the contributor's planted shift mutation.
# Reflection gives S_wrong(0)=S_right(0)-pi.  The analogous series uses c=j+1/4.
assert Chi-P[0]<Q(-17,20)
Clo,Chi=Clo-P[1],Chi-P[0]
cs=[Q(j)+Q(1,4) for j in range(N)]
a=Q(N)+Q(1,4)
tail=a**-3+Q(1,2)/a**2
assert S(Q(5))[0]>1
wrong_mass_lower=(4-G(Q(4))[1])/P[1]
assert wrong_mass_lower>Q(23,20)
assert 1-Q(4,5)*wrong_mass_lower<Q(2,25)

print('Exact rational planted shift: only the old support claim passes; three numeric predicates fail.')
print('Exact rational WC4: beta=19/25 certifies L=0.93230 with gap >3/1000000.')
print('Optimal positive-length threshold within the mass-only method: (0.93230, 0.93231).')
print('Exact rational WC4: beta=1 certifies L=0.9 with gap >4/1000.')
