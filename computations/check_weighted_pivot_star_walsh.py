"""Exact divided tests in the wrapped and unwrapped star coefficient lanes."""
from fractions import Fraction as F
from itertools import product
from math import comb

m = 12
def embed(a):
    return (F(a),)+(F(0),)*6
def plus(a,b):
    return tuple(x+y for x,y in zip(a,b))
def times(a,b):
    c = [F(0)]*7
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y:
                    c[(i+j)%7] += m**((i+j)//7)*x*y
    return tuple(c)
def sumc(xs):
    a=embed(0)
    for x in xs:
        a=plus(a,x)
    return a
one=embed(1)
U=(F(0),F(1))+(F(0),)*5
def pw(a,n):
    x=one
    for _ in range(n):
        x=times(x,a)
    return x
assert times(U,pw(U,6))==embed(m)
Z=(embed(0),)*7
ONE=(one,)+(embed(0),)*6
def e(j): return tuple(embed(i==j) for i in range(7))
def add(a,b): return tuple(plus(x,y) for x,y in zip(a,b))
def scale(k,a): return tuple(times(embed(k),x) for x in a)
def mult(k,a): return tuple(times(k,x) for x in a)
def sub(a,b): return add(a,scale(-1,b))
def mul(a,b):
    return tuple(sumc(times(embed(comb(n,j)),times(a[j],b[n-j])) for j in range(n+1)) for n in range(7))
def log(w):
    a=[embed(0)]
    for n in range(1,7):
        a.append(plus(w[n],sumc(times(embed(-comb(n-1,j)),times(w[j],a[n-j])) for j in range(1,n))))
    return tuple(a)
def exp(v):
    a=[one]
    for n in range(1,7):
        a.append(sumc(times(embed(comb(n-1,j)),times(a[j],v[n-j])) for j in range(n)))
    return tuple(a)
def forward(w): return sub(scale(6,w),log(w))
def psi(q):
    w=Z
    for _ in range(3):
        w=scale(F(1,5),add(q,sub(log(w),w)))
    assert forward(w)==q
    return log(w)
def ipsi(ell): return forward(sub(exp(ell),ONE))
def total(xs):
    a=Z
    for x in xs:
        a=add(a,x)
    return a
def obs(Q, fibers, corrected):
    x=[psi(q) for q in Q] if corrected else Q
    y=[total(x[j] for j in fiber) for fiber in fibers]
    return [ipsi(y0) for y0 in y] if corrected else y
def red(x,n): return x.numerator*pow(x.denominator,-1,n)%n
def first(q,n): return next((i for i,a in enumerate(q) if any(red(x,n) for x in a)),7)
def supported(q): return {i for a in q for i,x in enumerate(a) if x}
f2=((2,),(0,1),(3,))
f3=((3,),(0,1,2))
r2=lambda q,s: (q,q,q,s)
r3=lambda q,s: (q,q,q,q)
rb=lambda q,s: (q,s,q,s)
fb=((2,),(3,),(0,1))
q0=add(e(2),e(3))
checks=0
for a,b,c in product(range(-1,2),repeat=3):
    q=total([scale(a,e(2)),scale(b,e(3)),scale(c,e(4))])
    for lam in (U,embed(m)):
        x=mult(lam,q); y=scale(-1,x); x2=mul(x,x); x3=mul(x2,x)
        assert ipsi(psi(x))==x
        rep=[]
        for r,fn,fs in ((2,r2,f2),(3,r3,f3)):
            old=obs(fn(x,Z),fs,False)
            new=obs(fn(x,Z),fs,True)
            calc=total([scale(F(6*comb(r,2),25),x2),scale(F(6*(5*comb(r,3)-comb(r,2)),625),x3)])
            assert old[0]==new[0]==x and sub(new[1],old[1])==calc
            for p,h in product((2,3),range(1,11)):
                assert (first(old[1],p**h)==7)==(first(new[1],p**h)==7)
                checks+=1
            if q==q0:
                rep.append((r,calc))
        assert obs(rb(x,y),fb,False)==[x,y,Z]
        assert obs(rb(x,y),fb,True)==[x,y,scale(F(-6,25),x2)]
        iota=ipsi(scale(-1,psi(x)))
        effect=sub(iota,y)
        assert effect==sub(scale(F(6,25),x2),scale(F(36,625),x3))
        assert obs(rb(x,iota),fb,True)==[x,iota,Z]
        if q==q0:
            if lam==U:
                assert supported(effect)=={2,3} and supported(iota)=={1,2,3}
                assert supported(obs(rb(x,y),fb,True)[2])=={2}
            for p,h in product((2,3),range(1,11)):
                if lam==embed(m):
                    for r,calc in rep:
                        bnd=(6,6) if p==2 else (3,4) if r==2 else (4,5)
                        want=7 if h<=bnd[0] else (5 if p==3 and h<=bnd[1] else 4)
                        assert first(calc,p**h)==want
                    assert first(effect,p**h)==(7 if h<= (6 if p==2 else 3) else 5 if p==3 and h==4 else 4)
                else:
                    assert first(effect,p**h)==(7 if h<= (2 if p==2 else 1) else 5 if p==3 and h==2 else 4)
            if lam==embed(m):
                for r,calc in rep:
                    fs=f2 if r==2 else f3; fn=r2 if r==2 else r3
                    unit_delta=sub(obs(fn(q,Z),fs,True)[1],scale(r,q))
                    wrong=sub(calc,mult(lam,unit_delta))
                    assert first(wrong,2**4)==7 and first(wrong,2**5)==4
                    h3=3 if r==2 else 4
                    assert first(wrong,3**(h3-1))==7 and first(wrong,3**h3)==5
for p,r,fn,fs,v in ((2,2,r2,f2,2),(3,3,r3,f3,1)):
    for h in range(1,9):
        x=scale(m*p**max(h-v-1,0),q0)
        old=obs(fn(x,Z),fs,False); new=obs(fn(x,Z),fs,True)
        assert (first(old[0],p**h),first(new[0],p**h)) == ((2,2) if h>v else (7,7))
        assert first(old[1],p**h)==first(new[1],p**h)==7
def E(x): return sub(scale(F(6,25),mul(x,x)),scale(F(36,625),mul(mul(x,x),x)))
for p,j,h in ((2,4,7),(3,3,4)):
    x,y=scale(m,e(2)),scale(m,e(j))
    assert first(sub(E(add(x,y)),add(E(x),E(y))),p**h)==2+j
    a,b=E(scale(m,q0)),scale(m,E(q0))
    assert first(b,p**(5 if p==2 else 3))==(4 if p==2 else 5)
    assert first(sub(b,a),p**(5 if p==2 else 3))==(4 if p==2 else 5)
print(checks,"literal/corrected kernel controls; wrapped/unwrapped defects, weighted shortcuts, and retained graph passed")
