#!/usr/bin/env python3
"""Exact BH interval, conductor and original physical-counting controls."""
from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm, isqrt

b=Q(1,48000)
s=b/1000
assert (Q(2,3)-2*b)/(Q(5,2)+2*b)>Q(1,4)
assert (Q(2,3)+2*b)/(Q(5,2)-2*b)<Q(1,3)
assert Q(5,24)-3*b>b
assert Q(2,3)*(b-5*s)/5>b/8
assert Q(2,5)*Q(15,4)==Q(3,2)
assert 2*Q(22,7)*3<25
for N in (2,3,7,100,10_000):
    rad=s/(4*(N-1))
    flo=(N*Q(78,100)-s)/(N-1)-Q(7,10)-rad
    fhi=(N*Q(178,100)-s)/(N-1)-Q(3,5)+rad
    assert 0 < flo < fhi < 3
print("exact full-band, filler, root derivative and rank margins passed")

def get_y(x, marks, vals):
    for i in range(len(marks)-1):
        p,q=marks[i:i+2]
        if p<=x<=q:
            return vals[i]+(vals[i+1]-vals[i])*(x-p)/(q-p)
    raise ArithmeticError(x)

def get_x(y, marks, vals):
    for i in range(len(vals)-1):
        p,q=vals[i:i+2]
        if p<=y<=q:
            return marks[i]+(marks[i+1]-marks[i])*(y-p)/(q-p)
    raise ArithmeticError(y)

def code(x, u, v):
    return gcd(3 if x<=u else 0,1 if x>=v else 0)

def test_depth(g,p,h):
    m=p**h
    return m//gcd(m,g)

curves=0
grids=0
cells=0
caps=0
for pieces,rates in product(((0,1,2,3,4),(0,1,5,6,9),(0,10,19,20,21)),
                           ((Q(13,50),Q(4,13),Q(3,11),Q(7,22)),
                            (Q(31,100),Q(7,24),Q(5,18),Q(13,43)))):
    marks=[b*Q(t,pieces[-1]) for t in pieces]
    vals=[Q(0)]
    for j,k in enumerate(rates):
        vals.append(vals[-1]+k*(marks[j+1]-marks[j]))
    dense=sorted(set(marks+[b*Q(j,16) for j in range(17)]+
                     [b-s*j for j in (20,13,9,7,5,4,3,2,1)]))
    for a in (3*s/4,s,5*s/4):
        t0=get_x(vals[-1]-a,marks,vals)
        def tau(t):
            return a+get_y(t,marks,vals)-vals[-1]
        assert tau(t0)==0 and tau(0)<0<tau(b)
        mm=b+a-t0
        assert 4*a<mm<5*a
        u_minus=-tau(0)
        assert t0-u_minus>Q(2,3)*(b-5*s)
        curves+=1
        for stride,start in product((1,2,3,5,9),range(3)):
            chosen=sorted(set([0,b]+dense[start::stride]))
            w=max(y-x for x,y in zip(chosen,chosen[1:]))
            triples=[(t,t-tau(t),t+tau(t)) for t in chosen]
            pos=[(u,v) for t,u,v in triples if tau(t)>0]
            islands=[(t0,pos[0][0])]
            islands.extend((v,u) for (_,v),(u,_) in zip(pos,pos[1:]) if v<u)
            assert all(t0<=l<=r<=t0+min(3*a,Q(5,2)*w) for l,r in islands)
            bounds=sorted(set([-b,2*b,t0,b+a,u_minus]+[y for t,u,v in triples for y in (u,v)]))
            for x1,x2 in zip(bounds,bounds[1:]):
                x=(x1+x2)/2
                g=1
                for _,u,v in triples:
                    g=lcm(g,code(x,u,v))
                want=1 if x>=b+a else (3 if x<=t0 or any(l<x<r for l,r in islands) else 0)
                assert g==want
                if x<=t0:
                    for t,u,v in triples:
                        if x>u:
                            assert tau(t)<0 and x>=v
                if x>=b+a:
                    assert all(x>=v for _,_,v in triples)
                for p,h in product((2,3,7),range(1,5)):
                    length=test_depth(g,p,h)
                    assert length==(p**h if g==1 else p**(h-(p==3)) if g==3 else 1)
                    caps+=1
                cells+=1
            grids+=1
print(f"{curves} rational balance controls, {grids} finite meshes, {cells} exact interval cells, {caps} coefficient/depth controls passed")

R=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
qs=(2,3,7,2,3,7)
cols=[[x*y for x in r for y in l] for r,q in zip(R,qs)
      for l in ((1,0),(0,1),(1,1),(1,q))]
G=[[sum(c[i]*c[j] for c in cols) for j in range(6)] for i in range(6)]
targets=((1,0,1,0,1,0),(1,0,0,0,3,0),(0,0,0,0,1,0))
rows=[[Q(x) for x in G[i]+[c[i] for c in targets]] for i in range(6)]
det=1
for j in range(6):
    p=rows[j][j]; det*=p
    rows[j]=[x/p for x in rows[j]]
    for k in range(6):
        if k!=j:
            v=rows[k][j]
            rows[k]=[x-v*y for x,y in zip(rows[k],rows[j])]
assert det==116871536
assert tuple(sum(c[i]*rows[i][6+k] for i in range(6)) for k,c in enumerate(targets))==(
    Q(4160763,29217884),Q(7203509,14608942),Q(2765979,29217884))
print("three unrestricted original full coefficient quotients passed")

def add(x,y):
    return tuple(a+b for a,b in zip(x,y))
def sc(k,x):
    return tuple(k*a for a in x)
def dot(x):
    return sum(a*a for a in x)
def output(v):
    return tuple(tuple(sum(R[k][i]*v[k][j] for k in range(6)) for j in range(6))
                 for i in range(3))

n=0
zero=(0,)*6
for k,l in product(range(-4,5),repeat=2):
    # J on the original AP20d internal A: primitive projector onto first axis
    # along the genuine marked complement in this finite control.
    J=lambda u:(u[0]+k*u[1]+l*u[2],0,0)
    def p(u):
        j=J(u)
        return add(j,sc(-1,u))+j
    frob=sum(dot(p(tuple(int(i==j) for i in range(3)))) for j in range(3))
    kap=isqrt(frob)+1
    for a,b,c in product(range(-2,3),repeat=3):
        d=(0,)*3+(a,0,0)
        u=(0,b,0)
        z=(0,)*3+u
        pp=p(u)
        late=(0,)*3+(0,0,c)
        v=(sc(-3,pp),add(z,sc(-1,pp)),sc(6,pp),zero,
           add(d,sc(-2,pp)),add(sc(3,z),late))
        assert output(v)==(add(d,z),zero,add(sc(3,add(d,z)),late))
        assert all(isinstance(x,int) for h in v for x in h)
        upper=(10+49*kap**2+(1+kap)**2)*(dot(d)+dot(z))+dot(late)
        assert sum(dot(x) for x in v)<=upper
        n+=1
print(f"{n} exact original marked integral section and fixed-counting norm controls passed")
