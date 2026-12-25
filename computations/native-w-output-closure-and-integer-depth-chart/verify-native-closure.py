from fractions import Fraction
from itertools import product, combinations

def add(A,B): return tuple(tuple(a+b for a,b in zip(u,v)) for u,v in zip(A,B))
def mul(A,B): return tuple(tuple(sum(a*b for a,b in zip(u,v)) for v in zip(*B)) for u in A)
def sub(A,B): return tuple(tuple(a-b for a,b in zip(u,v)) for u,v in zip(A,B))
def eye(d): return tuple(tuple(int(i==j) for j in range(d)) for i in range(d))
def zeros(d): return tuple((0,)*d for _ in range(d))
def diag(d,i): return tuple(tuple(int(j==k==i) for k in range(d)) for j in range(d))
def apply(A,x): return tuple(sum(a*b for a,b in zip(r,x)) for r in A)
def scale(t,x): return tuple(t*a for a in x)
def axpy(t,x,y): return tuple(t*a+b for a,b in zip(x,y))
def mscale(t,A): return tuple(scale(t,r) for r in A)

maps=0
scores=0
for d in range(3,8):
    I=eye(d)
    zero=zeros(d)
    ei=[diag(d,i) for i in range(d)]
    for k in range(1,9):
        L=tuple(tuple(((i+1)*(j+3)*k)%9-4 if i<j else 0 for j in range(d)) for i in range(d))
        V=add(I,L)
        power=I
        Vinv=I
        for l in range(1,d):
            power=mul(power,L)
            Vinv=add(Vinv,mscale((-1)**l,power))
        assert mul(power,L)==zero and mul(V,Vinv)==mul(Vinv,V)==I
        fi=[mul(V,mul(e,Vinv)) for e in ei]
        assert sum((1 for j in range(1,d+1) for _ in combinations(range(d),j)))==2**d-1
        helper=zero
        for i in range(d):
            assert mul(V,ei[i])==mul(fi[i],V)
            helper=add(helper,mul(fi[i],ei[i]))
            for j in range(d):
                assert mul(fi[i],fi[j])==(fi[i] if i==j else zero)
                assert mul(ei[i],mul(L,ei[j]))==zero or i<j
        assert helper==V
        maps+=1
        # Exact native coefficient identities in a two-flag algebraic control.
        aa=ei[0]
        uu=add(ei[0],ei[1])
        rr=I
        for f in fi[2:]: rr=sub(rr,f)
        for t in range(-6,7):
            x=tuple((t+i)**2-3*i for i in range(d))
            A=apply(aa,x); B=apply(sub(I,aa),scale(2,x))
            C=apply(uu,scale(3,x)); D=apply(sub(I,uu),scale(4,x))
            E=apply(uu,scale(5,x)); F=apply(sub(I,rr),scale(7,x))
            y1=axpy(1,A,axpy(1,B,axpy(1,C,E)))
            y2=axpy(2,A,axpy(1,C,D))
            y3=axpy(1,C,axpy(3,E,F))
            w=apply(rr,y3)
            assert w==axpy(3,E,C) and axpy(-1,w,y3)==F
            assert apply(aa,axpy(-3,y1,axpy(2,y2,w)))==A
            assert axpy(-2,A,apply(uu,y2))==C and axpy(-1,apply(uu,y2),y2)==D
            assert apply(aa,axpy(-1,C,w))==scale(3,apply(aa,axpy(-1,A,axpy(-1,C,y1))))
            scores+=1

paid=0
for h in range(1,5):
    m=3**h
    for p,l in ((1,1),(0,1),(0,0)): # Pi and Lambda on a single direct-split grade.
        S=set(((b+e)%m,(3*e)%m) for b in (range(m) if not p else [0])
              for e in (range(m) if l else [0]))
        H={3*e%m for e in (range(m) if l and not p else [0])}
        assert S=={(x,g) for x,g in product(range(m), repeat=2)
                   if p*(g-3*x)%m==0 and ((1-p)*g)%m in H}
        paid+=m*m

grids=0
for u,v in ((1,4),(1,3),(2,5),(3,5),(4,5)):
    alpha=Fraction(u,v)
    n=(2*v+u-1)//u
    m=(4*v*v)//(u*u)+1
    degree=(u*n+v-1)//v
    assert m*degree*(degree-1)//2>2*n*(n-1)//2
    grids+=1

print(f"two-flag nilpotent orbit controls: {maps}; original forced three-row identities: {scores}")
print(f"exact paid membership comparisons in ordinary reduced split grades: {paid}")
print(f"native 3x2 bin-pair counting bounds: {grids}; no word metric or native rank simulated")
