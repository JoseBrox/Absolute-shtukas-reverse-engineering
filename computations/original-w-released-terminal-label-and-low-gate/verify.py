from fractions import Fraction as Q
from itertools import product
from math import factorial

def atan_poly(x,n):
    return sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(n+1))
pi_lo=16*atan_poly(Q(1,5),7)-4*atan_poly(Q(1,239),8)
pi_hi=16*atan_poly(Q(1,5),8)-4*atan_poly(Q(1,239),7)
assert Q('3.14159')<pi_lo<pi_hi<Q(355,113)
c_lo,c_hi=Q('.39894'),Q('.39895')
assert 2*pi_hi*c_lo**2<1<2*pi_lo*c_hi**2
def Gint(v,n):
    return sum((-1)**k*v**(2*k+1)/Q(2**k*factorial(k)*(2*k+1)) for k in range(n+1))
def Phi_lo(v): return Q(1,2)+c_lo*Gint(v,5)
def Phi_hi(v): return Q(1,2)+c_hi*Gint(v,6)
lo=tuple(map(Q,('.4306','.6743','.9672')))
hi=tuple(map(Q,('.4309','.6747','.9677')))
for l,r,p in zip(lo,hi,(Q(2,3),Q(3,4),Q(5,6))):
    assert Phi_hi(l)<p-Q(1,48000)
    assert Phi_lo(r)>p+Q(1,48000)
assert Q(4,3)*(2*Phi_hi(hi[0])-1)<1
assert hi[2]-lo[2]==Q('.0005')
def g(v): return 2*c_lo*(1+v**2/2-v**4/24+v**6/240-v**8/2688)
def alpha4(a,u,t): return Q(4,3)*(g(a)+g(u)+g(t))
assert alpha4(hi[0],lo[1],hi[2])+2*lo[1]-5*hi[2]-hi[0]-Q('.06')>Q('.0036508')
assert alpha4(hi[0],lo[1],hi[2])+2*lo[1]-5*hi[2]-hi[0]-Q('.061')>Q('.0026508')
assert alpha4(lo[0],lo[1],hi[2])+3*lo[1]-5*hi[2]-Q('.261')>Q('.9077175')
assert (2-Q(4,19))*Q(3,4)-Q(1,4)>0
assert (2-Q(4,19))*Q(3,4)+12-Q(49,8)>0
assert hi[2]-lo[1]-Q('.2')+Q('.001')+Q('.001')<Q('.121')
assert Q('.44')/Q('14.1')>Q('.03') and Q('.46')/Q('3.9')<Q('.12')
assert Q('.99')**2+Q('.12')**2<1 and (6*Q('.12')+Q('.1'))/Q('.99')<1
assert Q('.03')/6>Q(1,500)
assert 16*2*500*4**2==256000
print("exact quantile brackets, narrow high/low score gap, and fixed-depth spectator constants")

bmin=2*Q('.20')+3*Q('.66')-Q('.99')-Q('.2')
assert bmin==Q('1.19')
assert 4*Q('.20')+5*Q('.66')-Q('.98')-2*Q('.99')-Q('.4')==Q('.74')
assert 2*bmin-2*Q('.98')==Q('.42')
assert 2*bmin+Q('.42')-Q('.98')==Q('1.82')
assert 4*Q('.32')+Q('.36')<Q('1.82')
assert Q('.035')+3*Q('.076')-5*Q('.064')<0
assert Q('.035')+Q('.076')-2*Q('.064')==Q('-.017')
assert Q('.035')+2*Q('.076')-3*Q('.064')==Q('-.005')
labelpair=(1,2,3,1,2,3)
cases=0
for js,k,l,v in product((3,4),range(2,6),range(6),range(6)):
    p,q,r=labelpair[js],labelpair[k],labelpair[l]
    ones=sum(z==1 for z in (p,q,r))
    threes=sum(z==3 for z in (p,q,r))+v
    Lu=Q('.035')+ones*Q('.076')-threes*Q('.064')
    if Lu>=0:
        assert v<=4
        if k==2: assert labelpair[l]!=3 and v<=1
        cases+=1
# High j'-2+ and helper pair3, k-3+ requires at least two variable pair1.
assert Q('.035')+Q('.076')-2*Q('.064')<0
assert 2*Q('1.48')>Q('.36')
print(f"original released-label left budgets and incoming loss estimates: {cases} finite ledger controls")

B,A,C,D,E,G=(1,2,0),(1,1,1),(1,0,3),(1,0,0),(0,1,0),(0,0,1)
names=(B,A,C,D,E,G)
dot=lambda u,v:sum(x*y for x,y in zip(u,v))
assert tuple(dot((-2,1,1),c) for c in names)==(0,0,1,-2,1,1)
assert tuple(dot((0,0,1),c) for c in names)==(0,1,3,0,0,1)
def tens(x,y): return tuple(a*b for a,b in product(x,y))
target=tens(D,G)
vals=[tens(B,G),tens(A,G),tens(C,A),tens(C,D),tens(C,E)]
assert target==tuple(sum(c*x for c,x in zip((-3,6,-2,2,2),z)) for z in zip(*vals))
assert tuple(b-e for b,e in zip(B,D))==tuple(2*x for x in E)
rc=0
for p,h in product((2,3,5,7),(1,2,3)):
    scale=p if p==2 else 1
    n=p**h
    reduced=n//scale
    assert (h-(p==2))>=0
    for v in range(n):
        assert (2*v)%n==0 if v%reduced==0 else (2*v)%n!=0
        assert (v%reduced)*(2//scale)%reduced==(2*v%n)//scale
        rc+=1
print(f"literal same-output five-word identity and coefficient-2 layer: {rc} residue controls")
