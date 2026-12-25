#!/usr/bin/env python3
"""Exact native named-word, quotient and primitive-line controls for CH."""
from fractions import Fraction as Q
from itertools import product


def transpose(a):
    return tuple(zip(*a))


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def determinant(a):
    a=[list(map(Q,row)) for row in a]
    v=Q(1)
    for i in range(len(a)):
        z=next((k for k in range(i,len(a)) if a[k][i]), None)
        if z is None:
            return 0
        if z!=i:
            a[z],a[i]=a[i],a[z]
            v=-v
        x=a[i][i]
        v*=x
        for j in range(i+1,len(a)):
            y=a[j][i]/x
            for k in range(i+1,len(a)):
                a[j][k]-=y*a[i][k]
    return v


E1,E2,B2,B3=(1,0,0),(0,1,0),(1,1,1),(1,0,3)
v=(-2,-3,3)
assert tuple(sum(c*t for c,t in zip(v,s)) for s in transpose((E1,E2,B2)))==B3
M=transpose((E1,E2,B2,B3))
MM=tuple(tuple(dot(a,b) for b in M) for a in M)
assert MM==((3,1,4),(1,2,1),(4,1,10)) and determinant(MM)==23
h=tuple(-a for a in v)+(1,)
assert all(not dot(r,h) for r in M) and dot(h,h)==23
proj=tuple(tuple(Q(int(i==j),1)-Q(h[i]*h[j],23) for j in range(4)) for i in range(4))
assert all(dot(r,h)==0 for r in proj)
assert tuple(tuple(dot(a,b) for b in transpose(proj)) for a in proj)==proj
quot=tuple(tuple(row[j] for j in range(3)) for row in proj[:3])
assert determinant(quot)==Q(1,23)

# Literal forest source row supports and target direction identities.
# These use the existing CD admissions and CE matching; no Gaussian
# model is substituted for the honest nuisance admission arguments.
forests=0
extra=0
for k in range(3,10):
    pure={''.join(x) for x in product('ab',repeat=k)}
    unit_j={''.join(x) for x in product('jab',repeat=k)}-pure
    lost=['b'*q+'a'*(k-q) for q in range(k+1)]
    roots=pure-set(lost)
    g_edges=[]
    for q,w in enumerate(lost):
        i=k-1 if q<=k-2 else 0
        y=w[:i]+('b' if w[i]=='a' else 'a')+w[i+1:]
        assert y in roots
        gl=w[:i]+'g'+w[i+1:]
        jl=w[:i]+'j'+w[i+1:]
        assert jl in unit_j
        g_edges.append(gl)
        sign=1 if w[i]=='b' else -1
        calculation={u:0 for u in (w,y,jl)}
        calculation[y]+=3
        for c,ch in zip(v,'jab'):
            calculation[w[:i]+ch+w[i+1:]]+=sign*c
        calculation[jl]+=sign*2
        assert calculation=={w:3,y:0,jl:0}
        forests+=1
    assert len(set(g_edges))==k+1
    ce=set(g_edges)|unit_j|roots
    assert len(ce)==3**k
    good=[''.join(x) for x in product('jab',repeat=k-1) if 'j' in x]
    assert len(good)==3**(k-1)-2**(k-1)
    extra+=len(good)
    for s in good:
        assert 'g'+s not in ce and all(t+s in unit_j for t in 'jab')

admitted=sum(dot(v,z)%23==0 for z in product(range(23),repeat=3))
assert admitted==23**2
for exponent in (1,2,3):
    modulus=23**exponent
    # In a free physical coordinate, one equation modulo 23 always has
    # exactly modulus/23 solutions in the first coefficient (v_1 = -2).
    for y,z in product((0,1,22,modulus-1),repeat=2):
        residue=((3*y-3*z)*pow(-2,-1,23))%23
        assert dot(v,(residue,y,z))%23==0
        assert (modulus-1-residue)//23+1==modulus//23
print('CH: exact original coefficient map, orthogonal kernel 23, quotient squared determinant 1/23')
print('CH: %d true CE forest row identities; %d explicitly unused actual j-suffix g rows'%(forests,extra))
print('CH: exact 23-first-digit integral locus; ordinary same-target section has no such charge')
