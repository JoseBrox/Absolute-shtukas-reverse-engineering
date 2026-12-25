from fractions import Fraction as F
from itertools import product

s0=F(1,48000*100000*100)
delta0=100*s0
zeta=(6+F(1,8))*s0
w=F(1,5)
B=F(148,100)
G=(F(0),F(8,100),F(36,100))
assert zeta<F(1,1000)
assert G[1]<min(w-zeta,B)
assert G[2]<min(B+w-zeta,2*B)
assert F(32,100)-w+zeta<F(121,1000)<w<F(279,1000)<w+F(40,100)-F(32,100)-zeta
assert F(84,100)-w>delta0/2
print("resource credit margins and all genuine DI guards: exact")

L3,D12,D23=F(35,1000),F(76,1000),F(64,1000)
delta={1:D12,2:F(0),3:-D23}
low=[]
for p in (1,2,3):
    low.append(tuple(max([n for n in range(5) if L3-D23+delta[p]+delta[k]-n*D23>=0],default=-1) for k in (1,2,3)))
assert tuple(low)==((1,0,-1),(0,-1,-1),(-1,-1,-1))
high=tuple(min(n for n in range(5) if L3-2*D23+delta[p]+n*D12>=0) for p in (1,2,3))
assert high==(1,2,3)
assert all(G[p-1]-n*B<=-B for p,n in enumerate(high,1))
assert L3+D12-2*D23==F(-17,1000)
assert L3+2*D12-3*D23==F(-5,1000)
print("actual left resource counts under every helper class: exact")

g=lambda v:F(796,1000)+F(398,1000)*v*v-F(796,24000)*v**4
alpha1=sum(g(F(v,100)) for v in (42,66,98))/3
alpha2=sum(g(F(v,100)) for v in (42,70,95))/3
assert alpha1-F(98,100)-F(1,100)-F(5,4)*s0/19>F(19,10000)
assert alpha2+F(42,100)-2*F(70,100)-F(1,100)-F(5,4)*s0/19>F(21,10000)
print("original compensated Gaussian estimates: exact rational lower bounds")

e1,e2,e3=(1,0,0),(0,1,0),(0,0,1)
b1,b2,b3=(1,2,0),(1,1,1),(1,0,3)
# Each pair gives coefficients of (P_F, P_F rho_0) in the actual helper row.
assert tuple((-3*v[0]+2*v[1],v[2]) for v in (b1,e1,b2,e2,b3,e3))==(
    (1,0),(-3,0),(-1,1),(2,0),(-3,3),(0,1))
assert all(-3*x+6*y-z==2*t for x,y,z,t in zip(b1,b2,e1,b3))
n=0
for p,h in product((2,3,5,7),range(1,4)):
    q=p**h
    for v in range(q):
        gate=(2*v)%q==0
        assert all((x-z)*v%q==0 for x,z in zip(b1,e1))==gate
        n+=1
print(f"original mixed helper row and dyadic replacement: {n} exact residue controls")
