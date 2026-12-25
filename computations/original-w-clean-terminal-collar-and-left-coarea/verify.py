from fractions import Fraction as F
from itertools import product, permutations

r=F(1,48000*4000)
qtag=(2,3,7,2,3,7)
assert qtag[5]==7 and qtag[1]==3
assert -F(4,3)+F(7,3)==1 and 3*F(7,3)==7
assert 24**2*58<183**2
n_guard=0
for a,t,den,k in product([F(42,100),F(43,100),F(44,100)],
                        [F(95,100),F(97,100),F(98,100)],
                        [64,128,1000],[-1,0,1]):
    delta=r/den
    theta=k*delta/128
    tau=-r+theta
    f,e,g=t+tau,t-tau,t+F(1,5)
    assert f<t-r/8<t+r/8<e<g
    assert a+3*r/2+theta<f
    assert g-t-tau<F(21,100)<F(22,100)
    assert 2*(2-t)>2 and 2*F(66,100)>F(13,10)
    farlo,farhi=t+F(30,100), t+F(31,100)
    assert e<g<farlo<farhi
    assert farlo-t-tau>F(70,100)-F(42,100)
    assert 0<farlo-(a+9*r/8)<farhi-(a+7*r/8)<1
    assert 0<farlo-(t+r/8)<farhi-(t-r/8)<1
    n_guard+=1

def trans(m): return tuple(zip(*m))
def mm(a,b): return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in trans(b)) for row in a)
def add(a,b): return tuple(tuple(x+y for x,y in zip(r,s)) for r,s in zip(a,b))
def sm(c,a): return tuple(tuple(c*x for x in r) for r in a)
def sub(a,b): return add(a,sm(-1,b))
def identity(n): return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
def qf(m,v): return mm(mm(trans(tuple((x,) for x in v)),m),tuple((x,) for x in v))[0][0]
def det(a):
    n=len(a)
    return sum((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
               *prod(a[i][p[i]] for i in range(n)) for p in permutations(range(n)))
def prod(xs):
    k=1
    for v in xs:k*=v
    return k
def inv2(a):
    (x,y),(z,w)=a
    d=det(a)
    return ((F(w,d),F(-y,d)),(F(-z,d),F(x,d)))
def diag2(a,b): return tuple(tuple(a[i][j] if i<2 and j<2 else
                                      b[i-2][j-2] if i>=2 and j>=2 else 0
                                      for j in range(4)) for i in range(4))
def block(a,b,c,d): return tuple(tuple(x)+tuple(y) for x,y in zip(a,b))+tuple(tuple(x)+tuple(y) for x,y in zip(c,d))
def rank3(a):
    if det(a)%3: return 2
    return int(any(x%3 for r in a for x in r))
graphs=0
for u,v in product(range(-2,3),repeat=2):
    a=((u,1),(v,-1))
    b=((1,u+v),(-u,v+2))
    c=((v,u),(1,u-v))
    d=((1,v),)
    gt=add(identity(2),mm(trans(a),a))
    gw=add(add(identity(2),mm(trans(b),b)),add(mm(trans(c),c),mm(trans(d),d)))
    j=add(mm(trans(a),b),c)
    s=sub(gt,mm(mm(j,inv2(gw)),trans(j)))
    ab=(a[0],)
    n=mm(trans(ab),ab)
    assert gt[0][0]>0 and det(gt)>0 and s[0][0]>0 and det(s)>0
    assert sub(gt,s)[0][0]>=0 and det(sub(gt,s))>=0
    assert det(block(gt,j,trans(j),gw))==det(gw)*det(s)
    for x in [(1,-2),(0,1),(3,2)]:
        w=tuple(v[0] for v in mm(sm(-1,mm(inv2(gw),trans(j))),tuple((z,) for z in x)))
        assert qf(block(gt,j,trans(j),gw),x+w)==qf(s,x)
        assert qf(n,x)<=qf(gt,x)
    t=F(6,5)
    test=block(sub(sm(t,gt),n),sm(t,j),sm(t,trans(j)),sm(t,gw))
    l=block(identity(2),mm(j,inv2(gw)),((0,0),(0,0)),identity(2))
    assert mm(mm(l,diag2(sub(sm(t,s),n),sm(t,gw))),trans(l))==test
    graphs+=1

minors=0
for x,y,z,w in product(range(-2,3),repeat=4):
    a=((x,y),(z,w))
    q=rank3(a)
    assert det(add(identity(2),mm(trans(a),a)))>=2**q
    minors+=1

print(f"EI OK: {n_guard} exact guards; clean corridor and genuine far right-word slack.")
print(f"EI OK: {graphs} exact four-block Schur tests and {minors} unit-minor volume controls.")
print("Algebra controls only: no signed physical model or native spectrum evaluated.")
