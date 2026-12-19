"""Actual variable-chart matrix constraints and finite action images."""
from itertools import permutations, product
from math import gcd

V=list(permutations(range(4))); root=(5,6,9,10)
E=({6,9},{3,12},{5,10}); M=('01|23','02|13','03|12'); weight=(5,4,4,5)
pairs=list(product(range(3),(4,5)))
idx={m:tuple(i for i,k in enumerate(weight) if k==m) for m in (4,5)}
def comp(p,q):return tuple(p[i] for i in q)
def w(p,a):return sum(((a>>(3-j))&1)<<(3-p[j]) for j in range(4))
W={p:tuple(w(p,a) for a in root) for p in V}
def matching(p):return M.index('|'.join(sorted(''.join(map(str,sorted(q))) for q in (p[:2],p[2:]))))
edges=[]
for p,s in product(V,repeat=2):
    j=matching(p); q=comp(s,p)
    if matching(q)==(j+1)%3 and {w(s,a) for a in E[j]}==E[j]:edges.append((p,q,j))
assert len(edges)==96
reps={}
for p in V:
    for m in (4,5):reps.setdefault((E.index({W[p][i] for i in idx[m]}),m),p)
assert set(reps)==set(pairs)
anti=[(m,{(m,a):1,(m,b):-1}) for j,m in pairs for a,b in [sorted(E[j])]]
over=(7,{(m,max(S)):1 for m,S in product((4,5),E)})
corr=[(k,{(m,max(S)):c}) for m,S in product((4,5),E) for k,c in ((2*m,2),(m+7,1))]
def combine(a,b,sgn):
    d=dict(a)
    for i,c in b:d[i]=d.get(i,0)+sgn*c
    return tuple(sorted((i,c) for i,c in d.items() if c))
def specs(enlarged,zero=False):
    rows=set()
    for k,g in anti+[over]+(corr if enlarged else []):
        O={}
        for jp,p in enumerate(V):
            h=[g.get((weight[j],W[p][j]),0) for j in range(4)]
            for i,wi in enumerate(W[p]):
                a=tuple((16*jp+4*i+j,v) for j,v in enumerate(h) if v)
                O[p,wi]=a; rows.add((k,0 if zero else weight[i],a))
        if zero:continue
        for p,q,j in edges:
            for wi in E[j]:rows.add((k,0,combine(O[p,wi],O[q,wi],-1)))
        T={}
        for (j,m),p in reps.items():
            a,b=E[j]; T[j,m]=combine(O[p,a],O[p,b],1); rows.add((k,7,T[j,m]))
        b=T[0,5]
        for (j,m),v in T.items():rows.add((k,100+m if enlarged else 0,combine(v,b,-1)))
    return {row for row in rows if row[2]}
RE,RF=specs(False),specs(True); ZE,ZF=specs(False,True),specs(True,True)
def length(rows,p,h):
    if not h:return 0
    n=p**h; P={}; order=[]; rem=[]
    def reduce_row(row):
        for i in order:
            c=row.get(i,0)
            if c:
                for j,v in P[i].items():
                    r=(row.get(j,0)-c*v)%n
                    if r:row[j]=r
                    else:row.pop(j,None)
        return row
    for tup in rows:
        d=reduce_row(dict(tup))
        if not d:continue
        i=next((k for k,v in d.items() if v%p),None)
        if i is None:rem.append(d);continue
        u=pow(d[i],-1,n); P[i]={j:u*v%n for j,v in d.items()}; order.append(i)
    residual=set()
    for d in rem:
        e=reduce_row(d)
        if e:
            assert all(v%p==0 for v in e.values())
            residual.add(tuple(sorted((i,v//p) for i,v in e.items())))
    return h*len(order)+length(residual,p,h-1)
def oldbasis(enlarge,ng4,ng5,nd4,nd5,n):
    out=[]
    def paircol(params):
        v=[0]*384
        for ip,p in enumerate(V):
            for m in (4,5):
                i,j=sorted(idx[m],key=lambda t:W[p][t]); k=E.index({W[p][i],W[p][j]})
                a,b,g,d=params.get((k,m),(0,0,0,0))
                v[16*ip+4*i+i]=(a+b)%n; v[16*ip+4*i+j]=b%n
                v[16*ip+4*j+i]=(g+d-a-b)%n; v[16*ip+4*j+j]=(d-b)%n
        out.append(tuple((i,x) for i,x in enumerate(v) if x))
    for k,m in pairs:
        paircol({(k,m):(1,0,0,0)}); paircol({(k,m):(0,1,0,0)})
    paircol({pair:(0,0,0,1) for pair in pairs})
    if enlarge:
        for k,m in pairs:
            paircol({(k,m):(0,0,ng4 if m==4 else ng5,0)})
            if (k,m)!=(0,5):paircol({(k,m):(0,0,0,nd4 if m==4 else nd5)})
    else:
        for ip,i in product(range(24),range(4)):
            out.append(tuple((16*ip+4*i+j,(1 if weight[j]==5 else -1)%n) for j in range(4)))
    return out

def masks(k,n):return [gcd(n,6**max(0,(k-j+6)//7)) for j in range(7)]
for p,h in ((2,1),(2,2),(2,3),(3,1),(3,2),(3,3),(5,1),(7,1)):
    n=p**h; I={k:masks(k,n) for k in (1,3,4,5,7,8,10,11,12)}
    J={m:[gcd(n,gcd(2*x,y)) for x,y in zip(I[2*m],I[m+7])] for m in (4,5)}
    D={**I,0:[n]*7,104:J[4],105:J[5]}; log=lambda x:next(e for e in range(h+1) if p**e==x)
    sums=[0]*8
    for j in range(7):
        def materialize(spec):
            rows=set()
            for k,d,row in spec:
                t=(n//D[d][(j+k)%7])*6**((j+k)//7); a=tuple((i,t*x%n) for i,x in row if t*x%n)
                if a:rows.add(a)
            return rows
        A={k:log(gcd(n,6**((k+j)//7))) for k in (4,5,7)}
        B={k:log(gcd(n,gcd(2*6**((2*k+j)//7),6**((k+7+j)//7)))) for k in (4,5)}
        REm,RFm=materialize(RE),materialize(RF); ZEm,ZFm=materialize(ZE),materialize(ZF)
        rawE=384*h-length(REm,p,h); rawF=384*h-length(RFm,p,h)
        kerE=384*h-length(ZEm,p,h); kerF=384*h-length(ZFm,p,h)
        effE=rawE-kerE; effF=rawF-kerF
        assert kerE==96*(h+A[4]+A[5]+A[7])
        assert kerF==96*(A[4]+A[5]+B[4]+A[7])
        expectE=3*(h-A[4])+3*(h-A[5])+7*(h-A[7])
        expectF=(expectE+3*(h-log(J[4][(j+4)%7]))+3*(h-log(J[5][(j+5)%7]))
                 +3*(h-log(J[4][j]))+2*(h-log(J[5][j]))+6*(B[5]-B[4]))
        assert (effE,effF)==(expectE,expectF)
        if p in (2,3) and h>=2 and j==(2 if p==2 else 4):
            f=6**(h-2); v=[0]*384
            for jp,q in enumerate(V):
                if {W[q][i] for i in idx[4]}==E[0]:
                    for i,k in product(idx[4],range(4)):v[16*jp+4*i+k]=f if k in idx[5] else -f
            assert all(sum(v[i]*a for i,a in row)%n==0 for row in RFm)
            assert all(sum(v[i]*a for i,a in row)%n==0 for row in ZEm)
            assert any(sum(v[i]*a for i,a in row)%n for row in ZFm)
        ng4=gcd(n,gcd(2*I[4][j],I[7][j])); ng5=gcd(n,gcd(2*I[5][j],I[7][j]))
        nd4=gcd(n,gcd(2*I[1][j],I[4][j])); nd5=gcd(n,gcd(2*I[3][j],I[5][j]))
        eb=oldbasis(False,ng4,ng5,nd4,nd5,n); fb=oldbasis(True,ng4,ng5,nd4,nd5,n)
        er0=length(eb,p,h); fr0=length(fb,p,h)
        assert er0==109*h and fr0==24*h-3*log(ng4)-3*log(ng5)-3*log(nd4)-2*log(nd5)
        def action(cols,rows):
            out=[]
            for col in cols:
                vv=dict(col); row=[sum(vv.get(i,0)*x for i,x in rr)%n for rr in rows]
                out.append(tuple((i,x) for i,x in enumerate(row) if x))
            return length(out,p,h)
        ea0=action(eb,ZEm); fa0=action(fb,ZFm)
        assert ea0==effE and effF-fa0==6*(B[5]-B[4])
        sums=[a+b for a,b in zip(sums,(rawE,effE,rawF,effF,er0,ea0,fr0,fa0))]
    print(p,h,*sums)
print('All 96 overlaps, 384 variable slot coefficients, 56 finite lanes; raw and effective counts and actual integral-image actions.')
