from itertools import product
from fractions import Fraction as Q
from math import gcd

def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sm(c,a): return tuple(c*x for x in a)
def sub(a,b): return add(a,sm(-1,b))
def ztuple(r,*xs): return tuple(x%r for x in xs)
def reduce(r,*xs): return tuple(ztuple(r,*x) for x in xs)
def synth(A,B,C,D,E,F):
    return add(add(A,B),add(C,E)),add(add(sm(2,A),C),D),add(add(C,sm(3,E)),F)
Z=(0,)*6
ker=un=paid=0
for r in (2,3,4,5,9,11):
    actual=set()
    # Enumerate coefficients of the negative score domains directly:
    # A axes 0,1; B axes 1..5; C axes 0..2; D axes 2..5;
    # E axes 0..4; F spans (1,0,2,1,1,0) and e5.
    U=[(s,t) for s,t in product(range(r),repeat=2) if (2*s-3*t)%r==0]
    for e4,e2 in product(range(r),repeat=2):
        for a1,e1 in U:
            for e3 in range(r):
                if (3*(e3-e4))%r: continue
                a0=3*e4
                A=(a0,a1,0,0,0,0)
                C=(-2*a0,-2*a1,-3*e2+6*e4,0,0,0)
                E=(a0,e1,e2,e3,e4,0)
                B=sm(-1,add(add(A,C),E))
                D=sm(-1,add(sm(2,A),C))
                F=sm(-1,add(C,sm(3,E)))
                row=reduce(r,A,B,C,D,E,F)
                assert reduce(r,*synth(*row))==(Z,Z,Z)
                assert row[1][0]==row[3][0]==row[3][1]==0
                assert row[5]==ztuple(r,*sm(-3*e4,(1,0,2,1,1,0)))
                actual.add(row)
    proposed=set()
    annih=[i for i in range(r) if 3*i%r==0]
    for k0,eta0,xi0 in product(range(r),repeat=3):
        k=sm(k0,(1,0,2,1,1,0))
        pp=(k0,eta0,0,0,0,0)
        xi=(0,0,xi0,0,0,0)
        for t1,t2,t3 in product(annih,repeat=3):
            de=(0,t1,t2,t3,0,0)
            row=reduce(r,sm(3,pp),sub(sub(sub(pp,sm(2,xi)),k),de),
                       add(sm(-6,pp),sm(3,xi)),sm(-3,xi),
                       add(add(sub(sm(2,pp),xi),k),de),sm(-3,k))
            proposed.add(row)
    assert proposed==actual
    four={(A,C,D,F) for A,B,C,D,E,F in actual}
    zero_four={t for t in actual if (t[0],t[2],t[3],t[5])==(Z,)*4}
    assert len(actual)==r**3*gcd(r,3) and len(four)==(r//gcd(r,3))**3
    assert len(zero_four)==gcd(r,3)**4  # 3 torsion dims and raw O-component last digit
    ker+=len(actual);un+=len(four);paid+=len(zero_four)
    l=(0,0,0,0,0,1)
    target=reduce(r,sm(2,l),sm(3,l),l)
    base=reduce(r,Z,sm(2,l),Z,sm(3,l),Z,l)
    assert reduce(r,*synth(*base))==target
    k=(1,0,2,1,1,0)
    p=(1,0,0,0,0,0)
    shift=reduce(r,sm(3,p),sub(p,k),sm(-6,p),Z,add(k,sm(2,p)),sm(-3,k))
    assert shift in actual
    moved=tuple(ztuple(r,*add(v,h)) for v,h in zip(base,shift))
    assert reduce(r,*synth(*moved))==target
    assert (moved[0]==base[0] and moved[5]==base[5])==(r==3)
    if r==9: assert all(t!=Z for t in target)
margins=0
for e,sn,w in product((Q(1,100),Q(1,1000)),(Q(1,9),Q(1,20)),(Q(7,8),Q(9,8))):
    s=e*sn
    tau=w*s-3*e
    da=2*e+s/2
    du=Q(10,17)*da
    assert tau<-Q(183,64)*e and -2*tau-da>3*e and -2*tau-du>4*e
    assert du+4*s<2*e and (12*s+du+4*s)*Q(2,5)<40*e/6
    margins+=1
print(f'{ker} exhaustive original-column zero-output tuple checks in split-frame algebra controls.')
print(f'{un} distinct joint unscaled images; {paid} tested unscaled-zero fibers with native-style paid/overlap gates.')
print('Same literal full (2x,3x,w): circulation unscaled invisible at 3 and visible at 9.')
print(f'{margins} rational sign, overlap and middle-trim margin corners.')
