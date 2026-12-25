from math import gcd
from random import Random

# Literal six W coefficient columns. The finite carrier below is an
# independent algebra control for the two frames, not a physical W model.
COLS=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
n=17
zero=(0,)*n
unit=[tuple(int(i==j) for i in range(n)) for j in range(n)]
def add(*xs):return tuple(map(sum,zip(*xs)))
def scale(k,x):return tuple(k*a for a in x)
def mod(x,m):return tuple(a%m for a in x)
def sub(x,y):return add(x,scale(-1,y))
def filt(x,inds):return tuple(a if i in inds else 0 for i,a in enumerate(x))
def pi(b,x):return filt(x,range(b))
def leak(i):
    if i==12:return unit[4]
    if i==13:return add(unit[2],unit[6])
    return zero
def rho(f,x):return sub(pi(f,x),add(*(scale(x[i],leak(i)) for i in range(f,n)))) if f<n else x
def tt(i):return add(unit[i],leak(i))
def synth(A,B,C,D,E,F):
    return add(A,B,C,E),add(scale(2,A),C,D),add(C,scale(3,E),F)
def gens(end):
    a,b,c,d,e,f=end
    domains=[unit[:a],unit[b:],unit[:c],unit[d:],unit[:e],[tt(j) for j in range(f,n)]]
    return [tuple(t for s in col for t in scale(s,vec)) for col,dom in zip(COLS,domains) for vec in dom]
def flatten(y):return sum(y,())
def imlen(G,p,h):
    m=p**h
    rows=[list(mod(q,m)) for q in G]
    length=0
    ncol=len(rows[0]) if rows else 0
    for i in range(min(len(rows),ncol)):
        pv=None
        for r in range(i,len(rows)):
            for c in range(i,ncol):
                x=rows[r][c]
                if not x:continue
                k=0
                while x%p==0:x//=p;k+=1
                if pv is None or k<pv[0]:pv=(k,r,c)
                if k==0:break
            if pv and pv[0]==0:break
        if pv is None:break
        k,r,c=pv
        rows[i],rows[r]=rows[r],rows[i]
        for q in rows:q[i],q[c]=q[c],q[i]
        t=p**k
        u=rows[i][i]//t
        for j in range(i+1,len(rows)):
            x=rows[j][i]//t
            if x:
                for l in range(i,ncol):
                    rows[j][l]=(u*rows[j][l]-x*rows[i][l])%m
                assert rows[j][i]==0
        length+=h-k
    return length

from fractions import Fraction as Q
from itertools import combinations, product
def extreme(reads):
    return tuple((min if i%2==0 else max)(r[i] for r in reads) for i in range(6))
def membership(y,end,p,h):
    G=gens(end)
    return imlen(G+[flatten(y)],p,h)==imlen(G,p,h)
def early(end,x):
    a,b,c,d,e,f=end
    return sub(pi(b,x),pi(a,x)) if a<b else zero
def gate_full(y,end,p,h):
    a,b,c,d,e,f=end;m=p**h
    assert max(a,b)<min(c,d) and max(c,d)<min(e,f)
    y1,y2,y3=y;Y,W=pi(d,y2),rho(f,y3)
    nonpaid=(mod(sub(Y,pi(c,Y)),m)==zero and mod(sub(W,pi(e,W)),m)==zero)
    hneed=mod(scale(-1,early(end,add(W,scale(2,Y),scale(-3,y1)))),m)
    src=[scale(3,early(end,tt(i))) for i in range(f,e)]
    g1=imlen(src+[hneed],p,h)==imlen(src,p,h)
    S=sub(sub(W,Y),pi(b,sub(W,Y)))
    K0=set(range(b,min(e,f)))-set(range(b,a))-set(range(d,c))
    g2=all(S[i]%gcd(3,m)==0 for i in K0)
    return nonpaid,g1,g2

# The literal W coefficients on a deliberately finite split-frame
# algebra control, not a reconstruction of actual AV or W scores.
R=[(1,0,10,9,14,11),(5,4,10,9,16,13),(9,8,10,9,15,12)]
pairs=[extreme([R[i],R[j]]) for i,j in combinations(range(3),2)]
joint=extreme(R)
y=(add(unit[2],unit[4],unit[6]),unit[10],tt(16))
for pp in pairs:
    assert pp[0]<pp[1] and pp[5]<pp[4]
    assert early(pp,y[0])!=zero
assert joint[5]<joint[4]
ct=0
for p,h in ((2,1),(2,2),(3,1),(3,2),(3,3),(7,1)):
    m=p**h
    for pp in pairs:assert membership(y,pp,p,h) and all(gate_full(y,pp,p,h))
    z=gate_full(y,joint,p,h)
    assert z[0] and z[2] and all(z)==membership(y,joint,p,h)==(p==3 and h==1)
    rho3=gcd(3,m)
    pairout=set()
    allout=set()
    gpair=[scale(3,early(joint,tt(i))) for i in range(pairs[1][5],pairs[1][4])]
    gjoint=[scale(3,early(joint,tt(i))) for i in range(joint[5],joint[4])]
    c12=[scale(3,early(pairs[0],tt(i))) for i in range(pairs[0][5],pairs[0][4])]
    c23=[scale(3,early(pairs[2],tt(i))) for i in range(pairs[2][5],pairs[2][4])]
    im=lambda C: {mod(add(*[scale(t,v) for t,v in zip(ts,C)]),m)
                    for ts in product(range(m),repeat=len(C))}
    S12,S13,S23,SL=map(im,(c12,gpair,c23,gjoint))
    for u,v,w in product(range(m),repeat=3):
        x=add(scale(u,unit[2]),scale(v,unit[4]),scale(w,unit[6]))
        q=(x,y[1],y[2])
        tests=[mod(scale(3,early(pp,x)),m) for pp in pairs]
        if tests[0] in S12 and tests[1] in S13 and tests[2] in S23:
            a=mod(scale(3,early(joint,x)),m)
            pairout.add(a)
            if a in SL:allout.add(a)
        ct+=1
    assert allout==SL and len(pairout)==len(SL)*(m//rho3)

# Independent endpoint splicing control across all within-pair orders.
rng=Random(469)
splices=empty=0
for _ in range(1500):
    R0=[(rng.randrange(0,4),rng.randrange(0,4),rng.randrange(5,9),rng.randrange(5,9),
        rng.randrange(10,14),rng.randrange(10,14)) for j in range(rng.randrange(2,8))]
    end=extreme(R0);a,b,c,d,e,f=end
    labels=[next(j for j,r in enumerate(R0) if r[i]==end[i]) for i in range(6)]
    aa,bb,cc,dd,ee,ff=labels
    def choose(i,j):return extreme([R0[i],R0[j]])
    L=lambda z:set(range(max(z[0],z[1]),min(z[2],z[3])))
    Rr=lambda z:set(range(z[2],min(z[4],z[5])))
    assert L(end)<=L(choose(aa,ff))|L(choose(dd,ff))
    assert Rr(end)<=Rr(choose(cc,ff))
    k0=set(range(b,min(e,f)))-set(range(b,a))-set(range(d,c))
    assert k0==L(end)|Rr(end) and not L(end)&Rr(end)
    cert=extreme([R0[i] for i in (aa,bb,ee,ff)])
    assert cert[0:2]==end[0:2] and cert[4:6]==end[4:6]
    if choose(aa,bb)[4]<=choose(aa,bb)[5]:
        assert e<=f
        empty+=1
    splices+=1
phase=0
for lam,nu,ssgn in product((Q(1,200),Q(1,100)),(Q(1,500),Q(1,200)),(Q(7,8),Q(9,8))):
    s=min(lam,nu)/100
    th=ssgn*s
    rr=Q(3); ta1=Q(-1,2);ta3=Q(1,2);ta2=ta1+2*rr-nu
    assert ta1<ta3<ta2
    assert ta2-rr+th<ta1+rr-th
    assert ta2-rr+th < ta1+rr-3*nu/4 < ta1+rr-nu/4 < ta1+rr-th
    assert ta3-rr+th < Q(-1,8) < Q(1,8) < ta1+rr-th
    assert -rr-lam-th < -rr-3*lam/4 < -rr-lam/4 < -rr+th
    assert rr-th < rr+lam/4 < rr+3*lam/4 < rr+lam+th
    phase+=1
mixed=0
for p,h in ((2,2),(3,1),(3,2),(3,3),(7,1)):
    m=p**h
    native=gens(joint)
    for k in range(8):
        offset=mod(add(*(scale((i+2*k+1)%m,native[(11*i+7*k)%len(native)]) for i in range(12))),m)
        y0=tuple(offset[i:i+n] for i in range(0,3*n,n))
        test=tuple(mod(add(u,scale(k,v)),m) for u,v in zip(y0,y))
        for pp in pairs:
            assert membership(test,pp,p,h)
        nonpaid,early_ok,middle_ok=gate_full(test,joint,p,h)
        assert nonpaid and middle_ok
        assert early_ok==membership(test,joint,p,h)
        if p==3 and h==1:assert early_ok
        wfull=rho(joint[5],test[2])
        wpair=rho(pairs[1][5],test[2])
        shift=mod(sub(wfull,wpair),m)
        assert mod(sub(shift,add(zero,*(scale(shift[i],tt(i)) for i in range(pairs[1][5],joint[5])))),m)==zero
        assert all(x%gcd(3,m)==0 for x in shift)
        mixed+=1
print(f"{ct} exact three-pair versus joint receiver-quotient cases; literal full-row gates at 2,3,7")
print(f"{splices} genuine-interval splicing controls; {empty} earlier-extreme zero-overlap controls")
print(f"{phase} rational original endpoint-margin corners; both horns and full terminal overlap positive")
print(f"{mixed} general full-row direct membership controls, with joint paid terminal-shift verification")
