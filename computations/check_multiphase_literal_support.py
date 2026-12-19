"""Exact literal-support classification for fixed CP392 phase flags and Q.

The separate ledger replay authenticates the score coefficients and
status-one/zero source columns used here.
"""
from functools import cmp_to_key
from fractions import Fraction as F

sites=range(4)
Q={0,1}
primes=(2,3,5)
box=((F('.40563'),F('.40565')),(F('.003'),F('.0031')),
     (F('.11070'),F('.11071')))
def add(x,y): return tuple(a+b for a,b in zip(x,y))
def neg(x): return tuple(-a for a in x)
def diff(x,y): return add(x,neg(y))
def gradecmp(x,y):
    if x==y: return 0
    d=diff(x,y)
    def lo(v):
        return sum(a*(l if a>=0 else h) for a,(l,h) in zip(v,box))+v[3]
    if lo(d)>0: return 1
    assert lo(neg(d))>0, (x,y)
    return -1
def g(W):
    a=2*len(set(W)&Q)-2
    return (a,4*a,0,2*int(2 in W)-1)
def unit(i):
    return tuple(int(i==j) for j in range(7))
s=unit(0)
def on_plane(a):
    I=[i for i in sites if i!=a]
    H={i:unit(1+k) for k,i in enumerate(I)}
    L={i:unit(4+k) for k,i in enumerate(I)}
    return I,H,L
def chart(a,n,phase):
    I,H,L=on_plane(a)
    if phase=='Q':
        rows=[(add(s,L[n]),(-2,-8,2,0))]
        for i in I:
            rows.extend(((H[i],(4,0,-1,0) if i==n else (-2,0,0,0)),
                         (L[i],(-4,0,-1,0) if i==n else (-2,0,0,0))))
        return rows
    a0=g({a})
    u=s
    if n in Q:
        a0=add(a0,(0,0,2,0))
        if phase[1-n]==1:
            epsilon=phase[n]*(1 if a in Q else -1)
            u=add(s,L[n] if epsilon==1 else H[n])
    rows=[(u,a0)]
    for i in I:
        b0=g({a,i})
        if i!=n:
            x=y=add(b0,(-2*(phase[i] if i in Q else 0),0,0,0))
        elif n in Q:
            d=4*phase[n]*(1 if a in Q else -1)
            x=add(b0,(d,0,-1,0)); y=add(b0,(-d,0,-1,0))
        else:
            x=y=b0
        rows.extend(((H[i],x),(L[i],y)))
    return rows

def rref(rows,p):
    A=[list(a%p for a in v) for v in rows]
    r=0; piv=[]
    for j in range(7):
        k=next((k for k in range(r,len(A)) if A[k][j]),None)
        if k is None: continue
        A[r],A[k]=A[k],A[r]
        t=pow(A[r][j],-1,p)
        A[r]=[t*x%p for x in A[r]]
        for k in range(len(A)):
            if k!=r and A[k][j]:
                t=A[k][j]; A[k]=[(x-t*y)%p for x,y in zip(A[k],A[r])]
        piv.append(j);r+=1
    return [tuple(x) for x in A[:r]],piv
def span(rows,p): return rref(rows,p)[0]
def perp(rows,p):
    A,piv=rref(rows,p)
    V=[]
    for j in range(7):
        if j not in piv:
            v=list(unit(j))
            for k,i in enumerate(piv):v[i]=-A[k][j]%p
            V.append(tuple(v))
    return V
def inter(A,B,p):
    return span(perp(perp(A,p)+perp(B,p),p),p)
def proj(F,J,p):
    return span([tuple(x if i in J else 0 for i,x in enumerate(v)) for v in F],p)
def res(F,J,kind,p):
    return inter(F,[unit(i) for i in J],p) if kind=='strict' else proj(F,J,p)
def equal(A,B,p): return span(A,p)==span(B,p)
def defect(A,B,C,p):
    return len(inter(A,span(B+C,p),p))-len(span(inter(A,B,p)+inter(A,C,p),p))

tested=0
for a in sites:
    I,H,L=on_plane(a)
    inds={i:{H[i].index(1),L[i].index(1)} for i in I}
    masks=[(True,{i for k,i in enumerate(I) if m&(1<<k)}) for m in range(8)]
    masks += [(False,{i}) for i in I]+[(False,set())]
    for src,J in masks:
        W=({0} if src else set())|set().union(*(inds[i] for i in J))
        for kind in ('strict','drop'):
            ok=not src or not J
            if len(J)==1 and src:
                i=next(iter(J))
                ok=i==(2 if kind=='strict' else 3)
            for p in primes:
                F0={}
                for n in I:
                    for m in ('Q',(1,1),(1,-1),(-1,1),(-1,-1)):
                        rows=chart(a,n,m)
                        grades=sorted({g0 for _,g0 in rows},key=cmp_to_key(gradecmp),reverse=True)
                        F0[n,m]=[res([u for u,g0 in rows if gradecmp(g0,t)>=0],W,kind,p)
                                 for t in grades]
                def source(n,m):
                    rows=chart(a,n,m)
                    t=rows[0][1]
                    return res([v for v,g0 in rows if gradecmp(g0,t)>=0],W,kind,p)
                def comp(n):
                    return F0[n,'Q'][2]
                if ok:
                    bb=[unit(j) for j in W]
                    if src and len(J)==1:
                        i=next(iter(J))
                        bb=[H[i], L[i] if kind=='strict' else s,add(s,L[i])]
                    assert len(span(bb,p))==len(W)
                    for FF in sum(F0.values(),[]):
                        assert len(FF)==sum(span(FF+[v],p)==FF for v in bb)
                elif len(J)==3:
                    i,j,k=I
                    assert defect(comp(i),source(j,'Q'),source(k,'Q'),p)==1
                elif len(J)==2:
                    i,j=sorted(J); k=next(k for k in I if k not in J)
                    if kind=='strict':
                        assert defect(comp(k),source(i,'Q'),source(j,'Q'),p)==1
                    else:
                        assert defect(comp(i),source(j,'Q'),source(k,'Q'),p)==1
                else:
                    t=next(iter(J))
                    if kind=='strict' and t in Q:
                        ep=(1 if a in Q else -1)
                        X,Y=(H[t],L[t]) if ep==1 else (L[t],H[t])
                        esc=(1,-1) if t==0 else (-1,1)
                        fin=(-1,1) if t==0 else (1,-1)
                        pre=source(t,(1,1)); other=source(t,esc)
                        assert any(equal(V,[Y],p) for V in F0[t,fin])
                        assert defect(pre,other,[Y],p)==1
                    else:
                        allF=sum(F0.values(),[])
                        assert any(equal(V,[s],p) for V in allF)
                        assert any(equal(V,[H[t],L[t]],p) for V in allF)
                        assert defect(source(t,'Q'),[s],[H[t],L[t]],p)==1
                tested+=1
print(f'{tested} exact literal strict/projected phase-splitting controls over F2, F3, F5.')
