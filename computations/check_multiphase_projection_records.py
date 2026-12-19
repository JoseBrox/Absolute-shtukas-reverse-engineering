"""Finite-family and necessary-coordinate controls for the actual CP394 phases."""
from itertools import combinations
from pathlib import Path
import runpy

d=runpy.run_path(str(Path(__file__).with_name('check_multiphase_literal_support.py')))
chart,on_plane,gradecmp,unit,inter,proj=(d[k] for k in ('chart','on_plane','gradecmp','unit','inter','proj'))
FULL=(126,0)  # independently free target bits, forced source-graph bits
phases=('Q',(1,1),(1,-1),(-1,1),(-1,-1))

def meet(F,G):
    a,x=F; b,y=G
    return (a&b,-1 if min(x,y)<0 or (x^y)&~(a|b) else x|y)

def project(F,mask):
    a,x=F
    if mask&1: return (a&mask,x if x<0 else x&mask)
    assert x<=0 or x.bit_count()==1
    return ((a|max(0,x))&mask,-1)

def image(F,mask):
    if mask&1: return project(F,mask)
    T,v=F; T&=mask
    u=0 if v<0 else v&mask
    if u.bit_count()==1: return (T|u,-1)
    return (T,u if u else -1)

def dim(F): return F[0].bit_count()+int(F[1]>=0)

def grade(F,t):
    T=0; x=-1
    for v,g in F:
        if gradecmp(g,t)<0: continue
        j=sum(1<<i for i,a in enumerate(v) if a)
        if j&1: x=j^1
        else: T|=j
    return (T,x if x<0 else x&~T)

def joint(fs):
    T=FULL
    for f in fs: T=meet(T,f)
    return T

def source(F): return grade(F,F[0][1])
def least(g,h): return g if gradecmp(g,h)<=0 else h

def vecs(F):
    T,v=F
    return [unit(t) for t in range(1,7) if T>>t&1]+(
        [] if v<0 else [tuple((1|v)>>t&1 for t in range(7))])

checked_summaries=checked_pairs=irreplaceable=0
for a in range(4):
    I,H,L=on_plane(a)
    h={i:1<<H[i].index(1) for i in I}; l={i:1<<L[i].index(1) for i in I}
    t={i:h[i]|l[i] for i in I}
    movable=sum(l.values())|sum(h[i] for i in I if i in (0,1))
    rows={(n,m):chart(a,n,m) for n in I for m in phases}
    G=tuple({grade(F,g) for F in rows.values() for _,g in F}|{(0,-1)})
    B={i:source(rows[i,'Q']) for i in I}
    C={i:(126^l[i],l[i]) for i in I}
    for i in I:
        assert C[i] in {grade(rows[i,'Q'],g) for _,g in rows[i,'Q']}
    S=[1|sum(t[i] for k,i in enumerate(I) if mask>>k&1) for mask in range(8)]
    S += [0]+[t[i] for i in I]
    for W in S:
        keep=W|(movable|1 if W else 0)
        m=next((i for i in I if t[i]==W),None)
        seed=(FULL,project(FULL,W),project(FULL,keep))
        reached={seed}; todo=[seed]
        while todo:
            F,P,K=todo.pop()
            assert image(F,W)==image(K,W)
            assert dim(P)-dim(image(F,W))<=1+int(not W&1)
            checked_summaries+=1
            for g in G:
                new=(meet(F,g),meet(P,project(g,W)),meet(K,project(g,keep)))
                if new not in reached: reached.add(new); todo.append(new)
        for f,g in combinations(G,2):
            assert dim(meet(project(f,W),project(g,W)))-dim(image(meet(f,g),W))<=1
            checked_pairs+=1
        witnesses={}
        for i in I:
            if not (l[i]&keep) or l[i]&W: continue
            j=m if m is not None else next(j for j in I if j!=i)
            witnesses[l[i]]=[C[i],B[j]]
        for i in I:
            if i not in (0,1) or not (h[i]&keep) or h[i]&W: continue
            M=[]
            for outer in (1,-1):
                sign=[0,0]; sign[i]=-1 if a in (0,1) else 1; sign[1-i]=outer
                F=rows[i,tuple(sign)]
                g=F[0][1]
                if m is not None:
                    A=[w for v,w in F if v==H[m] or v==L[m]]
                    assert len(A)==2 and A[0]==A[1]
                    g=least(g,A[0])
                f=grade(F,g)
                assert f[1]==(h[i] if outer==1 else 0)
                assert not f[0]&h[i]
                if m is not None: assert f[0]&t[m]==t[m]
                M.append(f)
            witnesses[h[i]]=M+([C[m]] if m is not None else [])
        if m is not None:
            witnesses[1]=[B[m],C[next(i for i in I if i!=m)]]
        assert sum(witnesses)==keep&~W
        for bit,fs in witnesses.items():
            raw=image(joint(fs),W)
            cut=keep^bit
            back=image(joint(project(f,cut) for f in fs),W)
            assert dim(back)==dim(raw)+1, (a,W,bit,fs,raw,back)
            for p in (2,3,5):
                def join_raw(Fs):
                    H=[unit(i) for i in range(7)]
                    for v in Fs: H=inter(H,v,p)
                    return H
                ww=[i for i in range(7) if W>>i&1]
                cc=[i for i in range(7) if cut>>i&1]
                actual=proj(join_raw(map(vecs,fs)),ww,p)
                forget=proj(join_raw(proj(vecs(f),cc,p) for f in fs),ww,p)
                assert len(actual)==dim(raw) and len(forget)==dim(back)
            irreplaceable+=1
    if a==2:
        for i,j in [(0,1),(1,0)]:
            f=B[i]; g=source(rows[i,(1,1)]); k=C[j]; W=t[i]
            assert g==(l[i],h[i])
            assert dim(image(meet(f,g),W))==1
            assert dim(image(joint([f,g,k]),W))==0
            assert meet(meet(project(f,W),project(g,W)),project(k,W))==(W,-1)
            assert project(f,t[j])==project(g,t[j])==(0,-1)
print(f'{checked_summaries} finite-family states; {checked_pairs} paired rank controls; '
      f'{irreplaceable} indispensable-slot witnesses over F2/F3/F5; two carried rank-two fixtures.')
