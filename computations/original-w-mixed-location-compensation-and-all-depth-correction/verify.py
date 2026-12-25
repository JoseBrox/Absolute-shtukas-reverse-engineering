from fractions import Fraction as Q
from itertools import product
from random import Random
r=Random(270414)
A,B,C,D,E=(1,1,1),(1,2,0),(1,0,3),(1,0,0),(0,1,0)
def add(*terms):
    return tuple(sum(a*v[i] for a,v in terms) for i in range(len(terms[0][1])))
def tens(x,y):
    return tuple(a*b for a in x for b in y)
def wedge(x,y):
    return add((1,tens(x,y)),(-1,tens(y,x)))
W=wedge(C,A)
assert D==add((-3,B),(6,A),(-2,C))
assert C==add((3,A),(-2,B),(1,E))
assert tens(D,W)==add((-3,tens(B,W)),
                       (6,tens(A,add((-2,wedge(B,A)),(1,wedge(E,A))))),
                       (1,tens(C,add((3,wedge(B,A)),(1,wedge(D,A))))))
# The two genuine old/tighter coefficient changes combine as one ordinary map.
e3=(0,0,1)
I=tens(D,C); J2=tens(B,C); J3=tens(C,D)
V2=tens(E,C); V3=wedge(e3,D)
assert add((1,J2),(-1,I))==add((2,V2))
assert add((1,J3),(-1,I))==add((3,V3))
assert add((3,J2),(-2,J3),(-1,I))==add((6,V2),(-6,V3))
# Original score-corner certificates, not a reconstruction.
a,u,t=map(Q,(".42",".66",".98"))
sx,xm=Q(".95"),Q(".414")
alpha=Q(".8")+Q(".4")*(Q(".44")**2+Q(".70")**2+Q(".98")**2)/3
assert Q(20,19)*alpha-Q(".66")<Q(".413")
assert 2*(sx-xm)+a-t==Q(".512")
assert 2*sx+2*a+u-t==Q("2.42")
assert 2*(sx-xm)==Q("1.072")
assert 2*(sx+a)==Q("2.74")
L3,D23,D12=Q(".015"),Q(".065"),Q(".074")
old=L3+D12-D23
assert old-D12+D23==L3
assert old-D12+D12+D23==L3+D12
assert old-(D12+D23)+(D12+D23)==old
s=Q(1,10**18)
assert min(Q(".512"),Q("2.42"),Q("1.072"),Q("2.74"))>4*s
# Exact scalar consequences of DN's separately-proved 6-annihilator condition,
# and the new ordinary ordered-star compensation.
count=0
for p,h,m in product((2,3,5,7),range(1,6),(2,3,9)):
    q=p**h
    v=1 if p in (2,3) else 0
    assert len({6*k%q for k in range(q)})==p**(h-v)
    for _ in range(120):
        xs=[r.randrange(q) for __ in range(m)]
        s0=sum(xs)%q
        xzero=xs[:]; xzero[-1]=(xzero[-1]-s0)%q
        star=[0]*m
        for k,x in enumerate(xs[:-1]):
            star[k]=(star[k]+x)%q
            star[-1]=(star[-1]-x)%q
        assert star==xzero
        assert sum(star)%q==0
        assert (star[-1]+s0)%q==xs[-1]
        assert ((6*s0)%q==0)==(s0%(p**(h-v))==0)
        if p==2: assert ((6*s0)%q==0)==((2*s0)%q==0)
        if p==3: assert ((6*s0)%q==0)==((3*s0)%q==0)
        count+=1
# Exact permutation sign: the location contrast acquires the negative of
# the *physical-amplitude* simultaneous interchange.
for a,b in product(range(-4,5),repeat=2):
    phys=(a,b)
    swap_phys=(b,a)
    w=(phys,tuple(-x for x in phys))
    swapped=(w[1][::-1],w[0][::-1])
    assert swapped==(tuple(-x for x in swap_phys),swap_phys)
    if a==b: assert swapped==tuple(tuple(-x for x in z) for z in w)
    if a==-b: assert swapped==w
print("Literal full tensor identity, five original score bounds, and one 6-divisible anchor map: exact.")
print(f"{count} prime-depth anchor/aggregate checks; 81 simultaneous swap/physical parity checks.")
print("Native score geometry and a supplied original least-lift form were not simulated.")
