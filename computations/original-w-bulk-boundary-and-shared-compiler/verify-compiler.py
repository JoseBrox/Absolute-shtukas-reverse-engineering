#!/usr/bin/env python3
"""Independent exact controls for the shared complement/guard compiler."""
from itertools import product
from random import Random
from sympy import Matrix, eye, zeros
from sympy.matrices.normalforms import hermite_normal_form as hnf

def eqrow(n,x):
    r=[0]*n
    for i,a in x:r[i]=a
    return r
def compiler(m,g):
    n=4*m+4+g;y=4*m;M=[]
    for i in range(m):
        z=4*i
        M.extend([eqrow(n,((z,1),(z+1,-1))),eqrow(n,((z,1),(z+2,-1),(z+3,-1)))])
    M.append(eqrow(n,((y,1),(y+1,-1))))
    M.append(eqrow(n,tuple((4*i,1) for i in range(m))+((y,-1),(y+2,-1),(y+3,-1))))
    for i in range(g):M.append(eqrow(n,((y,1),(y+4+i,-1))))
    M.append(eqrow(n,((y,1),)))
    return Matrix(M)
checks=0
for m,g in product(range(1,13),range(8)):
    L=compiler(m,g)
    d=(eye(L.rows)+L*L.T).det(method='domain-ge')
    expected=2**g*((3*g+17)*11**m+6*m*(g+5)*11**(m-1))
    assert L.rows==2*m+3+g and L.cols==4*m+4+g
    assert d==expected<6*3**g*(m+4)*12**m
    old_const=(20*3**(2*g+2))**m*(1+m)
    assert d<old_const and L.rows+L.cols<=m*(12+4*g)+1
    checks+=1
print('Exact integer coefficient-Gram constants:',checks)

def bez(a,b):
    s,t,u,v=1,0,0,1
    while b:
        q,a,b=a//b,b,a%b;s,u=u,s-q*u;t,v=v,t-q*v
    return (a,s,t) if a>=0 else (-a,-s,-t)
def kernel_read(A,B):
    for i in range(A.rows):
        n=A.cols
        if n==0:break
        row=[int(A[i,j]) for j in range(n)]
        if not any(row):continue
        U=eye(n)
        for j in range(1,n):
            if not row[j]:continue
            g,s,t=bez(row[0],row[j])
            x,y=U[:,0],U[:,j]
            U[:,0]=s*x+t*y; U[:,j]=-(row[j]//g)*x+(row[0]//g)*y
            row[0],row[j]=g,0
        A=A*U[:,1:];B=B*U[:,1:]
        assert not any(A[i,j] for j in range(A.cols))
    return hnf(B)

def compile_domains(L,domains):
    d=domains[0].rows; widths=[U.cols for U in domains]
    A=zeros((L.rows-1)*d,sum(widths));B=zeros(d,sum(widths))
    start=0
    for j,U in enumerate(domains):
        end=start+U.cols
        for i in range(L.rows-1):
            if L[i,j]:A[i*d:(i+1)*d,start:end]=L[i,j]*U
        if L[-1,j]:B[:,start:end]=L[-1,j]*U
        start=end
    return kernel_read(A,B)

rng=Random(17075)
fits=reversed_grades=alien=0
for m,seed in product((1,2,3),range(6)):
    d=2*m+7
    I=eye(d)
    T=I.copy()
    for j in range(d):
        for i in range(j):
            if rng.randrange(4)==0:T[i,j]=rng.randrange(-3,4)
    for guard in (True,False):
        aa=[1+i for i in range(m+1)]
        bb=[m+2+i for i in range(m)]
        f=[m+4+i for i in range(m)]
        e=[d-i for i in range(m)]
        if not guard:
            # Off-grade endpoint reversal: irrelevant to the true witnesses.
            aa[1]=bb[0]+1
            reversed_grades+=1
        a,cap=0,min(2*m+2,d)
        domains=[];E=zeros(d,0)
        for i in range(m):
            domains.extend((I[:,:e[i]],T[:,f[i]:],I[:,:aa[i+1]],I[:,bb[i]:]))
            cols=T[:,f[i]:e[i]]
            overlap=list(range(aa[i+1],bb[i]))
            sel=zeros(d,d)
            for k in range(a,cap):sel[k,k]=1
            E=E.row_join(kernel_read(cols.extract(overlap,list(range(cols.cols))),sel*cols))
        domains.extend((I[:,:cap],I[:,a:],I[:,:a],I[:,cap:]))
        raw=compile_domains(compiler(m,1),domains+[I if guard else zeros(d,0)])
        if guard: assert raw==hnf(E)
        else:
            assert raw.cols==0
            loose=compile_domains(compiler(m,0),domains)
            alien+=loose.cols>0
        fits+=1
assert alien
print('Exact ordinary guarded compiler profiles:',fits,'; off-grade reversal controls:',reversed_grades,'; unguarded leakage cases:',alien)
print('Scope: exact coefficient and finite-guard controls, not native W rank measurements.')
