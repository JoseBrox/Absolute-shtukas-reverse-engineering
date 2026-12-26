from fractions import Fraction as F
from itertools import product

qs = (2, 3, 7, 2, 3, 7)  # genuine W order: 1+,1-,2+,2-,3+,3-
right = ((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))

def left(q):
    return ((1,0),(0,1),(1,1),(1,q))

def gs(q,s):
    return sum((a+s*b)**2 for a,b in left(q))

def opt(q):
    return -F(1+q,2+q*q)

alpha=gs(7,opt(7))
assert opt(7)==-F(8,51) and alpha==F(89,51)
assert opt(2)==-F(1,2) and gs(2,opt(2))==F(3,2)
assert (qs[3],qs[4],qs[5])==(2,3,7)
assert qs[2]==qs[5]==7 and right[2][1]==right[5][2]==1
assert all(gs(q,F(a,b))==3+2*(1+q)*F(a,b)+(2+q*q)*F(a,b)**2
           for q in set(qs) for a in range(-9,10) for b in range(1,8))
for n in range(1,6):
    cs=[a+opt(7)*b for a,b in left(7)]
    assert sum(__import__('functools').reduce(lambda x,y:x*y,(u*u for u in row),F(1))
               for row in product(cs,repeat=n))==alpha**n

def add(u,v):
    return tuple(a+b for a,b in zip(u,v))

def scale(c,u):
    return tuple(c*a for a in u)

def synth(tup):
    rows=[(0,0) for _ in range(3)]
    for coeff,a in zip(right,tup):
        for i,k in enumerate(coeff):
            rows[i]=add(rows[i],scale(k,a))
    return rows

def ph(s,u): return u[0]+s*u[1]

# One physical coordinate in each indicated crop; include mixed nonzero
# off-target left rows in E,F that cancel only in the original combined row.
for z,b,c,p,w in product(range(-2,3),repeat=5):
    zero=(0,0)
    E=(b,c)
    T=synth((zero,zero,zero,zero,E,(z-3*b,-3*c)))[2]
    W=synth((zero,zero,zero,zero,zero,(w,0)))[2]
    P=synth((zero,zero,zero,(p,0),zero,zero))[1]
    assert (T,W,P)==((z,0),(w,0),(p,0))
    assert 3*ph(opt(7),E)+ph(opt(7),(z-3*b,-3*c))==z
    if c:
        assert 3*ph(opt(3),E)+ph(opt(7),(z-3*b,-3*c))!=z

for e,f in product((F(0),F(1,9),F(1,3),F(1),F(2),F(5)),repeat=2):
    if not e+f: continue
    D=99*e+51*f
    B=36*e+8*f
    s=-B/D
    m=3*(9*e+f)-B*B/D
    assert 9*e*gs(3,s)+f*gs(7,s)==m
    for t in (F(-2),F(-1,5),F(0),F(1,8),F(3)):
        assert 9*e*gs(3,t)+f*gs(7,t)-m==D*(s-t)**2
assert 9*gs(3,-F(22,75))+gs(7,-F(22,75))==F(1282,75)

def scalar_rows(t):
    return [sum(r[i]*a for r,a in zip(right,t)) for i in range(3)]
for u,x,v,p,w in product(range(-2,3),repeat=5):
    z=u+x+v
    assert scalar_rows((-3*u,v,6*u,p,-z-2*u,4*z+w))==[-x,p,z+w]
assert 71-70>0 and (71-70)*(71-1)-4**2==54

print("original exterior dual 89/51; active p 3/2; joint unit caps 1282/75")
print("3,125 whole-row cancellations; hostile separate active duals rejected")
print("35 rational crop pairs; 3,125 signed sections; quadratic majorant exact")
