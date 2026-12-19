"""Actual CP399 upper chamber, two physical words: integral image checks."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import gcd
from pathlib import Path
from runpy import run_path
A=run_path(str(Path(__file__).with_name('check_multi_grade_selective_window.py')))
I,MATCH,S=A['ids'],A['reps'],A['S']
tag={i:next(d for d in A['tags'] if d[0]==i) for i in I}
all_stages=[(M,E,k,z) for M in MATCH for E in combinations(I,2)
            for k in set(I)-set(E) for z in product((-1,1),repeat=2)]
incident=((0,1),(0,2))
mates=((0,1),(2,3))

def cell_data(edges):
    src=list(I)
    cells=[(s,t) for s in src for t in (S,*[(i,b) for i in I if i!=s for b in (0,1)])]
    ix={t:i for i,t in enumerate(cells)}
    srcbit={s:1<<ix[s,S] for s in src}
    ports=[tuple((s,1<<ix[s,(n,b)]) for s,n in (e,e[::-1]) for b in (0,1)) for e in edges]
    mask=tuple(sum(bit for s,bit in p) for p in ports)
    def stage(F):
        Z,L=0,0
        for s in src:
            x,zero,tie=A['expected'](tag[s],*F,'upper')
            if not x:
                Z |= srcbit[s]
            for t in zero:
                Z |= 1<<ix[s,t]
            if tie is not None:
                L |= 1<<ix[s,tie]
        return Z,L
    endmask={s:sum(1<<j for j,(u,t) in enumerate(cells) if u==s) for s in src}
    def cols(Z,L):
        dead=Z&L
        out=[]
        for i in (0,1):
            if mask[i]&~(Z|L):
                out.append((1,0) if i==0 else (0,1))
        for s in src:
            if Z&srcbit[s] or dead&endmask[s]:
                continue
            c=tuple(sum(bool(L&bit) for u,bit in p if u==s) for p in ports)
            if any(c):
                out.append(c)
        return out
    return stage,cols,mask

def profile(D):
    row=tuple(gcd(*(v[i] for v in D)) for i in (0,1))
    minors=gcd(*(a*d-b*c for (a,b),(c,d) in combinations(D,2)))
    return row,minors

def coupling(D):
    (r,s),m=profile(D)
    return bool(r and s and m!=r*s)
def join(fs):
    a=b=0
    for A,B in fs:
        a|=A
        b|=B
    return a,b

for W in (incident,mates):
    stage,cols,masks=cell_data(W)
    forms=sorted({stage(F) for F in all_stages})
    for fs in combinations_with_replacement(forms,3):
        states=join(fs)
        assert not coupling(cols(*states))
    if W==incident:
        assert len(forms)==85
        arity4=Counter()
        for fs in combinations_with_replacement(forms,4):
            Z,T=join(fs)
            if (Z|T)&(masks[0]|masks[1]) != masks[0]|masks[1]:
                continue
            D=cols(Z,T)
            if coupling(D):
                assert len(D)==1
                arity4[D[0]]+=1
        assert arity4=={(1,1):18,(1,2):3,(2,1):3,(2,2):1},arity4
        seen=set()
        found=[]
        needed=masks[0]|masks[1]
        hit={1<<i:[k for k,(a,b) in enumerate(forms) if (a|b)&(1<<i)]
             for i in range(needed.bit_length()) if needed&(1<<i)}
        def cover(chosen,Z,L):
            if chosen in seen:
                return
            seen.add(chosen)
            missing=needed&~(Z|L)
            if not missing:
                D=cols(Z,L)
                (_, _),index=profile(D)
                if index and coupling(D):
                    found.append((len(chosen),index))
            if len(chosen)==5:
                return
            choices=hit[missing&-missing] if missing else range(len(forms))
            for j in choices:
                if j not in chosen:
                    a,b=forms[j]
                    cover(chosen|{j},Z|a,L|b)
        cover(frozenset(),0,0)
        assert Counter(found)=={(5,2):4},Counter(found)


def M(a,b,c,d):
    return frozenset((frozenset((a,b)),frozenset((c,d))))
M01=M(0,1,2,3)
M02=M(0,2,1,3)
stage,cols,_=cell_data(incident)
def actual(fs):
    return cols(*join([stage(f) for f in fs]))
D=actual([(M02,(0,2),3,(1,-1)), (M01,(0,1),3,(1,-1)),
          A['probe'](0,1,1,-1), A['probe'](0,2,1,-1)])
assert D==[(1,1)],D
D=actual([(M01,(0,1),2,(-1,1)),(M01,(0,1),2,(1,-1)),
          (M02,(0,1),3,(-1,1)),(M02,(0,2),3,(-1,1)),
          (M02,(2,3),1,(1,1))])
assert D==[(1,1),(0,2)],D
assert profile(D)==((1,1),2)
D=actual([(M01,(0,1),2,(-1,1)),(M01,(0,2),3,(-1,1)),
          (M01,(0,3),1,(1,-1)),(M01,(1,3),2,(1,1)),
          (M02,(0,2),1,(1,-1)),(M02,(2,3),1,(-1,1))])
assert D==[(1,2),(2,0)],D
assert profile(D)==((1,2),4)
for m in (2,3,4,8,9):
    got={(u% m,(2*u)%m) for u in range(m)}
    assert len(got)==m
    image={((u+2*v)%m,2*u%m) for u,v in product(range(m),repeat=2)}
    assert all((y-2*x)%gcd(m,4)==0 for x,y in image)
    assert len(image)==m*m//gcd(m,4)
    if m in (4,8):
        assert (0,2) not in image and any(x==0 for x,y in image) and any(y==2 for x,y in image)
print("Actual upper two-word controls: all triple image products, 25 first couplings, parity and maximal Smith-four witnesses.")
