#!/usr/bin/env python3
"""Exact controls for multivariate cyclotomic sign ranks and a coupled witness."""
from itertools import product
from math import comb, factorial, prod
from fractions import Fraction

def index(n,d):
    return [v for v in product(range(d+1),repeat=n) if sum(v)<=d]

def val(a,p):
    assert a
    e=0
    while a%p==0:
        a//=p
        e+=1
    return e

def bit(a,p):
    return int(pow(a%p,(p-1)//2,p)!=1)

def rank(A,p):
    A=[list(map(lambda t:t%p,row)) for row in A]
    n=len(A[0])
    row=0
    for col in range(n):
        pivot=next((i for i in range(row,len(A)) if A[i][col]),None)
        if pivot is None:
            continue
        A[row],A[pivot]=A[pivot],A[row]
        inv=pow(A[row][col],-1,p)
        for i in range(row+1,len(A)):
            coeff=A[i][col]*inv%p
            if coeff:
                A[i][col:]=[(x-coeff*y)%p for x,y in zip(A[i][col:],A[row][col:])]
        row+=1
        if row==n:
            break
    return row

def unit_node(n,p):
    u,r=divmod(n,p-1)
    return 1+r+p*u

def unit_g(n,p):
    a=n//(p-1)
    return a+val(factorial(a),p)

def odd_normal_row(chi,t,ind,p):
    upto=max(x[0] for x in ind)
    base=[1]
    x=1
    for n in range(upto):
        x*=chi-unit_node(n,p)
        div=p**unit_g(n+1,p)
        assert not x%div
        base.append(x//div)
    return [base[n]*prod(comb(b,j) for b,j in zip(t,a)) for n,*a in ind]

def expected_sign_rank(p,k,D):
    h=(p-1)//2
    return sum(min(h,max(0,min(p-1,D-sum(a)-(p-1)*i+1)))
               for a in index(k,D) for i in range(D+1))

def exact_det(A):
    A=[list(map(Fraction,row)) for row in A]
    z=1
    for j in range(len(A)):
        i=next((i for i in range(j,len(A)) if A[i][j]),None)
        if i is None:
            return 0
        if i!=j:
            A[j],A[i]=A[i],A[j]
            z=-z
        c=A[j][j]
        z*=c
        for i in range(j+1,len(A)):
            u=A[i][j]/c
            A[i][j:]=[x-u*y for x,y in zip(A[i][j:],A[j][j:])]
    assert z.denominator==1
    return int(z)

def matrix(points,A):
    return [[prod(x**i for x,i in zip(pt,a)) for a in A] for pt in points]

def coupled_example():
    # E=Q(sqrt(6)), visible positive Kummer constant 15. The base fixes
    # s3+xi_-1+xi_2, and observes b=xi_-1+s3+s5=xi_2+s5.
    D=2
    A=index(2,D)
    def chars(points):
        both=[]
        for chi,b in points:
            X=(chi-1)//2
            xi1=X%2
            xi2=(X*(X+1)//2)%2
            both.append((xi1^xi2,(b%2)^xi2))
        return both
    naive=[(1+2*i,b) for i,b in A]
    real=[(1+2*(0,3,2)[i],b) for i,b in A]
    assert val(exact_det(matrix(naive,A)),2)==val(exact_det(matrix(real,A)),2)==6
    assert tuple(map(sum,zip(*chars(naive))))==(1,3)
    assert tuple(map(sum,zip(*chars(real))))==(3,3)
    for c,p in enumerate((3,5)):
        templates=[(unit_node(i,p),b) for i,b in A]
        if p==5:
            # χ index appears with node multiplicities 3,2,1: choose
            # signs (+,-,-) for balance 3+3, with distinct unit residues.
            templates=[((1,2,3)[i],b) for i,b in A]
            assert tuple(bit(x,p) for x in (1,2,3))==(0,1,1)
        else:
            assert sum(bit(chi,p) for chi,b in templates)==2
            # Need 3 of each sign, attainable by switching the phase-zero
            # singleton to the opposite unit next lift (fiber after translation).
            templates=[(chi,b) for chi,b in templates]
            i=templates.index((unit_node(2,p),0))
            templates[i]=(unit_node(3,p),0)
        assert sum(bit(chi,p) for chi,b in templates)==3
        assert rank([odd_normal_row(chi,(b,),A,p) for chi,b in templates],p)==6
        assigned=[None]*6
        for s in (0,1):
            ix=[i for i,v in enumerate(chars(real)) if v[c]==s]
            vals=[(chi,b) for chi,b in templates if bit(chi,p)==s]
            assert len(ix)==len(vals)
            for j,v in zip(ix,vals):
                assigned[j]=v
        assert None not in assigned
        assert rank([odd_normal_row(chi,(b,),A,p) for chi,b in assigned],p)==6

if __name__=="__main__":
    controls=0
    for p,k,D in product((3,5,7,11),(1,2),range(5)):
        A=index(k+1,D)
        R=expected_sign_rank(p,k,D)
        for s in (0,1):
            rows=[odd_normal_row(r+p*z,t,A,p) for z,*t in index(k+1,D)
                  for r in range(1,p) if bit(r,p)==s]
            assert rank(rows,p)==R
            controls+=1
    for p,D in product((5,7,11,13,19),range(100)):
        n=p-1
        assert sum(min(i%n,n-i%n) for i in range(1,D+2))>=D+1
    coupled_example()
    print(f"{controls} exact localized sign ranks; 500 exact half-slack checks; six-row coupled E=Q(sqrt(6)) example")
