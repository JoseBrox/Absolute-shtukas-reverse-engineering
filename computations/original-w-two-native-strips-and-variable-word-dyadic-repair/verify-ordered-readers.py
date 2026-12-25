from fractions import Fraction as F
from itertools import product

s0=F(1,48000*100000*100)
zeta=(6+F(1,8))*s0
assert zeta<F(1,1000)
x=F(49,50)**2/2
assert F(398,1000)*(1-x+x*x/2-x*x*x/6)>F(24,100)
lower=F(79,100)+F(8,100)*sum(F(i,100)**2 for i in (42,66,95))
assert lower==F(91116,100000)
assert lower-F(1,100)-F(70,100)-F(7,4)*s0/19>F(20,100)
g=lambda v: F(796,1000)+F(398,1000)*v*v-F(796,24000)*v**4
alpha=sum(g(F(i,100)) for i in (42,66,98))/3
assert alpha==F(111596174603,112500000000)
assert alpha-F(98,100)-F(1,100)-F(5,4)*s0/19>F(19,10000)
print("unchanged compensated F: exact lower and inbound no-bonus bound")

sigma=F(1)
w=F(1,5); f=F(20,100); d=F(32,100)
assert d-w+zeta<F(121,1000)<w<F(279,1000)<2*f+w-d-zeta
assert F(35,1000)+F(76,1000)-2*F(64,1000)<0
assert F(35,1000)+2*F(76,1000)-3*F(64,1000)<0
for N in (20, 33, 99):
    act=(1,0,0,0,0,0,1,0)
    term=(0,1,0,0,0,0,-1,0)
    helping=(0,0,1,1,0,0,0,0)
    vars0=(0,0,N-4,0,N-4,0,0,1)
    threshold=(0,0,1-N,0,1-N,-1,0,0)
    assert tuple(map(sum,zip(act,term,helping,vars0,threshold)))==(1,1,-2,1,-3,-1,0,1)
print("same actual k frame: exact disjoint score strips and true left caps")

B,A,C=(1,2,0),(1,1,1),(1,0,3)
D,E,T=(1,0,0),(0,1,0),(0,0,1)
Cstar,Astar,lo=(-2,1,1),(6,-3,-2),(0,0,1)
dot=lambda u,v:sum(a*b for a,b in zip(u,v))
assert tuple(dot(Cstar,v) for v in (B,A,C,D,E,T))==(0,0,1,-2,1,1)
assert tuple(dot(Astar,v) for v in (B,A,C,D,E,T))==(0,1,0,6,-3,-2)
assert tuple(dot(lo,v) for v in (B,A,C,D,E,T))==(0,1,3,0,0,1)
assert all(-3*b+6*a-e==2*c for e,b,a,c in zip(D,B,A,C))
# Action of high row reader as coefficients of (P_F, P_F rho_0).
assert tuple((6*v[0]-3*v[1],-2*v[2]) for v in (B,A,C,D,E,T))==(
    (0,0),(3,-2),(6,-6),(6,0),(-3,0),(0,-2))
print("literal low and high reads agree on target; ordered high row signs exact")

n=0
for p,h in product((2,3,5,7),(1,2,3)):
    q=p**h
    for v in range(q):
        gate=2*v%q==0
        assert all((6*a-3*b-e)*v%q==0 for e,a,b in zip(D,A,B))==gate
        assert all((b-e)*v%q==0 for e,b in zip(D,B))==gate
        n+=1
print(f"patched primitive gate and literal repair: {n} exact residue controls")
