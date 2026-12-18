
#!/usr/bin/env python3
"""Exact controls for the monic Beal core, native evaluation and cube marks."""
from fractions import Fraction as F
from itertools import product, combinations, permutations
from math import gcd

def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c

def power(a,n):
    b=[1]
    for _ in range(n): b=mul(a,b)
    return b

def mono(d,p):
    return [-p]+[0]*(d-1)+[1]

def residues(f,n):
    d=len(f)-1
    r=[1]+[0]*(d-1)
    out=[]
    for _ in range(n):
        out.append(r)
        r=[0]+r
        lead=r.pop()
        r=[a-lead*b for a,b in zip(r,f)]
    return out

def det(a):
    a=[r[:] for r in a]; n=len(a); old=1; sign=1
    for i in range(n-1):
        if not a[i][i]:
            j=next((j for j in range(i+1,n) if a[j][i]),None)
            if j is None:return 0
            a[i],a[j]=a[j],a[i];sign=-sign
        pivot=a[i][i]
        for j in range(i+1,n):
            for k in range(i+1,n):
                x=a[j][k]*pivot-a[j][i]*a[i][k]
                assert x%old==0
                a[j][k]=x//old
        for j in range(i+1,n):a[j][i]=0
        old=pivot
    return sign*a[-1][-1]

def vp(x,p):
    assert x
    e=0
    while x%p==0:
        x//=p;e+=1
    return e

def modrank(a,p):
    a=[[x%p for x in r] for r in a];i=0
    for k in range(len(a[0])):
        j=next((j for j in range(i,len(a)) if a[j][k]),None)
        if j is None:continue
        a[i],a[j]=a[j],a[i]
        s=pow(a[i][k],-1,p)
        for j in range(i+1,len(a)):
            c=a[j][k]*s%p
            if c:
                for l in range(k,len(a[j])):a[j][l]=(a[j][l]-c*a[i][l])%p
        i+=1
        if i==len(a):break
    return i

def polynomial_controls():
    tests=0
    for p,indices,M,orders in (
        (2,(0,1),2,(1,1)),(2,(0,1,2),1,(2,1,1)),(2,(0,2),2,(2,2)),
        (3,(0,1),2,(2,1)),(3,(1,2),1,(1,2)),(5,(0,1),2,(1,1)),
        (7,(0,1),2,(1,2))
    ):
        E=M*p**max(indices)
        ds=[E//p**i for i in indices]
        fs=[power(mono(d,p),r) for d,r in zip(ds,orders)]
        rank=sum(len(f)-1 for f in fs)
        crt=[list(row) for f in fs for row in zip(*residues(f,rank))]
        assert len(crt)==rank and all(len(row)==rank for row in crt)
        price=vp(det(crt),p)
        direct=sum(orders[i]*orders[j]*ds[j]
                   for i,j in combinations(range(len(ds)),2))
        beal=sum(F(orders[i]*orders[j],p**indices[j])
                 for i,j in combinations(range(len(ds)),2))
        assert price==direct and F(price,E)==beal
        L=gcd(*ds)
        for N in [a for a in range(1,L+1) if L%a==0]:
            coeff=[1]
            for d,r in zip(ds,orders):
                coeff=mul(coeff,power(mono(d*N//L,p),r))
            dim=len(coeff)-1
            mult=[list(row) for row in zip(*residues(coeff,dim+1)[1:])]
            assert vp(det(mult),p)==sum(orders)
            assert modrank(mult,p)==dim-1
            for m in range(1,L//N+1):
                if L%(N*m):continue
                for d in range(-2*m,2*m+1):
                    k,j=(-d)%m,d%m
                    assert k+j== (0 if d%m==0 else m)
        shifted=[M*p**(max(indices)+1-(i+1)) for i in indices]
        assert shifted==ds
        tests+=1
    return tests

def columns(edges):
    result=[]
    for i,j in edges:
        flip=(1<<i)|(1<<j)
        for x in range(16):
            y=x^flip
            if x<y:result.append(tuple(int(z==x or z==y) for z in range(16)))
    return result

def graph_controls():
    ed=list(combinations(range(4),2))
    for a,b in combinations(ed,2):
        m=[list(r) for r in zip(*columns((a,b)))]
        assert modrank(m,2)==modrank(m,3)==12
    tri=((0,1),(0,2),(1,2))
    cols=columns(tri)
    m=[list(r) for r in zip(*cols)]
    assert modrank(m,2)==12 and modrank(m,3)==16
    # Tree plus one triangle edge per complete four-vertex coset gives a
    # determinant of modulus 2, independently proving the four Smith twos.
    seen=set()
    for x in range(16):
        if x in seen:continue
        vertices=sorted((x,x^3,x^5,x^6));seen.update(vertices)
        allowed=[c for c in cols if all(not c[j] for j in range(16) if j not in vertices)]
        assert len(allowed)==6
        assert 2 in [abs(det([[c[j] for c in subset] for j in vertices]))
                     for subset in combinations(allowed,4)]
    assert len(seen)==16
    for perm in permutations(range(4)):
        def relabel(x):
            return sum(((x>>i)&1)<<perm[i] for i in range(4))
        for i,j in ed:
            old={tuple(sorted(relabel(k) for k,u in enumerate(c) if u))
                 for c in columns(((i,j),))}
            new={tuple(k for k,u in enumerate(c) if u)
                 for c in columns(((perm[i],perm[j]),))}
            assert old==new
    return len(list(combinations(ed,2))),len(list(permutations(range(4))))

def obstruction_checks():
    c=0
    for p,gap,n in product((2,3,5,7,11),range(1,6),range(2,25)):
        bound=min(F(1),F(p**gap,n))
        assert bound>F(1,n) and n*bound>1
        c+=1
    return c

if __name__=="__main__":
    print("finite CRT determinant and relative native-dual profiles:",polynomial_controls())
    print("graph pair checks and physical cube permutations:",graph_controls())
    print("constant-root finite precision inequalities:",obstruction_checks())
