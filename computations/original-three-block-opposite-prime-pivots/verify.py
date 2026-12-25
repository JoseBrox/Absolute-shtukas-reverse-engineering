from collections import Counter, defaultdict
from functools import lru_cache, reduce
from itertools import product
from math import gcd, lcm, prod, isqrt
import hashlib, json, subprocess, sys
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import hermite_normal_form
from sympy.polys.matrices import DomainMatrix

REV='d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e'
ROOT=sys.argv[1]
def readgit(path):
    return subprocess.check_output(['git','-C',ROOT,'show',REV+':'+path]).decode()
if len(sys.argv)==3 and sys.argv[2]=='-':
    census=sys.stdin.read()
else:
    with open(sys.argv[2],encoding='utf-8') as f: census=f.read()
data=json.loads(census)
records=json.loads(readgit('computations/three-original-pattern-blocks/verify.js').split('const P = ',1)[1].split(';\n\nfunction',1)[0])
pat=(1,3)
record,= [row for row in records if tuple(row['B'])==pat]
old={i for i,x in enumerate(record['pay']) if x!='.'}
assert len(old)==128 and sum(len(r['B']) for r in records)==8
assert all(sum(r['pay'][i]!='.' for r in records)==1 for i in range(512))
W='LL HL LK HK MH KH MM KM'.split()
name={i:''.join(W[(i>>j)&7] for j in (0,3,6)) for i in range(512)}

def qv(bits): return sum(t<<i for i,t in enumerate(bits))
def rr(i): return qv([z in 'MK' for z in name[i]])
def cc(i): return qv([z in 'MH' for z in name[i]])
def k(i): return sum(z in 'LM' for z in name[i])
def ab_sum(v): return sum(((v>>j)&1)==((v>>(j+1))&1) for j in (0,2,4))
for i in name:
    assert k(i)==ab_sum(rr(i))+ab_sum(cc(i))
    assert all(((rr(i)>>j)&1)==((cc(i)>>(j+1))&1) for j in (0,2,4))
assert len({(rr(i),cc(i)) for i in name})==512
assert set(Counter(rr(i) for i in old).values())=={2}
assert set(Counter(cc(i) for i in old).values())=={2}
assert sum(k(i) for i in old)==384

def tp(a,b): return tuple(x*y for x in a for y in b)
A=hermite_normal_form(Matrix.diag(14,14,14,196).row_join(Matrix([14,4,49,14])))
B=hermite_normal_form(Matrix.diag(196,14,14,14).row_join(Matrix([14,4,49,14])))
assert A==Matrix([[14,0,0,0],[0,14,0,4],[0,0,14,7],[0,0,0,14]])
assert B==Matrix([[196,56,98,0],[0,2,0,0],[0,0,7,0],[0,0,0,14]])
assert A.det()==B.det()==14**4
Inverses=(A.inv(),B.inv())
def letter(z,s):
    return {'L':(1,0),'M':(0,1),'H':(7,2),'K':(2,(7 if s==0 else 7*(1-2*2221)))}[z]
@lru_cache(None)
def loc(w,b):
    if b: w=w[::-1]
    return tp(letter(w[0],0),letter(w[1],1))
@lru_cache(None)
def extra(w,b):
    return tuple(Inverses[b]*Matrix(loc(w,b)))
@lru_cache(None)
def vec(i,s):
    return reduce(tp,(loc(name[i][2*j:2*j+2],(s>>j)&1) for j in range(3)),(1,))
@lru_cache(None)
def exact(i,s):
    x=reduce(tp,(extra(name[i][2*j:2*j+2],(s>>j)&1) for j in range(3)),(14**k(i),))
    m=lcm(*(int(y.q) for y in x))
    flag=next((d for d in range(7) if 14**d%m==0),None)
    assert flag is not None
    return m,tuple(int(m*y) for y in x)

@lru_cache(None)
def seat(i,s,p):
    y=[(j,x%p) for j,x in enumerate(vec(i,s)) if x%p]
    assert len(y)==1
    j,r=y[0]
    bits=[(j>>(5-l))&1 for l in range(6)]
    for l in range(3):
        if (s>>l)&1:
            bits[2*l],bits[2*l+1]=bits[2*l+1],bits[2*l]
    pos=qv(bits)
    assert pos==(rr(i) if p==2 else cc(i))
    return pos,r

for i in name:
    for s in pat:
        exact(i,s)
        for p in (2,7):
            seat(i,s,p)
    for p in (2,7):
        assert seat(i,1,p)==seat(i,3,p)
eligible={i for i in name if gcd(*(exact(i,s)[0] for s in pat))==1}
assert old<=eligible and len(eligible-old)==216

def readrow(i,s):
    a=vec(i,s)[63]
    return a*14**(k(i)-5) if k(i)>=5 else 0
READ={i:tuple(readrow(i,s) for s in pat) for i in name if any(readrow(i,s) for s in pat)}
assert READ=={310:(2,2),422:(2,2),436:(2,2),438:(14,14),439:(-31087,-31087),446:(7,-31087),502:(7,7)}
assert all(exact(i,s)[0]==1 for i,s in product(READ,pat))
def clips(S):
    a={i:READ[i] for i in S&READ.keys()}
    div=tuple(gcd(*(v[j] for v in a.values())) for j in (0,1))
    if not all(div): return False
    for p in (2,7,4441):
        ids=[{i for i,v in a.items() if v[j]//div[j]%p} for j in (0,1)]
        if not (all(ids) and len(ids[0]|ids[1])>=2):return False
    return True

def shapes(rm,ins):
    E=[(rr(i),64+cc(i)) for i in rm]+[(64+cc(i),rr(i)) for i in ins]
    adj=defaultdict(list)
    for i,(a,b) in enumerate(E): adj[a].append((b,i))
    C=set()
    def dfs(start,a,seen,emask,m):
        for b,e in adj[a]:
            if b==start:
                C.add((emask|1<<e,m+1))
            elif b>start and b not in seen:
                dfs(start,b,seen|{b},emask|1<<e,m+1)
    for a in adj:dfs(a,a,{a},0,0)
    @lru_cache(None)
    def split(todo):
        if not todo:return {()}
        l=todo&-todo
        return {tuple(sorted((*rest,m))) for mask,m in C if (mask&l) and mask&todo==mask
                 for rest in split(todo^mask)}
    return {"+".join(map(str,s)) for s in split((1<<len(E))-1)}

stat=Counter(); witnessstat=Counter(); typestat=Counter()
obs=Counter(); seen=set(); oldClips=clips(old)
assert not oldClips
for typ,rm,ins,witness in data['rows']:
    r=tuple(rm); a=tuple(ins)
    assert (r,a) not in seen
    seen.add((r,a))
    assert len(set(r))==len(set(a))==6 and set(r)<=old and set(a)<=eligible-old
    S=(old-set(r))|set(a)
    assert Counter(map(rr,r))==Counter(map(rr,a))
    assert Counter(map(cc,r))==Counter(map(cc,a))
    assert sum(map(k,S))==384 and clips(S)
    geom=shapes(r,a)
    assert geom and typ in geom and geom<={'4+4+4','4+8','6+6','12'}
    typ=';'.join(sorted(geom))
    typestat[typ]+=1
    bad=[]
    for col in range(64):
        group=sorted(i for i in S if seat(i,1,7)[0]==col)
        assert len(group)==2
        for s in pat:
            m=[exact(i,s)[0] for i in group]
            if all(x%7==0 for x in m):
                bad.append((s,col,group,m))
    wc=[(s,col,grp,m) for s,col,grp,m in witness]
    assert sorted(bad)==sorted(wc) and {x[0] for x in bad}==set(pat)
    stat[len(bad)]+=1
    for s,col,g,m in bad:
        witnessstat[s,col]+=1
    if {(1,62),(3,59)}<={(s,c) for s,c,_,_ in bad}:obs['core']+=1
    else:
        assert (3,58) in {(s,c) for s,c,_,_ in bad}
        assert any((1,c) in {(s,d) for s,d,_,_ in bad} for c in (46,63))
        obs['exception']+=1
print('census SHA-256',hashlib.sha256(census.encode()).hexdigest())
print('actual physical local lattices; 1024 exact least multipliers / 2048 residue seats; 216 eligible outside')
print('candidate cycle decomposition types',dict(sorted(typestat.items())))
print('bilateral zero coordinates in actual normalized mod-7 target',dict(sorted(stat.items())))
print('common 1:62 and 3:59 versus exceptional matched pairs',dict(sorted(obs.items())))

def line(v,p):
    x,y=[t%p for t in v]
    if x:return y*pow(x,-1,p)%p
    return p if y else -1

def cost(v): return sum(a*a for a in v)
@lru_cache(None)
def states(i):
    m=[exact(i,s)[0] for s in pat]
    res={}
    for xs in product(range(-7,7),repeat=2):
        v=tuple(a*b for a,b in zip(m,xs))
        p=(line(v,2),line(v,7))
        if min(p)<0:continue
        val=(cost(v),v)
        if p not in res or val<res[p]:res[p]=val
    return res

def cycles(S):
    neigh={}
    for p,row in ((2,rr),(7,cc)):
        pats=defaultdict(list)
        for i in sorted(S):pats[row(i)].append(i)
        assert all(len(js)==2 for js in pats.values())
        for a,b in pats.values():
            neigh[a,p]=b
            neigh[b,p]=a
    left=set(S)
    while left:
        i=min(left); x=i;p=2
        seq=[]
        while True:
            seq.append((x,p));left.remove(x)
            x=neigh[x,p];p=9-p
            if x==i:break
        assert p==2
        yield seq

def min_cycle(seq):
    # Store canonical minimizing vectors, not only optimum value.
    i0,p0=seq[0]
    best=None
    for first,(w0,v0) in states(i0).items():
        prev={first:(w0,(v0,))}
        for j in range(1,len(seq)):
            i=seq[j][0]
            pp=0 if seq[j-1][1]==2 else 1
            nxt={}
            for new,(costnew,v) in states(i).items():
                vals=[(w*costnew,path+(v,)) for term,(w,path) in prev.items() if term[pp]!=new[pp]]
                if vals:nxt[new]=min(vals)
            prev=nxt
        pp=0 if seq[-1][1]==2 else 1
        for last,val in prev.items():
            if last[pp]!=first[pp] and (best is None or val<best):best=val
    assert best is not None
    return best

cycs=list(cycles(old))
prices={}; localcost=1
for C in cycs:
    val,vs=min_cycle(C)
    localcost*=val
    prices.update((i,v) for (i,p),v in zip(C,vs))
assert len(prices)==128 and prod(cost(v) for v in prices.values())==localcost
def check_local(sector, coeffs):
    for p,row in ((2,rr),(7,cc)):
        comps=defaultdict(list)
        for i in sector:
            v=coeffs[i]
            assert all(a%exact(i,s)[0]==0 for a,s in zip(v,pat))
            coords=[a*seat(i,s,p)[1] for a,s in zip(v,pat)]
            comps[row(i)].append(line(coords,p))
        assert all(len(js)==2 and len(set(js))==2 and -1 not in js for js in comps.values())
check_local(old,prices)
oldv=[tuple(map(int,v.split(','))) for v in record['fixed'].split(';')]
oldv.insert(record['knob'],tuple(map(int,record['knobVector'])))
old_graph=dict(zip(sorted(old),oldv))
check_local(old,old_graph)
origcost=prod(cost(v) for v in oldv)
def exact_det(rows):
    return int(DomainMatrix.from_list(rows,ZZ).det())
pure=[]
for s in pat:
    ns=[i for i in sorted(old) if int(record['pay'][i])==s]
    assert len(ns)==64
    pure.append(exact_det([vec(i,s) for i in ns]))
reserve=prod(pure)**2
assert 0<localcost<origcost<reserve
factor=[]
r=localcost
for p in (2,3,5,7,13,17,29,53,197):
    e=0
    while r%p==0:r//=p;e+=1
    if e:factor.append((p,e))
print('old physical residue cycles',dict(sorted(Counter(map(len,cycs)).items())))
print('old exact local source squared minimum factor powers:',factor,'residual',r)
print('old supplied all-prime source squared volume and paying pure square digits',len(str(origcost)),len(str(reserve)))
print('old exact local minimum digits',len(str(localcost)))
print('old exact local optimum coefficient SHA-256', hashlib.sha256(json.dumps(sorted(prices.items()),separators=(',',':')).encode()).hexdigest())
print('actual literal pure determinant hashes',*(hashlib.sha256(str(x).encode()).hexdigest() for x in pure))


def exponent(p,x):
    if not x:return 999
    u,v=abs(int(x.p)),int(x.q)
    ans=0
    while u%p==0:u//=p;ans+=1
    while v%p==0:v//=p;ans-=1
    return ans
weights={(0,2):(1,1,0,2),(0,7):(1,0,1,2),
         (1,2):(2,1,0,1),(1,7):(2,0,1,1)}
def powers(w,b,p):
    return min(exponent(p,x) for x in extra(w,b))
for b,p,w in product(range(2),(2,7),W):
    spos,=[a for a,x in enumerate(loc(w,b)) if x%p]
    assert -powers(w,b,p)==weights[b,p][spos]
@lru_cache(None)
def surplus(i,s,p):
    return k(i)+sum(powers(name[i][2*j:2*j+2],(s>>j)&1,p) for j in range(3))
def pref(i):
    vr={s:tuple(surplus(i,s,p) for p in (2,7)) for s in pat}
    assert all((u-v)%2==0 for u,v in vr.values())
    assert (vr[1][0]-vr[3][0])%2==1 and (vr[1][1]-vr[3][1])%2==1
    poss=[s for s,a in vr.items() if a==(0,0)]
    assert len(poss)<=1
    return poss[0] if poss else None

preferred={i:pref(i) for i in name}
assert all(preferred[i] is not None for i in old)
for i in old:
    s=preferred[i]
    assert abs(prices[i][pat.index(s)])==1 and prices[i][pat.index(4-s)]==0
    assert exact(i,s)[0]==1
    assert all(old_graph[i][pat.index(s)]%p for p in (2,7))
types=Counter(); names_missing=Counter()
for typ,rm,ins,witness in data['rows']:
    S=(old-set(rm))|set(ins)
    nozero=[i for i in S if preferred[i] is None]
    names_missing[len(nozero)]+=1
    counts=[Counter((seat(i,s,p)[0],s) for i in S if (s:=preferred[i]) is not None) for p in (2,7)]
    if not nozero:
        assert not all(len(occ)==128 and max(occ.values())==1 for occ in counts)
    types[(len(nozero),tuple(sum(v-1 for v in occ.values()) for occ in counts))]+=1
print('number of names without a two-prime zero-surplus seat',dict(sorted(names_missing.items())))

def try_pivot(v,space,p):
    x=[w%p for w in v]
    for j in range(64):
        if not x[j]:continue
        if j in space:
            a=x[j]
            x[j:]=[(b-a*c)%p for b,c in zip(x[j:],space[j][j:])]
        else:
            c=pow(x[j],-1,p)
            space[j]=[c*a%p for a in x]
            return True
    return False

bounds=[]
for p in (2221,4409,4801,4441):
    assert all(p%d for d in range(2,1+isqrt(p)))
    rec=[]
    for s in pat:
        piv={}
        for i in sorted(old):
            if preferred[i]==s:try_pivot(vec(i,s),piv,p)
        d=64-len(piv)
        chosen=Counter()
        for m,i in sorted((exact(i,s)[0],i) for i in old if preferred[i]!=s):
            if try_pivot(vec(i,s),piv,p):chosen[m]+=1
        assert len(piv)==64 and d==sum(chosen.values())
        rec.append((d,sorted(chosen.items())))
    lower=prod((1+m*m)**a for d,row in rec for m,a in row)
    bounds.append(lower)
    print('outside prime',p,'preferred sheet deficiencies and least weighted spanning complements',rec,'price lower',lower)
assert 1<max(bounds)<=origcost and origcost<reserve

unions=[]
for s in pat:
    P={}
    for i in name:
        if preferred[i]==s:try_pivot(vec(i,s),P,2221)
    unions.append(len(P))
assert unions==[51,51]
assert 10**9*origcost<reserve
print('all zero-surplus offers modulo 2221',unions,'universal source cost lower',2**26)
print('active address word k (r,c) multipliers clipped-row surplus-s1,s3')
for i in sorted(READ):
    print(i,name[i],k(i),(rr(i),cc(i)), tuple(exact(i,s)[0] for s in pat), READ[i],tuple(tuple(surplus(i,s,p) for p in (2,7)) for s in pat))
assert {i for i in READ if preferred[i] is not None}=={436,439}
print('only 436 and 439 are possible; when both present clipped index >=',2*31087)
