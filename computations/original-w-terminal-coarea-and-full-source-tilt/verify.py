from fractions import Fraction as F
from itertools import product
from random import Random

def zmat(m,n): return tuple(tuple(F(0) for _ in range(n)) for _ in range(m))
def identity(n): return tuple(tuple(F(i==j) for j in range(n)) for i in range(n))
def tr(a): return tuple(zip(*a))
def mm(a,b): return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in tr(b)) for r in a)
def add(a,b): return tuple(tuple(x+y for x,y in zip(r,c)) for r,c in zip(a,b))
def sub(a,b): return tuple(tuple(x-y for x,y in zip(r,c)) for r,c in zip(a,b))
def dot2(a,b):return mm(tr(a),b)
def gram(a):return dot2(a,a)
def det(a):
    s=1
    a=[list(map(F,r)) for r in a]
    for i in range(len(a)):
        k=next((k for k in range(i,len(a)) if a[k][i]),None)
        if k is None:return F(0)
        if k!=i:a[k],a[i]=a[i],a[k];s=-s
        z=a[i][i];s*=z
        for k in range(i+1,len(a)):
            t=a[k][i]/z
            a[k]=[x-t*y for x,y in zip(a[k],a[i])]
    return s
def inv(a):
    m=len(a)
    A=[list(map(F,r))+list(s) for r,s in zip(a,identity(m))]
    for i in range(m):
        k=next(k for k in range(i,m) if A[k][i])
        A[k],A[i]=A[i],A[k]; v=A[i][i]
        A[i]=[x/v for x in A[i]]
        for k in range(m):
            if k!=i:
                v=A[k][i]
                A[k]=[x-v*y for x,y in zip(A[k],A[i])]
    return tuple(tuple(r[m:]) for r in A)
def cols(a): return len(a[0]) if a else 0
def basis(mats,n):
    b=[]
    for r in mats:
        if det(gram(tr(b+[r]))): b.append(r)
    return tr(b) if b else zmat(n,0)
def bcol(a): return basis(tr(a),len(a))
def proj(a):
    return mm(mm(a,inv(gram(a))),tr(a)) if cols(a) else zmat(len(a),len(a))
def mat(a,B): return mm(a,B) if cols(B) else zmat(len(a),0)
def jac_sq(a,d): return det(gram(a))/det(gram(d)) if cols(d) else F(1)
def take(m,L):return tuple(m[i] for i in sorted(L))
def union(a,b):return set(a)|set(b)

rng=Random(17018)
cases=extra=oblique=0
for case in range(72):
    n=3+case%2
    rows=tuple(tuple(rng.randint(-2,2) for _ in range(n)) for _ in range(5))
    A=[{0,1},{1,2},{2,3},{3,4}]
    if case%3==0: A=list(reversed(A))
    H=set(); PA=zmat(n,n); EFF=zmat(n,n); LOC=zmat(n,n)
    prod_d=prod_r=F(1); Xspace=[]; q=0
    M=tuple(A[0])
    B=sorted(set(range(5))-set(M))
    for j,S in enumerate(A):
        O=H&S; Z=S-H; U=union(H,S)
        PS=proj(basis(take(rows,S),n))
        PU=proj(basis(take(rows,U),n))
        if not j: EFF=LOC=PS; PA=PS
        else:
            PO=proj(basis(take(rows,O),n))
            PV=sub(PS,PO)
            NB=bcol(sub(PU,PP))
            EB=bcol(mat(PV,NB)); PE=proj(EB)
            Dz=mat(PE,NB)
            assert cols(EB)==cols(NB)
            df=jac_sq(Dz,NB)
            assert 0<df<=1
            q+=cols(NB); extra+=cols(bcol(PV))-cols(NB)
            oblique+=int(df<1)
            prod_d*=df
            R=mat(take(rows,Z),EB)
            prod_r*=jac_sq(R,EB)
            for vec in tr(R):
                full=[F(0)]*len(B)
                for k,v in zip(sorted(Z),vec):full[B.index(k)]=v
                Xspace.append(tuple(full))
            EFF=add(EFF,PE); LOC=add(LOC,PV)
        H=U;PP=PU
    WH=basis(take(rows,H),n)
    assert det(dot2(WH,mat(EFF,WH)))==prod_d*det(gram(WH))
    assert det(dot2(WH,mat(LOC,WH)))>=det(dot2(WH,mat(EFF,WH)))
    WNB=bcol(sub(PP,PA)); XNB=mat(take(rows,B),WNB)
    assert cols(WNB)==q
    if q:
        gam=jac_sq(mat(proj(basis(Xspace,len(B))),XNB),XNB)
        assert 0<gam<=1
        assert prod_d*prod_r==gam*jac_sq(XNB,WNB)
    cases+=1

# Actual literal columns and same-linked q substitution, abstract amplitudes (u,x,v).
u,x,v=identity(3)
def plus(*s): return tuple(sum(ts) for ts in zip(*s))
def scale(c,w): return tuple(c*t for t in w)
k=plus(u,x,v)
A=scale(3,u);B=scale(-1,v);C=scale(-6,u);D=(0,0,0)
E=plus(k,scale(2,u));FF=scale(-3,k)
assert plus(A,B,C,E)==x and plus(scale(2,A),C,D)==(0,0,0)
assert plus(C,scale(3,E),FF)==(0,0,0)
for q in (2,3,7):
    a=1-F(7,q);b=F(7,q)
    assert a+b==1 and b*q==7
    gram2=((F(1),a),(a,a*a+b*b));trc=gram2[0][0]+gram2[1][1]
    assert det(gram2)==b*b
    if q==2:assert trc==F(39,2) and trc*trc-4*det(gram2)==F(25*53,4)
    if q==3:assert trc==F(74,9) and trc*trc-4*det(gram2)==F(64*58,81)

print(f"EO OK: {cases} exact native-type packet and endpoint Jacobian identities on separate algebra modules.")
print(f"{extra} surplus dimensions and {oblique} nonisometric diagonal controls; literal six-slot and linked-left formulas checked.")
print("No finite control constructs a W physical realization or evaluates a native angle.")
