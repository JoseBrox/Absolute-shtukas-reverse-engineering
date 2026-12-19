"""Matrix and action checks on the actual 96 stationary overlap arrows."""
from itertools import permutations, product
from math import gcd

ID=tuple(range(4)); V=list(permutations(ID)); R=(5,6,9,10)
E=({6,9},{3,12},{5,10}); M=('01|23','02|13','03|12')
weights=(5,4,4,5); idx={m:tuple(i for i,k in enumerate(weights) if k==m) for m in (4,5)}
def comp(p,q):return tuple(p[i] for i in q)
def w(p,a):return sum(((a>>(3-j))&1)<<(3-p[j]) for j in ID)
W={p:tuple(w(p,a) for a in R) for p in V}
def matching(p):return M.index('|'.join(sorted(''.join(map(str,sorted(q))) for q in (p[:2],p[2:]))))
edges=[]
for p,a in product(V,repeat=2):
    j=matching(p); q=comp(a,p)
    if matching(q)==(j+1)%3 and {w(a,b) for b in E[j]}==E[j]:edges.append((p,q,j))
assert len(edges)==96
reps={}
for p in V:
    for m in (4,5):reps.setdefault((E.index({W[p][i] for i in idx[m]}),m),p)
assert len(reps)==6
anti=[(m,{(m,a):1,(m,b):-1}) for m,P in product((4,5),E) for a,b in [sorted(P)]]
over=(7,{(m,max(P)):1 for m,P in product((4,5),E)})
corr=[(k,{(m,max(P)):c}) for m,P in product((4,5),E) for k,c in ((2*m,2),(m+7,1))]
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def specs(enlarged,zero=False):
    rows=set()
    for k,g in anti+[over]+(corr if enlarged else []):
        O={}
        for p in V:
            h=[g.get((weights[j],W[p][j]),0) for j in range(4)]
            for i,wi in enumerate(W[p]):
                row=tuple(h[j] if a==i else 0 for a,j in product(range(4),repeat=2))
                O[p,wi]=row; rows.add((k,0 if zero else weights[i],row))
        if zero:continue
        for p,q,j in edges:
            for wi in E[j]:rows.add((k,0,sub(O[p,wi],O[q,wi])))
        T={}
        for (j,m),p in reps.items():
            a,b=E[j]; T[j,m]=add(O[p,a],O[p,b]); rows.add((k,7,T[j,m]))
        for (j,m),v in T.items():rows.add((k,100+m if enlarged else 0,sub(v,T[0,5])))
    return {row for row in rows if any(row[2])}
EE,FF=specs(False),specs(True); ZE,ZF=specs(False,True),specs(True,True)
def mat(us,vs,bs,cs):
    V=[[0]*4 for _ in range(4)]
    for i,m in enumerate((4,5)):
        a,b=idx[m]; c,d=idx[9-m]; u,v,bb,cc=us[i],vs[i],bs[i],cs[i]
        V[a][a],V[a][b],V[b][a],V[b][b]=u+bb,bb,cc,u+cc
        V[a][c]=V[a][d]=v-bb
        V[b][c]=V[b][d]=v-cc
    return tuple(x for row in V for x in row)
def oldbasis(enlarge,step):
    cols=[]
    if enlarge:
        for k in range(4):
            a,v,w,t=(int(k==j)*(step if j==3 else 1) for j in range(4))
            cols.append(mat((a,a+2*v-2*w-t),(v,w),(v,w),(v,w)))
    else:
        for k in range(7):
            a,v,w,b,c,d,e=(int(k==j) for j in range(7))
            cols.append(mat((a,a+2*v-2*w),(v,w),(b,c),(d,e)))
    return cols
def masks(k,n):return [gcd(n,6**max(0,(k-j+6)//7)) for j in range(7)]
def length(cols,p,h):
    n=p**h; A=[list(g) for g in cols]
    def val(x):
        if not x:return h
        i=0
        while x%p==0:x//=p;i+=1
        return i
    out=0
    while A and A[0]:
        v,r,c=min((val(x),i,l) for i,col in enumerate(A) for l,x in enumerate(col))
        if v==h:break
        d=p**v; u=pow(A[r][c]//d,-1,n); z=[u*x%n for x in A.pop(r)]
        A=[[(x-(col[c]//d)*y)%n for l,(x,y) in enumerate(zip(col,z)) if l!=c] for col in A]
        out+=h-v
    return out
for p,h in product((2,3,5,7),range(1,5)):
    n=p**h; I={k:masks(k,n) for k in (1,4,5,7,8,10,11,12)}
    J={m:[gcd(n,gcd(2*x,y)) for x,y in zip(I[2*m],I[m+7])] for m in (4,5)}
    D={**I,0:[n]*7,104:J[4],105:J[5]}; log=lambda x:next(e for e in range(h+1) if p**e==x)
    extraE=extraF=actionE=actionF=0
    for j in range(7):
        def materialize(spec):
            rows=set()
            for k,d,row in spec:
                t=(n//D[d][(j+k)%7])*6**((j+k)//7); rows.add(tuple(t*x%n for x in row))
            return rows
        A={k:log(gcd(n,6**((k+j)//7))) for k in (4,5,7)}
        B={k:log(gcd(n,gcd(2*6**((2*k+j)//7),6**((k+7+j)//7)))) for k in (4,5)}
        c=h-log(J[4][j]//gcd(6,J[4][j])); istep=gcd(n,gcd(2*I[1][j],I[4][j])); ci=h-log(istep)
        eqsE,eqsF=materialize(EE),materialize(FF); lE=16*h-length(eqsE,p,h); lF=16*h-length(eqsF,p,h)
        assert lE==7*h+3*A[4]+3*A[5]+3*A[7]
        assert lF==3*h+c+3*A[4]+3*A[5]+2*A[7]+3*B[4]+B[5]
        extraE+=lE-7*h; extraF+=lF-3*h-ci
        twice=max(0,A[7]-log(gcd(n,2)))
        for en,zero,eqs in ((False,ZE,eqsE),(True,ZF,eqsF)):
            ZZ=materialize(zero)
            li=length([[sum(a*b for a,b in zip(row,col))%n for row in ZZ]
                       for col in oldbasis(en,istep)],p,h)
            act=length(ZZ,p,h)-length(eqs,p,h)-li
            assert act==(B[5]-B[4]+c-max(ci,A[5],twice) if en else A[7]-max(A[5],twice))
            if en:actionF+=act
            else:actionE+=act
        if p in (2,3) and h>=2 and j==(2 if p==2 else 4):
            coeff=6**(h-2)
            v=tuple((coeff if k in idx[5] else -coeff) if i in idx[4] else 0 for i,k in product(range(4),repeat=2))
            assert all(sum(x*y for x,y in zip(row,v))%n==0 for row in eqsF)
            k=(11 if p==2 else 8)+j
            assert coeff*6**(k//7)%n!=0
    assert (extraE,extraF)==((48,73 if h==1 else 86) if p==2 else (48,70 if h==1 else 75) if p==3 else (0,0))
    assert (actionE,actionF)==((2,2 if h==1 else 1) if p==2 else (0,0 if h==1 else 2) if p==3 else (0,0))
print('96 actual arrows, E/F generator memberships and 112 monic residue-lane matrix and effective-action kernels; active finite ghost.')
