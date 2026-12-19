#!/usr/bin/env python3
"""Ordinary finite graph comparisons on the actual CP403 square."""
from itertools import combinations, product
from math import inf
from sympy import Matrix, diag
from sympy.matrices.normalforms import hermite_normal_form

def matrix(tails):
    return Matrix([[d if j==i else 1 if j==(i+1)%4 else 0
                    for j in range(4)] for i,d in enumerate(tails)])

def val(x,p):
    x=abs(int(x))
    if not x:return inf
    k=0
    while x%p==0:x//=p;k+=1
    return k

def minor_table(M,p):
    return [(I,J,val(M.extract(J,I).det(),p) if I else 0)
            for k in range(min(M.rows,M.cols)+1)
            for I in combinations(range(M.cols),k)
            for J in combinations(range(M.rows),k)]

def gain(t,n,m):
    return min(v+sum(d for j,d in enumerate(n) if j not in I)+sum(m[i] for i in J)
               for I,J,v in t)

def divtest(M,p,n,m):
    N=max(n,default=0);q=p**N
    return sum(all(p**mi*sum(M[i,j]*x[j]*p**(N-n[j]) for j in range(M.cols))%q==0
                   for i,mi in enumerate(m))
               for x in product(*(range(p**nj) for nj in n)))

def defect(M,p,a,b):
    D=diag(*(p**bi for bi in b))
    return val(hermite_normal_form(D.row_join(M*diag(*(p**ai for ai in a)))).det(),p)

M=matrix((2,2,2,1)); other=matrix((1,2,2,2)); singular=matrix((1,1,1,1))
assert list(map(abs,(M.det(),other.det(),singular.det())))==[7,7,0]
profiles=0
for p in (2,3,7):
    for mat in (M,other,singular):
        t=minor_table(mat,p)
        for n in ((0,0,0,0),(1,1,1,1),(2,0,1,0),(0,2,0,1),(0,1,1,1)):
            for m in ((0,0,0,0),(2,0,2,2),(0,0,1,1),(0,2,1,0),(1,0,0,2)):
                assert p**gain(t,n,m)==divtest(mat,p,n,m)
                profiles+=1
        for I,J,v in t:
            n=tuple(2*(j in I) for j in range(4))
            m=tuple(2*(i not in J) for i in range(4))
            assert min(2,gain(t,n,m))==min(2,v)
    for J in combinations(range(4),2):
        a=(2,2,1,1);b=tuple(1+(j in J) for j in range(4))
        reached={tuple(sum(M[j,k]*z for k,z in zip((2,3),(u,v)))%p for j in J)
                 for u,v in product(range(p),repeat=2)}
        d=defect(M,p,a,b)
        assert len(reached)*p**d==p**6
        if J==(1,2):assert d==4
        if J==(2,3):assert d==(5 if p==2 else 4) and ((1,0) in reached)==(p!=2)
    for b in product(range(3),repeat=4):
        assert defect(M,p,(0,0,0,0),b)==defect(other,p,(0,0,0,0),b)==(min(1,*b) if p==7 else 0)
assert tuple(M*Matrix([0,0,0,1]))==(0,0,1,1)
assert (Matrix([[-8,4,-2,1]])*Matrix([0,0,1,1]))[0]%7!=0
t=minor_table(M,2)
assert gain(t,(0,2,0,0),(2,0,2,2))==1
assert gain(t,(0,0,2,0),(2,0,2,2))==0
t=minor_table(M,7)
assert gain(t,(1,1,1,1),(0,0,0,0))==1
for i in range(4):
    assert gain(t,tuple(0 if i==j else 2 for j in range(4)),(0,0,0,0))==0
for a,b in [((0,1,1,2),(3,4,3,5)),((0,1,1,2),(2,4,3,5)),
            ((3,2,0,1),(4,2,3,4)),((2,2,2,2),(3,3,3,3))]:
    assert defect(M,7,a,b)-defect(M,3,a,b)==int(min(b)>max(a))
def path_check(p,a,b,x,y):
    # CP403 positive chart, odd p only.
    d=(2,2,2,1); N=max((*a,*b)); modulus=p**N
    m=min(range(4),key=b.__getitem__); r=(m+1)%4
    vertices=[(r+j)%4 for j in range(4)]
    alpha={r:1}; beta={r:0}
    for i,j in zip(vertices,vertices[1:]):
        alpha[j]=-d[i]*alpha[i]
        beta[j]=y[i]-d[i]*beta[i]
    e=val(7,p)
    rhs=y[m]-d[m]*beta[m]
    if rhs%p**min(e,b[m]):return False
    anchors=[(vertices.index(i), ai, pow(alpha[i], -1, modulus)*(x[i]-beta[i]))
             for i,ai in enumerate(a) if ai]
    if b[m]>e:
        anchors.append((0,b[m]-e,pow(-7//p**e,-1,modulus)*(rhs//p**e)))
    return all((v-w)%p**min((c,d0,*(b[vertices[t]] for t in range(min(i,j),max(i,j)))))==0
               for (i,c,v),(j,d0,w) in combinations(anchors,2))

for p in (3,7):
    for a,b in [((1,1,0,1),(1,1,1,1)),((0,1,1,0),(1,0,1,1))]:
        images={(tuple(x[i]%p**a[i] for i in range(4)),
                 tuple(int(y[i])%p**b[i] for i in range(4)))
                for x in product(range(p),repeat=4) for y in [M*Matrix(x)]}
        for z in range(p):
            x=(z,0,z,0); y=(0,z,0,z)
            assert path_check(p,a,b,x,y)==((
                tuple(x[i]%p**a[i] for i in range(4)),
                tuple(y[i]%p**b[i] for i in range(4))) in images)
assert path_check(7,(2,2,0,0),(1,2,1,2),(0,7,0,0),(0,0,0,0))
assert not path_check(7,(2,2,0,0),(2,1,1,2),(0,7,0,0),(0,0,0,0))
print(f'PASS: {profiles} direct graph profiles, labelled-minor isolation, paired positive caps and output-only alias')
