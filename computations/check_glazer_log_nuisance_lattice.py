"""Exact local Smith exponents, marked completions, and input bounds."""
from fractions import Fraction as F
from math import factorial
from itertools import product

def vp(x,p):
    if not x:
        return 900
    a,b=F(x).as_integer_ratio(); e=0
    while a%p==0:
        a//=p; e+=1
    while b%p==0:
        b//=p; e-=1
    return e

def local_smith(A,p):
    n=len(A); A=[list(map(F,row)) for row in A]
    P=[[F(i==j) for j in range(n)] for i in range(n)]
    for k in range(n):
        _,i,j=min((vp(A[i][j],p),i,j) for i in range(k,n) for j in range(k,n))
        A[i],A[k]=A[k],A[i]
        P[i],P[k]=P[k],P[i]
        for row in A:
            row[j],row[k]=row[k],row[j]
        for i in range(k+1,n):
            q=A[i][k]/A[k][k]
            assert vp(q,p)>=0
            A[i]=[x-q*y for x,y in zip(A[i],A[k])]
            P[i]=[x-q*y for x,y in zip(P[i],P[k])]
        for j in range(k+1,n):
            q=A[k][j]/A[k][k]
            assert vp(q,p)>=0
            for row in A:
                row[j]-=q*row[k]
    assert all(not A[i][j] for i,j in product(range(n),repeat=2) if i!=j)
    return [vp(A[i][i],p) for i in range(n)],P

def completion_marks(P,rows,p):
    cols=[]; basis={}
    for j in range(len(P)):
        c=[P[i][j].numerator*pow(P[i][j].denominator,-1,p)%p for i in rows]
        for k,r in basis.items():
            c=[(x-c[k]*y)%p for x,y in zip(c,r)]
        if any(c):
            k=next(i for i,x in enumerate(c) if x)
            basis[k]=[x*pow(c[k],-1,p)%p for x in c]
            cols.append(j+1)
    assert len(cols)==len(rows)
    return cols

def mat(t,a,divided=False):
    return [[F((-1)**(i-j)*(factorial(a)*factorial(i+1) if divided else 1),i-j+1)
             if i>=j else 0 for j in range(t)] for i in range(t)]

B=[F(1)]
for m in range(1,6):
    B.append(-sum(F((-1)**j,j+1)*B[m-j] for j in range(1,m+1)))
assert B==[1,F(1,2),F(-1,12),F(1,24),F(-19,720),F(3,160)]
expected={
    2: ([1,1,2,3,4,5], [1]*4+[2]*5+[3]*2+[4,5,6,7],
        [1]*4+[2]*4+[3]*5+[4]*3+[5], [1]*6+[2]*3),
    3: ([1]*4+[2]*3, [1]*4+[2]*4+[3]*3, [1]*9+[2]*4, [1]*5),
}
for p in (2,3):
    all_exponents=[[],[],[],[]]
    lam=[]; typed=[0]*4
    for t in range(1,7):
        a=6-t
        e,P=local_smith(mat(t,a),p)
        d,Q=local_smith(mat(t,a,True),p)
        la=max(0,*(-vp(x,p) for x in B[:t])); lam.append(la)
        c=[x+vp(60,p) for x in e]
        b=[vp(j,p) for j in range(1,t+1)]
        for block,ex in zip(all_exponents,(e,c,d,b)):
            block.extend(x for x in ex if x>0)
        raw=completion_marks(P,[k for k,x in enumerate(e) if x>0],p)
        clear=completion_marks(P,[k for k,x in enumerate(c) if x>0],p)
        literal=completion_marks(Q,[k for k,x in enumerate(d) if x>0],p)
        full=[j for j in range(1,t+1) if j%p==0]
        assert list(map(len,(raw,clear,literal,full)))==[sum(x>0 for x in v) for v in (e,c,d,b)]
        print(f"p={p}, X-degree {a}: W-slot additions {raw}, {clear}, {literal}; tau slots {full}")
        assert all(vp(factorial(a)*factorial(j),p)<=vp(factorial(6),p) for j in range(t+1))
        for i,x in enumerate((la,la+vp(60,p),la,max(0,max(b)-vp(factorial(a),p)))):
            typed[i]+=x>0
    assert tuple(sorted(v) for v in all_exponents)==expected[p]
    assert lam==([0,1,2,3,4,5] if p==2 else [0,0,1,1,2,2])
    assert typed==([5,6,5,3] if p==2 else [4,6,4,3])
    print(f"p={p}: exact four Smith profiles, completion counts and typed repair counts {typed}")
