#!/usr/bin/env python3
"""Exact finite controls for elliptic-picard-kummer-smith.md.

Uses rational tangent identities, integer divisor/Picard residues, and
integer evaluation matrices reduced modulo an explicit prime power.
Does not search for algebraic points, Galois automorphisms or periods.
"""
from fractions import Fraction as F
from itertools import product
from math import factorial

def simplex(n, d):
    if n == 0:
        yield ()
        return
    for j in range(d+1):
        for tail in simplex(n-1, d-j):
            yield (j,*tail)

def order(x,p):
    assert x
    e=0
    while x%p==0:
        e+=1
        x//=p
    return e

def newton_factor(n,p):
    # Finite direct factorial valuation, independent of geometric matrices.
    return order(factorial(n),p)

def rows(nodes,ind):
    a=[]
    for chi,v,w in nodes:
        a.append([chi**i*v**j*w**k for i,j,k in ind])
    return a

def smith_mod(matrix,p,k=24):
    modulus=p**k
    a=[[x%modulus for x in row] for row in matrix]
    m,n=len(a),len(a[0])
    result=[]
    for i in range(min(m,n)):
        candidates=[(order(a[j][l],p),j,l) for j in range(i,m)
                    for l in range(i,n) if a[j][l]]
        if not candidates:
            break
        e,u,v=min(candidates)
        a[i],a[u]=a[u],a[i]
        for row in a:
            row[i],row[v]=row[v],row[i]
        factor=p**e
        inverse=pow(a[i][i]//factor,-1,modulus)
        for row in a[i+1:]:
            assert row[i]%factor==0
            scale=row[i]//factor*inverse%modulus
            for j in range(i,n):
                row[j]=(row[j]-scale*a[i][j])%modulus
            assert row[i]==0
        result.append(e)
    return result

def tangent_and_picard():
    nt=nr=0
    for t in (F(2),F(-2),F(3),F(5,3),F(-7,3),F(1,4),F(-1,2)):
        x=t
        y=t*(t+1)
        f=x*(x+1)*(x+t*t)
        fp=3*x*x+2*(1+t*t)*x+t*t
        assert y and y*y==f
        slope=fp/(2*y)
        assert slope==t+1
        # Weierstrass duplication, independent of the tangent divisor.
        X=slope*slope-(1+t*t)-2*x
        Y=slope*(x-X)-y
        assert (X,Y)==(0,0)
        nt+=1
    for n in range(2,65):
        raw=[(a,b) for a,b in product(range(n),repeat=2)
             if 2*a%n==0 and 4*b%n==0]
        pic={(a,b) for a,b in raw if (2*(2*a//n)+4*b//n)%4==0}
        expected={(0,0)}
        if n%2==0:
            expected.add((n//2,n//2))
        assert pic==expected
        nr+=len(raw)
    return nt,nr

def legendre_bit(r,p):
    v=pow(r%p,(p-1)//2,p)
    assert v in (1,p-1)
    return int(v!=1)

def alternating_node(n,p):
    pos=[r for r in range(1,p) if not legendre_bit(r,p)]
    neg=[r for r in range(1,p) if legendre_bit(r,p)]
    order_in_residues=[r for pair in zip(pos,neg) for r in pair]
    return p*(n//(p-1))+order_in_residues[n%(p-1)]

def expected_product(ind,exponents,p):
    return sorted(sum(e*n+newton_factor(n,p) for e,n in zip(exponents,w))
                  for w in ind)

def expected_odd(ind,p):
    ans=[]
    for a,b,c in ind:
        q=a//(p-1)
        ans.append(q+newton_factor(q,p)+newton_factor(b,p)+newton_factor(c,p))
    return sorted(ans)

def shared_profiles():
    count=0
    branches=0
    for d,D in product((3,5,6,10,15,30,105,210),range(5)):
        support=[p for p in (3,5,7) if d%p==0]
        eta=int(d%2==0)
        eps=sum(p%4==3 for p in support)%2
        iota=int(len(support)%2==0)
        ind=list(simplex(3,D))
        odd={p:[] for p in (3,5,7,11)}
        dyadic=[]
        for alpha in ind:
            x,a=alpha[2],alpha[1]
            t=x*(x+1)//2
            b=alpha[0]+iota*a+eta*t+eps*x
            dyadic.append((1+2*x,a,b))
            odd_sign=0
            for p in odd:
                place=int(iota and p==support[0])
                chi=alternating_node(alpha[place],p)
                u,w=(alpha[j] for j in range(3) if j!=place)
                odd[p].append((chi,u,w))
                if p in support:
                    odd_sign ^= legendre_bit(chi,p)
            assert b%2==(eta*t+eps*x+odd_sign)%2
            branches+=1
        assert smith_mod(rows(dyadic,ind),2)==expected_product(ind,(1,0,0),2)
        count+=1
        for p,grid in odd.items():
            assert smith_mod(rows(grid,ind),p)==expected_odd(ind,p)
            count+=1
    return count,branches

def slices():
    n=0
    for d,D,c in product((1,3,5),range(5),(0,1)):
        ind=list(simplex(3,D))
        if d==3:
            nodes=[(1-2*c+4*x+2*b,a,b) for x,a,b in ind]
            assert all(b%2==(((chi-1)//2)+c)%2 for chi,a,b in nodes)
            steps=(2,0,0)
        else:
            nodes=[(1+2*x,a,c+2*b) for x,a,b in ind]
            steps=(1,0,1)
        assert smith_mod(rows(nodes,ind),2)==expected_product(ind,steps,2)
        n+=1
    for e,c in product((0,1),repeat=2):
        ind=list(simplex(3,2))
        pts=[(1+2*x,a,2*b+x*(x+1)//2+e*x+c)
             for x,a,b in simplex(3,4)]
        assert smith_mod(rows(pts,ind),2)==[0]*4+[1]*5+[4]
        n+=1
    return n

def cross_prime():
    local4={(a,(u+2*v)%4) for a,u,v in product(range(4),repeat=3)}
    local3={(a,(u+2*v)%3) for a,u,v in product(range(3),repeat=3)}
    joint={(a,(u+2*v)%12) for a,u,v in product(range(12),repeat=3)
           if u%2==0}
    assert (0,1) in local4 and (0,0) in local3
    assert not any(a%4==0 and b%4==1 and a%3==b%3==0 for a,b in joint)
    assert len(joint)==72


def several_blocks():
    profiles=branches=0
    controls=(
        ((15,21),(3,5),((1,1),(1,0))),
        ((6,10),(3,5),((1,0),(0,1))),
        ((30,21),(3,5),((1,1),(1,0))),
        ((15,35,77),(3,5,7),((1,1,0),(0,1,1),(0,0,1))),
    )
    for ds,piv,u in controls:
        r=len(ds)
        primes=[3,5,7,11,13]
        leftovers=[p for p in primes if p not in piv]
        c=[sum(d%p==0 for p in leftovers)%2 for d in ds]
        eps=[sum(p%4==3 and d%p==0 for p in primes)%2 for d in ds]
        eta=[int(d%2==0) for d in ds]
        for D in range(4 if r==2 else 3):
            indices=list(simplex(2*r+1,D))
            grids={p:[] for p in [2,*primes]}
            for alpha in indices:
                x=alpha[0]
                b=tuple(sum(row[j]*alpha[1+r+j] for j in range(r))
                        +(c[i]+eps[i])*x+eta[i]*x*(x+1)//2
                        for i,row in enumerate(u))
                grids[2].append((1+2*x,*alpha[1:1+r],*b))
                odd_chi={}
                for p in primes:
                    k=(1+r+piv.index(p)) if p in piv else 0
                    q=alternating_node(alpha[k],p)
                    odd_chi[p]=q
                    grids[p].append((q,*(v for i,v in enumerate(alpha) if i!=k)))
                expected=tuple((eps[i]*x+eta[i]*x*(x+1)//2+
                          sum(legendre_bit(odd_chi[p],p) for p in primes
                              if d%p==0))%2 for i,d in enumerate(ds))
                assert tuple(v%2 for v in b)==expected
                branches+=1
            for p,g in grids.items():
                if p==2:
                    predicted=sorted(alpha[0]+sum(newton_factor(v,2) for v in alpha)
                                     for alpha in indices)
                else:
                    predicted=sorted((alpha[0]//(p-1))+
                                     newton_factor(alpha[0]//(p-1),p)+
                                     sum(newton_factor(v,p) for v in alpha[1:])
                                     for alpha in indices)
                matrix=[[monomial(point,alpha) for alpha in indices] for point in g]
                assert smith_mod(matrix,p)==predicted
                profiles+=1
    return profiles,branches

def monomial(point,alpha):
    val=1
    for x,v in zip(point,alpha):
        val*=x**v
    return val


def core_grid(r,bottom,degree):
    """Weighted difference simplex with actual integer representatives."""
    h=1+r+len(bottom)
    for t in simplex(h,2*degree):
        x,*z=t
        if x+2*sum(z)>2*degree:
            continue
        yield (1+2*x,*z[:r],*(2*v+(x*(x+1)//2 if d==2 else 0)
                              for v,d in zip(z[r:],bottom)))

def nested_core(r,bottom,D):
    """Select rows modulo twice the entire lattice, independently by indices."""
    h=1+r+len(bottom)
    labels=[]
    points=[]
    stages=[]
    for degree in range(D+1):
        ind=list(simplex(h,degree))
        grid=list(core_grid(r,bottom,degree))
        matrix=[[monomial(u,m) for m in ind] for u in grid]
        full=sum(smith_mod(matrix,2))
        doubled=[[2*x for x in row] for row in matrix]
        existing=[[monomial(u,m) for m in ind] for u in points]
        idx=sum(smith_mod(doubled+existing,2))
        assert idx==full+len(ind)-len(existing) # prior basis stays independent
        for u,row in zip(grid,matrix):
            if len(existing)==len(ind):
                break
            new_idx=sum(smith_mod(doubled+existing+[row],2))
            if new_idx<idx:
                assert new_idx==idx-1 and u not in points
                idx=new_idx
                points.append(u)
                existing.append(row)
        assert len(points)==len(ind) and sum(smith_mod(existing,2))==full
        labels.extend(v for v in ind if sum(v)==degree)
        stages.append(tuple(zip(labels,points)))
    return stages

def dependent_controls():
    controls=(
        ((3,),(2,),(3,),((1,),)),
        ((15,),(1,),(3,),((1,),)),
        ((3,5),(2,),(3,5),((1,0),(0,1))),
        ((15,21),(2,),(3,5),((1,1),(1,0))),
    )
    checked=nrows=0
    for top,bottom,piv,u in controls:
        s=len(top)
        ds=top+bottom
        r=len(ds)
        h=1+r+len(bottom)
        eps=[sum(p%4==3 and d%p==0 for p in (3,5,7))%2 for d in top]
        eta=[int(d%2==0) for d in top]
        for D in range(3):
            stages=nested_core(r,bottom,D)
            primes=(3,5,7)
            nodes={p:[] for p in (2,*primes)}
            for beta in simplex(s,D):
                for alpha,point in stages[D-sum(beta)]:
                    x=(point[0]-1)//2
                    label=alpha+beta
                    c=[0]*s
                    for p in primes:
                        place=h+piv.index(p) if p in piv else 0
                        chi=alternating_node(label[place],p)
                        nodes[p].append((chi,*(v for j,v in enumerate(label)
                                               if j!=place)))
                        if p not in piv:
                            for i,d in enumerate(top):
                                c[i]+=int(d%p==0)*legendre_bit(chi,p)
                    b=tuple(sum(row[j]*beta[j] for j in range(s))+
                            c[i]+eps[i]*x+eta[i]*x*(x+1)//2
                            for i,row in enumerate(u))
                    nodes[2].append(point+b)
                    for i,d in enumerate(top):
                        direct=eps[i]*x+eta[i]*x*(x+1)//2+sum(
                            legendre_bit(nodes[p][-1][0],p) for p in primes if d%p==0)
                        assert b[i]%2==direct%2
                    nrows+=1
            ind=list(simplex(h+s,D))
            assert len(nodes[2])==len(ind)
            free=list(simplex(s,D))
            product_grid=[point+v for point in core_grid(r,bottom,D) for v in free]
            actual=smith_mod([[monomial(point,m) for m in ind] for point in nodes[2]],2)
            expected=smith_mod([[monomial(point,m) for m in ind] for point in product_grid],2)
            assert actual==expected
            checked+=1
            for p in primes:
                matrix=[[monomial(point,m) for m in ind] for point in nodes[p]]
                expected=sorted((m[0]//(p-1))+
                                newton_factor(m[0]//(p-1),p)+
                                sum(newton_factor(v,p) for v in m[1:]) for m in ind)
                assert smith_mod(matrix,p)==expected
                checked+=1
    return checked,nrows

if __name__=="__main__":
    print(f"rational tangents and raw Picard candidates: {tangent_and_picard()}")
    print(f"shared Smith comparisons and rowwise gluing checks: {shared_profiles()}")
    print(f"fixed-character profiles: {slices()}")
    cross_prime()
    print(f"multi-block profiles and joint sign checks: {several_blocks()}")
    print(f"dependent-support Smith profiles and joint sign checks: {dependent_controls()}")
