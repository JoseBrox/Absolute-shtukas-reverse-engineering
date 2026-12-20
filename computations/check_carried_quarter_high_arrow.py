# Place beside computations/check_fixed_quarter_mark_three_matching.py at pinned main.
from itertools import product
from math import gcd
from sympy import expand
from pathlib import Path
from runpy import run_path
from collections import Counter

F=run_path(str(Path(__file__).with_name("check_fixed_quarter_mark_three_matching.py")))
tags,ids,reps,act,exists,ip,rel,src168,targ168,mn,origin=(F[k] for k in ("tags","ids","reps","act","exists","ip","rel","src168","targ168","mn","original_pin"))
L,inc,dmap=(F[k] for k in ("ledger","inc","dmap"))
p,q,a,f=(F[k] for k in ("p","q","a","f"))
rho=(1,3,2,0)
S=(-1,-1)
base=f-2*(p+4*q)+1
quarter_by_chosen={0:{0,1},1:{1,3},3:{3,0}}
axes=(0,1,3)
def map_matching(M,g):
    return frozenset(frozenset(g[i] for i in e) for e in M)
def comp(*ps):
    t=tuple(ids)
    for p0 in reversed(ps):
        t=tuple(p0[i] for i in t)
    return t

raw=0
raw_rows=0
trans=0
planes=[d for d in tags if d[0]==2]
for d in planes:
    for M,pi in reps.items():
        n=mn(M,2)
        Mp=map_matching(M,rho)
        h=comp(ip(reps[Mp]),rho,pi)
        assert h in F["A"]["D8"]
        dp=rel(d,rho)
        assert dp[0]==2
        for j,b in [S]+list(product(axes,(0,1))):
            jp=rho[j] if j>=0 else j
            x=act(origin(d,pi,j,b),pi)
            y=act(origin(dp,reps[Mp],jp,b),reps[Mp])
            assert act(x,rho)==y
            assert act(act(act(x,rho),rho),rho)==x
            trans+=1
        for edge in quarter_by_chosen.values():
            i0,i1=sorted(edge)
            grades={}
            own=None
            for j,b in [S]+list(product(axes,(0,1))):
                old=origin(d,pi,j,b)
                assert exists(old)
                word,key,k=old
                w,kprime,ordinal=act(old,pi)
                D=dmap(L[word][key][1],pi)
                Dfix=D[inc.index((i0,i1))]+D[inc.index((i1,i0))]
                amp=(2 if (j,b)==S else -1)*a if kprime[0] in ('src','tgt') and n in edge else 0
                actual=expand(f+(p+4*q)*sum(w[i] for i in edge)+w[2]+2*p*Dfix+amp-base)
                if (j,b)==S:
                    expected=2*a*int(n in edge)
                    if n in edge:
                        _,outs,minority,selector=kprime[2:]
                        assert (2,*outs)[minority]==2
                        outer=next(iter(edge-{n}))
                        assert selector[(2,*outs).index(outer)]==1
                        own=(n,0)
                elif j not in edge:
                    expected=0
                elif j!=n:
                    expected=8*q
                else:
                    expected=(6*p if b else -2*p)+8*q-a
                assert expand(actual-expected)==0
                grades[(j,b)]=actual
                raw_rows+=1
            if n in edge:
                assert own==(n,0)
                assert grades[(n,0)].subs(F["values"])<0
                assert all(score.subs(F["values"])>=0 for tag,score in grades.items() if tag!=(n,0))
            else:
                assert own is None
                assert all(score.subs(F["values"])>=0 for score in grades.values())
            raw+=1
assert raw==54 and raw_rows==378 and trans==126

checks=[]
for m in (2,3,4,5,8,9,16,25,27,32,49):
    seen=set()
    fonly=Counter()
    weights={0:set(),1:set(),2:set(),3:set()}
    for t in product(range(m),repeat=3):
        x=sum(t)%m
        ys=tuple((ti-x)%m for ti in t)
        fonly[ys]+=1
        seen.add((*ys,x))
        for w in weights: weights[w].add((*ys,w*x%m))
        assert tuple((yi+x)%m for yi in ys)==t
    assert len(seen)==m**3
    assert len(fonly)==m**3//gcd(m,2) and set(fonly.values())=={gcd(m,2)}
    for w in weights: assert len(weights[w])==m**3//gcd(m,2,w)
    assert all((sum(z[:3])+2*z[3])%m==0 for z in seen)
    checks.append((m,len(fonly),len(seen)))
print("Extended exact replay: raw profiles/rows/transports =",raw,raw_rows,trans)
print("Modulus, old image, augmented image:",checks)

checks2=0
for h in range(1,7):
    m=2**h
    invisible=m//2
    for W,w3 in product(range(-6,7),repeat=2):
        bad=[r for r in range(m) if (W*invisible+w3*r)%m==0]
        fixed_detects=not bad
        carried_detects=(W+w3)*invisible%m!=0
        assert fixed_detects==(W%2==1 and w3%m==0)
        assert carried_detects==((W+w3)%2==1)
        checks2+=1
# Exact example: all native f_i vanish in Z/4 with nonzero source and all literal quarter constraints.
t=(2,2,2)
m=4
x=sum(t)%m
assert tuple((ti-x)%m for ti in t)==(0,0,0) and x==2
assert (x+2*1)%4==0 and (x+2*x)%4==2
print("Same fixed quarter vs true carried third mark: weight-depth tests =",checks2)
