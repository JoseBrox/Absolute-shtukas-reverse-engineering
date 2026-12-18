#!/usr/bin/env python3
"""Exact relative root-jet cutoffs and coherent physical root restrictions."""

from itertools import combinations, product


INF = float('inf')


def v2(x):
    return (abs(x)&-abs(x)).bit_length()-1 if x else INF


def monomial(n,power):
    q,r=divmod(power,n)
    return tuple((1<<q) if i==r else 0 for i in range(n))


def add(x,y):
    return tuple(a+b for a,b in zip(x,y))


def scale(x,n):
    return tuple(n*a for a in x)


def sub(x,y):
    return add(x,scale(y,-1))


def eisenstein_depth(n,x):
    return min(n*v2(a)+i for i,a in enumerate(x))


def root_vectors():
    def r(i,j):
        return tuple(int(k==i)-int(k==j) for k in range(1,5))
    return [r(i,j) for i,j in combinations(range(5),2)]


def root_norms(gram,zero):
    out=[]
    for x in root_vectors():
        value=zero
        for i,j in product(range(4),repeat=2):
            if x[i] and x[j]:
                value=add(value,scale(gram[i][j],x[i]*x[j]))
        out.append(value)
    return out


def cutoff_controls():
    cuts=0
    for h in range(1,6):
        m=2**h
        n=m+1
        zero=(0,)*m
        ceil=lambda a,b:(a+b-1)//b
        for A in range(4):
            S=m*A+2*m
            for odd_cycle in range(2):
                values=[]
                for d in range(m):
                    f=(m-d,d+1)
                    c=[ceil(a,n) for a in f]
                    t=[ceil(m*a,n) for a in f]
                    assert [m*x-y for x,y in zip(c,t)]==[d,m-1-d]
                    assert [m*(n*x-y)//n for x,y in zip(c,f)]==[d,m-1-d]
                    g=[[zero for _ in range(4)] for _ in range(4)]
                    for i,j in product(range(2),range(2,4)):
                        g[i][j]=g[j][i]=scale(monomial(m,sum(t)), -1 if i==1 and j==3 else 1)
                    assert sum(t)==m+1
                    g[0][odd_cycle]=g[odd_cycle][0]=monomial(m,m*A+2*t[0])
                    values.append(root_norms(g,zero))
                local=[]
                for left,right in combinations(range(m),2):
                    depth=min(eisenstein_depth(m,sub(x,y)) for x,y in zip(values[left],values[right]))
                    assert depth==S-2*right+odd_cycle*m
                    local.append(depth+1)
                    cuts+=1
                assert max(local)==S-1+odd_cycle*m
    return cuts


def mul(x,y):
    a=[0]*5
    for i,j in product(range(3),repeat=2):
        a[i+j]+=x[i]*y[j]
    for k in (4,3):
        a[k-3]-=a[k]
        a[k-2]-=a[k]
    return tuple(a[:3])


def rv(x):
    return min(map(v2,x))


ONE=(1,0,0)
ZERO=(0,0,0)
X=(0,1,0)
X2=mul(X,X)
X3=mul(X,X2)


def pair(x,y):
    # Coordinates are v, w', z_1, z_2 in this order.
    return add(add(mul(x[0],y[1]),mul(x[1],y[0])),add(mul(x[2],y[2]),scale(mul(x[3],y[3]),2)))


def primitive_controls():
    rooted=[(ZERO,ZERO,ONE,ZERO),(ONE,ZERO,X,ZERO),(ZERO,ONE,X2,ZERO),(ZERO,ZERO,X3,ONE)]
    alpha=[]
    for word in root_vectors():
        a=tuple(tuple(sum(sign*rooted[i][j][k] for i,sign in enumerate(word)) for k in range(3)) for j in range(4))
        assert rv(a[2])==rv(pair(a,a))==0
        alpha.append(a)
    assert len(alpha)==10
    stages=[(1,1,2,2),(0,2,2,2)]
    grams=[]
    for vals in stages:
        basis=[tuple(scale(ONE,1<<vals[i]) if i==j else ZERO for j in range(4)) for i in range(4)]
        grams.append([[pair(a,b) for b in basis] for a in basis])
        for a in alpha:
            depth=max(v-rv(x) for v,x in zip(vals,a))
            assert depth==2
    assert grams[0]==grams[1]
    b,c=rooted[1:3]
    assert rv(sub(mul(pair(b,b),pair(c,c)),mul(pair(b,c),pair(c,b))))==0
    plane_bases=[((scale(X,-2),scale(ONE,2)),(scale(ONE,4),ZERO)),
                 ((scale(ONE,4),ZERO),(ZERO,scale(ONE,4)))]
    smith=[]
    for stage,columns in zip(stages,plane_bases):
        val=[rv(x) for col in columns for x in col]
        d=rv(sub(mul(columns[0][0],columns[1][1]),mul(columns[0][1],columns[1][0])))
        smith.append((min(val),d-min(val)))
        embedding=[]
        for x,y in columns:
            v=(x,y,add(mul(X,x),mul(X2,y)),ZERO)
            assert all(rv(a)>=j for a,j in zip(v,stage))
            embedding.append(tuple(tuple(t//2**j for t in a) for a,j in zip(v,stage)))
        assert any(rv(sub(mul(embedding[0][i],embedding[1][j]),mul(embedding[0][j],embedding[1][i])))==0 for i,j in combinations(range(4),2))
    assert smith==[(1,2),(2,2)]
    # Independently count the two intersections modulo 4, where the whole
    # marked comparison is finite because each source contains 4*T.
    residues=list(product(range(4),repeat=3))
    counts=[]
    for a,b,c,_ in stages:
        counts.append(sum(rv(x)>=a and rv(y)>=b and rv(add(mul(X,x),mul(X2,y)))>=c for x in residues for y in residues))
    assert counts==[8,1]
    return len(alpha),smith,counts


if __name__=='__main__':
    print('exact root cutoff pairs:',cutoff_controls(),'; coherent physical restrictions:',primitive_controls())
