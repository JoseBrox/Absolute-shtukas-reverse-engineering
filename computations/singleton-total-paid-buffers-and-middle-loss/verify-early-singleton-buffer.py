from itertools import product
from fractions import Fraction as Q

def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sm(c,a): return tuple(c*x for x in a)
def sub(a,b): return add(a,sm(-1,b))
def mod(a,r): return tuple(x%r for x in a)
def blocks(x):
    a,b,c,d,e=x
    # f0=e0, f1=e1+e0, f2=e2, f3=e3-e1-2e0, f4=e4.
    return a-b+d,b+d,c,d,e
def Pi(x):
    return (blocks(x)[0],0,0,0,0)
def middle(x):
    a,b,_,_,_=blocks(x)
    return (a+b,b,0,0,0)
def M(x): return (x[0],0,0,x[3],x[4])
def rows(A,B,C,D,E,F):
    return add(add(A,B),add(C,E)),add(sm(2,A),add(C,D)),add(add(C,sm(3,E)),F)

moduli=(2,4,8,3,9,27,81,5,25,7)
zero=(0,)*5
w=(0,0,0,0,1)
full=last=noncomm=0
for r in moduli:
    for k in range(r):
        x=(0,0,0,k,0)
        p=middle(x)
        y=(sm(2,x),sm(3,x),w)
        got=False
        for a,e in product(range(r),repeat=2):
            A,E=(a,0,0,0,0),(e,0,0,0,0)
            C=sm(-3,E)  # y3 has only the independently forced e4 row.
            D=sub(sub(y[1],sm(2,A)),C)
            if mod(middle(D),r)!=zero:
                continue
            B=sub(sub(sub(y[0],A),C),E)
            if mod(Pi(B),r)==zero:
                assert tuple(mod(t,r) for t in rows(A,B,C,D,E,w))==tuple(mod(t,r) for t in y)
                assert all(M(t)==t for t in (A,B,C,D,E,w))
                got=True
                break
        miss=sub(p,M(p))
        want=mod(sm(3,miss),r)==zero
        assert got==want
        if want:
            delta=sub(miss,Pi(miss))
            E=add(sm(-1,p),delta)
            B=sub(sm(2,sub(x,p)),delta)
            assert mod(sm(3,delta),r)==zero
            assert mod(Pi(B),r)==zero
            assert all(mod(sub(t,M(t)),r)==zero for t in (E,B,sm(3,p),sm(3,sub(x,p))))
            assert tuple(mod(t,r) for t in rows(zero,B,sm(3,p),sm(3,sub(x,p)),E,w))==tuple(mod(t,r) for t in y)
            if mod(Pi(miss),r)!=zero:
                assert mod(Pi(sub(sm(2,sub(x,p)),miss)),r)!=zero
                noncomm+=1
        full+=1
        if mod(sm(3,x),r)==zero:
            E=Pi(x)
            B=sub(x,E)
            assert mod(Pi(B),r)==zero
            assert M(E)==E and M(B)==B
            assert tuple(mod(t,r) for t in rows(zero,B,zero,zero,E,zero))==tuple(mod(t,r) for t in (x,zero,sm(3,x)))
            last+=1

geometry=0
# Rational corner controls only; no simulated native score data.
for width,kappa,d0,lo,hi in product((Q(1,99),Q(1,80)),(Q(1,3),Q(3,2)),(Q(-5),Q(2)),(Q(2,5),Q(9,20)),(Q(3,5),Q(5,8))):
    d1=d0+width
    beta=(d1+lo/kappa)/2
    assert (d0+lo/kappa)/2<=beta
    assert lo<=kappa*(2*beta-d0)<hi
    middle_left=hi+Q(1,50)
    assert beta<(d0+middle_left/kappa)/2
    geometry+=1
assert full==171 and last==18 and noncomm==8 and geometry==32
print(f'{full} exact full-row modular membership tests; {last} restored last-layer repairs')
print(f'{noncomm} witnesses needing the earlier correction to the dropped component')
print(f'{geometry} rational shelf margin corners; literal (2x,3x,w) target unchanged')
