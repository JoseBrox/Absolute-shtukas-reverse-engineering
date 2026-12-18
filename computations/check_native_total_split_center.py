"""Exact rank tables for total split-center rigidity's one-U counterexample."""
from fractions import Fraction as F
from itertools import product

rows=list(product((-1,1),repeat=3))
n=len(rows)
i=rows.index((1,1,-1))
j=rows.index((-1,-1,1))


def basis(k):
    return [int(l==k) for l in range(n)]


def flag(values, graph=False):
    y=[]
    for k,v in enumerate(values):
        b=basis(k)
        if graph and k==i:
            b[j]+=1
        y.append((v,b))
    jumps=sorted({s for s,_ in y},reverse=True)
    return [(s-jumps[m+1],[v for t,v in y if t>=s])
            for m,s in enumerate(jumps[:-1])]


def rank(cols):
    r=0
    A=[list(map(F,z)) for z in zip(*cols)]
    for j in range(len(cols)):
        k=next((k for k in range(r,len(A)) if A[k][j]),None)
        if k is None:
            continue
        A[k],A[r]=A[r],A[k]
        for k in range(r+1,len(A)):
            mult=A[k][j]/A[r][j]
            if mult:
                for h in range(j,len(cols)):
                    A[k][h]-=mult*A[r][h]
        r+=1
        if r==len(A):
            break
    return r


def cov(A,B):
    return sum(u*v*(F(len(a)+len(b)-rank(a+b),n)-F(len(a)*len(b),n*n))
               for u,a in A for v,b in B)


def test(p):
    c,t=18*p/17,16*p/17
    vals=[c*(x+y)+t*d for x,y,d in rows]
    assert vals[i]-vals[j]==40*p/17>0
    U,V=flag(vals),flag(vals,True)
    bx=flag([x for x,y,d in rows])
    by=flag([y for x,y,d in rows])
    J=flag([x+y for x,y,d in rows])
    N=flag([x+F(y,2) for x,y,d in rows])
    D=flag([F(d,2) for x,y,d in rows])
    Cp=flag([x+F(y+d,2) for x,y,d in rows])
    Cm=flag([x+F(y-d,2) for x,y,d in rows])
    base_var=2*c*c+t*t
    assert cov(U,U)==cov(V,V)==base_var
    assert cov(Cp,Cp)==cov(Cm,Cm)==F(3,2)
    assert cov(Cp,Cm)==1 and cov(Cp,bx)==cov(Cm,bx)==1
    assert cov(Cp,J)==cov(Cm,J)==F(3,2)
    prod=lambda a: F(9,10)*cov(U,a)+F(1,10)*cov(V,a)
    assert prod(bx)==prod(by)==p and prod(J)==2*p
    assert prod(N)==3*p/2 and prod(D)==8*p/17
    assert prod(Cp)==2*p and prod(Cm)==p
    assert prod(Cp)-prod(N)-prod(D)==p/34
    vals[i],vals[j]=vals[j],vals[i]
    grad=flag(vals)
    assert F(9,10)*cov(U,D)+F(1,10)*cov(grad,D)==p/2
    assert 2*p-base_var>0


for p in (F(2,5),F(13,32),F(5,12)):
    test(p)
assert 3**5<2**8 and 3**9>2**14
print("All total center comparisons, genuine rank carry defect and quotient readout checked.")
