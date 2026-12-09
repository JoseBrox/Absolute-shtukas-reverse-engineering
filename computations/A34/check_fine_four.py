"""Exact local linear systems for divisibility in the discrete primal fine group.

Local Tate and Kummer routines follow CB73 and CB77 at main f9d3f3b.
The 35 binary unknowns are ordered by monomial, then by S-unit.
"""


from fractions import Fraction
from itertools import product
from math import comb, prod


U = (-1, 2, 3, 5, 7, 17, 43)
LAM=Fraction(96,215)
PLACES={3:(LAM,(0,1,1,0)),5:(1/LAM,(0,1,1,-1)),
        7:(1-LAM,(1,0,0,1)),17:(1-LAM,(1,0,0,1)),43:(1/LAM,(0,1,1,-1))}


def sym4(g, mod):
    a,b,c,d = g
    return [[sum(comb(4-j,s)*comb(j,t)*a**(4-j-s)*c**s*b**(j-t)*d**t
                 for s in range(5-j) for t in range(j+1) if s+t==i) % mod
             for j in range(5)] for i in range(5)]

def punit(a,p):
    a=Fraction(a)
    def split(t):
        k=0
        while t%p==0:
            t//=p
            k+=1
        return k,t
    k,n=split(a.numerator)
    l,d=split(a.denominator)
    return (k-l,n*pow(d,-1,p)%p)

def local_char(u,p,t):
    vu,eu = punit(u,p); vt,et=punit(t,p)
    assert vt==1
    return int(pow((eu*pow(et,-vu,p)) % p,(p-1)//2,p)!=1),vu%2


def unit_log(x,p):
    g=next(g for g in range(2,p) if len({pow(g,k,p) for k in range(p-1)})==p-1)
    return next(k for k in range(p-1) if pow(g,k,p)==x%p)

def qkummer(d,p,t):
    v,u=punit(d,p)
    vt,ut=punit(t,p)
    assert vt==1
    return unit_log(u*pow(ut,-v,p)%p,p),v

def matrix(p):
    rows=[[int(i==j)*(p**(5-j)-1) for j in range(5)] for i in range(5)]
    return rows+[[(comb(j,i)*2**(j-i) if i<=j else 0)-int(i==j)
                  for j in range(5)] for i in range(5)]

def allowed_parameter(p,t,B):
    la,mu=1290,25585
    a,b,c,d=B                               # change from marked to Tate
    # Tate diagonal Frobenius, expressed in the global basis, modulo scalar splitting twist.
    det=a*d-b*c
    G=tuple(x//det*((p-1)//2)%2 for x in (a*d,b*d,-a*c,-b*c))
    s,y,x=[local_char(u,p,t)[0] for u in (-1,mu,la)]
    return G[1]==y and G[2]==x and G[0]^G[3]==s

def dyadic_unit(d):
    v=0
    while d%2==0:d//=2;v+=1
    s,b=next((s,b) for s,b in product(range(2),range(8)) if ((-1)**s*5**b-d)%32==0)
    return s,v,b


def add_conditions(matrix,rhs,zcols,M):
    A=[[x%M for x in row] for row in matrix]
    v=[x%M for x in rhs]
    z=zcols.copy()
    t=0
    while t<len(A) and t<len(A[0]):
        cs=[(A[i][j]&-A[i][j],i,j) for i in range(t,len(A)) for j in range(t,len(A[i])) if A[i][j]]
        if not cs:break
        d,i,j=min(cs)
        A[t],A[i]=A[i],A[t];v[t],v[i]=v[i],v[t];z[t],z[i]=z[i],z[t]
        for row in A:row[t],row[j]=row[j],row[t]
        u=pow(A[t][t]//d,-1,M)
        A[t]=[(a*u)%M for a in A[t]]
        v[t]=v[t]*u%M
        if v[t]%d:return [1<<35]
        for i in range(t+1,len(A)):
            u=A[i][t]//d
            A[i]=[(a-u*b)%M for a,b in zip(A[i],A[t])]
            v[i]=(v[i]-u*v[t])%M
            if u%2:z[i]^=z[t]
        t+=1
    eq=[]
    for y,rs in zip(v[t:],z[t:]):
        if y%(M//2):return [1<<35]
        eq.append(rs|((y//(M//2))<<35))
    return eq

def packed(change,values):
    return [sum((change[i][j]*values[l]%2)<<(7*j+l) for j in range(5) for l in range(7)) for i in range(5)]

def vals(w,change,fun):
    return [sum(change[i][2*j]*fun(d) for j,d in enumerate(w)) for i in range(5)]

def two(w):
    B=sym4((0,1,1,0),4)
    A=[];v=[];z=[]
    for g,a,b in ((-1,0,0),(5,1,0),(1,2,0),(1,0,1)):
        def fun(d):
            ss,vv,h=dyadic_unit(d)
            return ss*((g-1)//2)+vv*a+h*b
        t=a+b
        mat=sym4((g,2*t,0,1),8)
        A.extend([[g*mat[i][j]-int(i==j) for j in range(5)] for i in range(5)])
        v.extend(2*x for x in vals(w,B,fun))
        z+=packed(B,[fun(s) for s in U])
    return add_conditions(A,v,z,8)

def solve(rows):
    piv={}
    for rs in rows:
        mask=rs&((1<<35)-1)
        while mask:
            i=mask.bit_length()-1
            if i not in piv:
                piv[i]=rs
                break
            rs ^= piv[i]
            mask=rs&((1<<35)-1)
        if not mask and rs:return None
    wit=0
    for i,rs in sorted(piv.items()):
        if ((rs&wit).bit_count()^(rs>>35))&1:wit|=1<<i
    return tuple(prod(u for l,u in enumerate(U) if wit>>(7*j+l)&1) for j in range(5))


def odd_options(w,p,M=32):
    cusp,B=PLACES[p];C=sym4(B,4);out=set()
    for sign,fu,iu in product((1,-1),(1,3),(1,3)):
        t=sign*cusp/16
        if not allowed_parameter(p,t,B):continue
        rhs=[];z=[]
        for i,u in enumerate((fu,iu)):
            fun=lambda d:u*qkummer(d,p,t)[i]
            rhs.extend(M//4*x for x in vals(w,C,fun))
            z+=packed(C,[fun(s) for s in U])
        out.add(canon(add_conditions(matrix(p),rhs,z,M)))
    return sorted(out)

def canon(rows):
    piv={}
    for rs in rows:
        mask=rs&((1<<35)-1)
        for i in sorted(piv,reverse=True):
            if (mask>>i)&1:
                rs^=piv[i]
                mask=rs&((1<<35)-1)
        if mask:
            i=mask.bit_length()-1
            for j in piv:
                if (piv[j]>>i)&1:piv[j]^=rs
            piv[i]=rs
        elif rs:return (1<<35,)
    return tuple(piv[i] for i in sorted(piv))

def variants(w,M=32):
    eq=two(w)+[1<<7,1<<21]
    systems={canon(eq)}
    for p in (3,5,7,43,17):
        opts=odd_options(w,p,M)
        systems={canon(base+case) for base in systems for case in opts}
        systems.discard((1<<35,))
        if not systems:break
    return p,systems


if __name__ == "__main__":
    for modulus in (16,32,64):
        survivors = set()
        for e in product(range(2),repeat=4):
            w=(17**e[0]*119**e[3], 15**e[1]*714**e[2], 15**e[1])
            last,systems=variants(w,modulus)
            if systems:
                assert all(solve(s) is not None for s in systems)
                survivors.add(e)
            elif e[0] or e[1]:
                assert last in (3,5,7)
        expected = {e for e in product(range(2),repeat=4)
                    if e[:2]==(0,0) and (modulus==64 or e[3]==0)}
        assert survivors==expected
        print("Odd trivializer modulus", modulus, "surviving masks", sorted(survivors))
