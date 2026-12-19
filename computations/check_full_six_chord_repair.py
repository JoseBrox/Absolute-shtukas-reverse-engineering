"""Full six actual pair words, chord repair and local live-incidence census."""
from collections import deque
from itertools import combinations, product
from pathlib import Path
from runpy import run_path
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

D=run_path(str(Path(__file__).with_name('check_upper_four_word_cycle_prime.py')))
cap,named,grade,middle,carry,cyc,uc,ids,tags,probe,reps=(
    D[k] for k in ('capture','named','grade','middle','carry','cyc','uc','ids','tags','probe','reps'))
W=(*cyc,(0,2),(1,3))
def pattern(a):return tuple((x,1) for x in a)
def ck(fs,wordmap=W,replay=grade):
    B,U=cap(tuple(fs),wordmap,replay)
    return sp.Matrix(B),U
unit=lambda j:tuple(int(j==i) for i in range(6))
assert len(W)==6

# Every named square list, not just its extremal odd examples.
for w in product(product((1,2),repeat=2),repeat=4):
    b,U=ck(named(w))
    e,V=ck(named(w,True),replay=middle)
    affected={j for edge,(k,l) in zip(cyc,w) for j,d in zip(edge,(k,l)) if d==2}
    assert set(U)=={unit(j) for j,edge in enumerate(W[4:],4) if not set(edge)<=affected}
    assert set(V)=={unit(4),unit(5)}
    assert b[4:,:].is_zero_matrix and e[4:,:].is_zero_matrix
    assert b[:4,:]==e[:4,:]

def pure(s,t,side,tie,carry=None):
    k=carry if carry is not None else next(n for n in ids if n not in (s,t))
    # G_H: moving plus / outer minus; G_L: moving minus / outer minus.
    # F_H: both plus. There is deliberately no pure F_L in the upper grade.
    assert side==0 or not tie
    return probe(s,t,side,1 if tie else -1,k)

def smith(A):
    B=smith_normal_form(A,domain=ZZ)
    return tuple(abs(int(B[i,i])) for i in range(min(B.rows,B.cols)))

F=named(pattern((2,2,2,1)))
B,U=ck(F)
assert set(U)=={unit(5)}
B,U=ck((*F,pure(3,1,0,True,2),pure(3,1,1,False,2)))
assert not U and smith(B)==(1,1,1,1)
assert B[5,:]==sp.Matrix([[0,0,0,1]])
assert sp.Matrix([[4,-2,1,-8,0,7]])*B==sp.zeros(1,4)
for q in (2,3,7,9,49):
    # The four square equations y=0 leave x3≡-8*x0 and 7*x0≡0.
    # This is a true fixed square fibre, not its separate chord marginal.
    fibre={(-8*x)%q for x in range(q) if 7*x%q==0}
    assert (1 in fibre)==(q==7)
old,_=ck(F)
for M,E,c,ph in product(reps,combinations(ids,2),ids,product((-1,1),repeat=2)):
    if c in E: continue
    Q,U=ck((*F,(M,E,c,ph)))
    if Q[:4,:]==old[:4,:] and all(not any(u[j] for j in range(4)) for u in U):
        assert unit(5) in U

F=named(pattern((2,1,2,1)))
B,U=ck((*F,pure(1,3,0,True),pure(1,3,1,False),
            pure(3,1,0,True),pure(3,1,1,False)))
assert not U and smith(B)==(1,1,1,3)
assert B[5,:]==sp.Matrix([[0,1,0,1]])
assert sp.Matrix([[1,-2,1,-2,0,1]])*B==sp.zeros(1,4)
B,U=ck((*F,pure(1,3,0,True),pure(1,3,1,False),
            pure(3,1,0,False),pure(3,1,1,False)))
assert not U and smith(B)==(1,1,1,1)
assert sp.Matrix([[1,-4,2,-2,0,3]])*B==sp.zeros(1,4)

for tail,smith_pair in [((2,2,2,1),(1,1,1,1)),((2,2,2,2),(1,1,1,5))]:
    F=named(pattern(tail),True)
    B,U=ck((*F,uc(0,2,1),uc(2,0,1)),replay=middle)
    assert set(U)=={unit(5)} and B[4,:]==sp.Matrix([[1,0,1,0]])
    assert smith(B)==smith_pair
    if sum(tail)==8:
        B,U=ck((*F,uc(0,2,1),pure(0,2,1,False),pure(2,0,0,False)),replay=middle)
        assert set(U)=={unit(5)} and B[4,:]==sp.Matrix([[1,0,0,0]])
        assert smith(B)==(1,1,1,1)

# Explicit frozen ordered control. Pullback and covariance, not lost support.
lex=tuple(combinations(ids,2))
F=named(pattern((2,2,2,1)))
B,U=ck(F,lex)
assert tuple(B*sp.Matrix([0,1,0,0]))==(1,0,0,2,0,0)
G=tuple(map(carry,F))
Bp,Up=ck(G,lex)
assert Bp[0,:].is_zero_matrix and all(v[0]==0 for v in Up)
assert tuple(Bp*sp.Matrix([0,0,1,0]))==(0,1,0,2,0,0)

# Live-source local pin BFS. Mixed internals anchor a source and are excluded.
d0={s:next(d for d in tags if d[0]==s) for s in ids}
for s in ids:
    arms=tuple((j,k) for j in ids if j!=s for k in (0,1))
    steps=set()
    for M,E,k,ph in product(reps,combinations(ids,2),ids,product((-1,1),repeat=2)):
        if k in E: continue
        F=M,E,k,ph
        q=[grade(d0[j],F) for j in ids]
        if not all(x for x,_,_ in q): continue
        _,Z,L=q[s]
        step=tuple(1 if a in Z else 2 if a==L else 0 for a in arms)
        if any(step):
            assert all(not Zj and Lj is None for j,(_,Zj,Lj) in enumerate(q) if j!=s)
            steps.add(step)
    start=(0,)*6
    todo=deque([start])
    dist={start:0}
    while todo:
        a=todo.popleft()
        for b in steps:
            if any(x and y and x!=y for x,y in zip(a,b)):continue
            u=tuple(x or y for x,y in zip(a,b))
            if u not in dist:
                dist[u]=dist[a]+1;todo.append(u)
    best={}
    for v,n in dist.items():
        if all(v):
            w=tuple(v[j:j+2].count(2) for j in (0,2,4))
            best[w]=min(best.get(w,99),n)
    expected={w:(6,3,4,6)[3-w.count(0)] for w in product(range(3),repeat=3)
              if 2 not in w or 0 in w}
    assert best==expected,(s,{w:(best.get(w),expected.get(w)) for w in set(best)|set(expected) if best.get(w)!=expected.get(w)})
# Sharp full-closed upper witnesses: construct each local array without
# arbitrary coefficients or altered actual marks.
LEX=tuple(combinations(ids,2))
def realized(wgt):
    allmarks=[]
    for s in ids:
        present=[t for t in ids if t!=s and wgt[s,t]]
        missing=[t for t in ids if t!=s and not wgt[s,t]]
        tied_lows=set(t for t in present if wgt[s,t]==2)
        covered=set()
        if missing and present and not tied_lows:
            tied_lows.add(present[0])
        for t in present:
            a=wgt[s,t]
            if t not in tied_lows:
                allmarks.extend((pure(s,t,0,True),pure(s,t,1,False)))
                continue
            allmarks.append(pure(s,t,0,a==2))
            targets=missing if len(present)==1 else [missing[0]]
            for z in targets:
                c=next(i for i in ids if i not in (s,t,z))
                allmarks.append(probe(s,t,1,1,c))
                covered.add(z)
        for t in missing:
            if t not in covered:
                allmarks.extend((pure(s,t,0,False),pure(s,t,1,False)))
    return tuple(allmarks)

def number_frame(edges,tail):
    out={(i,j):0 for i in ids for j in ids if i!=j}
    for (i,j),a in zip(edges,tail):
        out[i,j]=a
        out[j,i]=1
    return out

for tail,charge in [((2,1,1),3),((2,2,1),5),((2,2,2),9)]:
    wgt=number_frame(((0,1),(1,2),(2,0)),tail)
    wgt[3,0]=1
    F=realized(wgt)
    B,U=ck(F,LEX)
    assert len(set(F))==len(F)==15 and not U
    assert smith(B)==(1,1,1,charge)
wgt=number_frame(cyc,(2,2,2,1))
F=realized(wgt)
B,U=ck(F,LEX)
assert len(set(F))==len(F)==16 and not U and smith(B)==(1,1,1,7)
print('Full six: named 256 profiles; p7, p3 and p5 chord tests; frozen ordering; all live local weights and minimum stage counts verified.')
