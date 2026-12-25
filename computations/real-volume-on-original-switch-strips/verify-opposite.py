from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random

# Exact normalized true BS cut and nuisance margins on the fixed subbox.
d=F(1,48000*1000)
delta=d/200
beta=(10*d+delta/3,10*d+delta/2)
xi=(-delta/1000,delta/1000)
omega=(-3*delta/1000,3*delta/1000)
assert delta<d/100
assert 2*delta<F(1,10)
assert F(66,100)-d-F(44,100)>F(1,10)
assert 2*(F(8,100)-d+F(66,100)-d)>F(1,10)
assert 2*(F(1,2)-5*d)>F(1,10)
assert -3+2*2==1
right_checks=0
for x,b,e,z,sign in product((0,delta),beta,xi,omega,(-1,1)):
    cutoff=10*d+x/2-z-sign*(e+x)
    assert (b>=cutoff)==(x==0 or sign==1)
    if b>=cutoff:
        assert b-cutoff<2*delta
    right_checks+=1

# Only the literal left coefficient reader is equal for the two q values.
q_by_tag=(2,3,7,2,3,7)
assert q_by_tag[2]!=q_by_tag[3]
for q in q_by_tag:
    left=((1,0),(0,1),(1,1),(1,q))
    assert tuple(c[0] for c in left)==(1,0,1,1)
assert (F(13,10)+F(1,10))/2<F(78,100)

# Finite rational threshold-cell control; not numerical evaluation of W.
# Three actual left score slope patterns (labels 1,3,4) and right-pair counts.
A=(F(11,10),F(21,20),F(1))
V=(F(2,5),F(3,8),F(7,16))
N=20
pairs=(0,)+(1,)*(N-2)+(2,)
C=lambda j:A[j]-A[2]
words=Counter({(0,F(0)):1})
for j in pairs:
    choices=((1,A[j]+C(j)),(-1,-V[j]+C(j)),(1,V[j]+C(j)))
    new=Counter()
    for (n,c),mult in words.items():
        for dn,dc in choices:
            new[n+dn,c+dc]+=mult
    words=new
assert sum(words.values())==3**N
threshold=N*F(19,20)
assert all(c<threshold for (n,c) in words if n==0)
knots={(threshold-c)/n for (n,c) in words if n}
ell=next(F(3)+F(i,1000) for i in range(1,100) if F(3)+F(i,1000) not in knots)
gap=min(abs(n*ell+c-threshold) for n,c in words)
assert gap>0
left_radius=gap/(16*N)
moving_error=gap/4
m=sum(mult for (n,c),mult in words.items() if n*ell+c>threshold)
assert m>0
left_checks=0
for n,c in words:
    for shift,err in product((-left_radius,left_radius),(-moving_error,moving_error)):
        base=n*ell+c-threshold
        assert (base>0)==(base+n*shift+err>0)
        left_checks+=1

# Exact global Hilbert splitting for fixed physical dimension, with other
# entries dropped first. Cauchy equality is attained by equal original slots.
rng=Random(27)
hilbert_checks=0
for rank,k0 in product(range(1,6),range(1,7)):
    def norm2(v): return sum(x*x for x in v)
    for k in (k0,2*k0):
        for _ in range(10):
            slots=tuple(tuple(F(rng.randrange(-4,5),7) for _ in range(rank)) for _ in range(k))
            z=tuple(sum(values) for values in zip(*slots))
            extra=sum(norm2(v) for v in slots)-norm2(z)/k
            assert extra==sum(norm2(tuple(a-b for a,b in zip(u,v)))
                              for i,u in enumerate(slots) for v in slots[i+1:])/k
            assert extra>=0
            assert sum(norm2(tuple(a/k for a in z)) for _ in range(k))==norm2(z)/k
            hilbert_checks+=1
    assert (F(1,k0)/F(1,2*k0))**rank==2**rank
print(f"{right_checks} exact actual right margin and nuisance endpoints passed")
print(f"{left_checks} exact finite left-word threshold-cell controls passed")
print(f"{hilbert_checks} exact Hilbert least-splitting and fixed-target volume controls passed")
