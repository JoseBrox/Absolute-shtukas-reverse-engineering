from itertools import product, combinations
from functools import reduce
from math import gcd,lcm
from sympy import Matrix,diag
from sympy.matrices.normalforms import hermite_normal_form

q=14
names=['LL','HL','LK','HK','MH','KH','MM','KM']
VA={'L':(1,0),'M':(0,1),'H':(7,2),'K':(2,7)}
VB=dict(VA,K=(2,-31087))
u=Matrix([14,4,49,14])
P=[hermite_normal_form(diag(*d).row_join(u)) for d in [(14,14,14,196),(196,14,14,14)]]
assert P==[Matrix([[14,0,0,0],[0,14,0,4],[0,0,14,7],[0,0,0,14]]),
           Matrix([[196,56,98,0],[0,2,0,0],[0,0,7,0],[0,0,0,14]])]
assert all(a.det()==q**4 for a in P)
def kron(x,y):return tuple(a*b for a in x for b in y)
def three(v):return kron(kron(v[0],v[1]),v[2])
def vp(x,p):
    x=abs(int(x))
    if not x:return 999
    j=0
    while x%p==0:j+=1;x//=p
    return j
def vv(x,p):return vp(x.p,p)-vp(x.q,p)
ks=[sum(c in 'LM' for c in n)for n in names]
N={};R={};D={}
for b in (0,1):
    for i,w in enumerate(names):
        x,y=w if not b else w[::-1]
        N[b,i]=kron(VA[x],VB[y])
        R[b,i]=tuple(P[b].inv()*Matrix(N[b,i])*q**ks[i])
        D[b,i]=tuple(min(vv(a,p) for a in R[b,i] if a) for p in (2,7))

words=[(i%8,i//8%8,i//64)for i in range(512)]
def bits(s):return [(s>>j)&1 for j in range(3)]
def zz(s,w,tab):return [tab[b,i] for b,i in zip(bits(s),w)]
res={}; ds={}; seatn=0
for i,w in enumerate(words):
 for s in range(8):
    raw=three(zz(s,w,N))
    for p,mark in [(2,'MK'),(7,'MH')]:
        unit=[j for j,x in enumerate(raw) if x%p]
        assert len(unit)==1;ix=unit[0];jword=0
        for j,b in enumerate(bits(s)):
            t=(ix>>(2*(2-j)))&3
            a0,a1=t>>1,t&1
            if b:a0,a1=a1,a0
            jword|=(a0+2*a1)<<(2*j)
        formula=sum((x in mark)<<j for j,x in enumerate(''.join(names[k]for k in w)))
        assert jword==formula
        res[i,p]=jword;seatn+=1
    ds[i,s]=tuple(sum(z[h] for z in zz(s,w,D))for h in range(2))
assert sum(sum(ks[x]for x in w)for w in words)==1536

active={i for i,w in enumerate(words) if sum(ks[x]for x in w)>=5 and
        any(three(zz(s,w,N))[-1] for s in range(8))}
hs=[436,422,310];ms=[439,446,502];tr=438
assert active==set(hs+ms+[tr])
data={};fullmul=0
for i in active:
    for s in range(8):
        rel=three(zz(s,words[i],R))
        ss=tuple(min(vv(a,p)for a in rel if a)for p in (2,7))
        n=reduce(lcm,[int(x.q)for x in rel],1)
        assert ss==ds[i,s] and n==2**max(0,-ss[0])*7**max(0,-ss[1])
        a=three(zz(s,words[i],N))[-1]*q**(sum(ks[x]for x in words[i])-5)
        w=s.bit_count()
        if i==tr:assert (ss,a,n)==((w,w),14,1)
        elif i in hs:
            e=bits(s)[hs.index(i)]
            assert (ss,a,n)==((w+1-2*e,w-1),2,7 if s==0 else 1)
        else:
            e=bits(s)[ms.index(i)]
            assert (ss,a,n)==((w-1,w+1-2*e),-31087 if e else 7,2 if s==0 else 1)
        data[i,s]=(int(a),n);fullmul+=1

def rank_cols(cc,p):
    k=len(cc[0]);Q={}
    for col in cc:
        v=[int(x)%p for x in col]
        for j in range(k):
            if not v[j]:continue
            if j not in Q:
                Q[j]=[x*pow(v[j],-1,p)%p for x in v];break
            z=v[j]
            v=[(a-z*b)%p for a,b in zip(v,Q[j])]
    return len(Q)
AA={1,2,5,6};BB={0,3,4,7}
roster=[[i for i,w in enumerate(words) if all(x in (BB if b else AA)
                  for x,b in zip(w,bits(s)))]for s in range(8)]
assert all(len(a)==64 for a in roster)
assert sorted(sum(roster,[]))==list(range(512))
ranks=0
for s,a in enumerate(roster):
    assert sum(sum(ks[x]for x in words[i])for i in a)==192
    assert all(ds[i,s]==(0,0)for i in a)
    cols=[three(zz(s,words[i],R))for i in a]
    assert all(x.q==1 for col in cols for x in col)
    for p in (2,7):
        assert sorted(res[i,p]for i in a)==list(range(64)) and rank_cols(cols,p)==64
        ranks+=1

def eligible(i,pair):
    return all(any(ds[i,s][h]==0 for s in pair)for h in (0,1))
special={0,1,2,4};singles={1,2,4};counts=[0,0,0,0]
pc=[[0,0],[0,0]];groups=cuts=seats=0
for pair in combinations(range(8),2):
    B=set(pair); Ss=B&singles; eligible_all=[i for i in range(512)if eligible(i,pair)]
    got=sorted(active.intersection(eligible_all))
    expect=([tr]if 0 in B else [])+sum(([hs[s.bit_length()-1],ms[s.bit_length()-1]]
                                         for s in Ss),[])
    assert got==sorted(expect)
    cat=3 if B<=special else 2 if Ss else 1 if 0 in B else 0
    counts[cat]+=1;pc[(pair[0]^pair[1]).bit_count()%2][int(cat==3)]+=1
    for s in B&special:
        for h,p,group in [(0,2,ms),(1,7,hs)]:
            candidates={i for i in eligible_all if ds[i,s][h]==0 and res[i,p]==63}
            assert candidates==({tr} if s==0 else {group[a.bit_length()-1]for a in Ss})
            seats+=1
    if cat==2:
        ih,ik=sorted(got,key=lambda x:x not in hs)
        assert len(got)==2 and all(data[ij,s][1]==1 for s in pair for ij in got)
        assert all(gcd(data[ih,s][0],data[ik,s][0])==1 for s in pair)
        assert all(data[ih,s][0]%2==0 and data[ik,s][0]%7==0 for s in pair)
    if cat!=3:continue
    kept=sorted(active&set(sum([roster[s]for s in pair],[])))
    assert kept==got
    for s in pair:
        indep=reduce(gcd,[abs(data[i,s][0])*data[i,s][1] for i in kept],0)
        graph=reduce(gcd,[abs(data[i,s][0]) for i in kept if i in roster[s]],0)
        assert indep==graph==(14 if s==0 else 1)
        cuts+=1
    remain=sorted(set(range(8))-B)
    for a in combinations(remain[1:],2):
        T={remain[0],*a};T2=set(remain)-T
        assert sorted(B|T|T2)==list(range(8)) and len(B&T)==len(T&T2)==len(T2&B)==0
        assert all(len(sum([roster[s]for s in I],[]))==64*len(I) for I in [B,T,T2])
        groups+=1
assert counts==[6,4,12,6] and pc==[[9,3],[13,3]]
print(f"FH: 512 actual names, {seatn} indexed ambient residue reads, {fullmul} whole clipped raw multiplier checks.")
print(f"{ranks} true sheet rank controls; 28 observed pairs, {seats} forced seat tests, {groups} complete triple partitions on the six successful pairs.")
print(f"Rank-zero/one-special-0/one-special-singleton/success classes: {counts}; odd/even successes: 3/3.")
print("The clipped integral equality is literal; no all-prime UNCUT or real assertion.")
