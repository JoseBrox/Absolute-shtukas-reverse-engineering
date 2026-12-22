"""AP26N: exact reproducible checks. Python 3, stdlib only. No inputs/network."""
from itertools import product, permutations, combinations
from math import gcd, prod

def mincap(exps, slots, b, p, h):
    n=len(b); base=[min(h,b[i]+exps[0][i]) for i in range(n)]
    gain=max(sum(max(0,base[j]-b[j]-exps[t][j]) for t,j in zip(slots,js)) for js in permutations(range(n),len(slots)))
    return sum(base)-gain

def det(cols):
    if len(cols)==1:return cols[0][0]
    return sum((-1)**i*c[0]*det([q[1:] for l,q in enumerate(cols) if l!=i]) for i,c in enumerate(cols))

def capped(exps,vecs,b,p,h):
    n=len(b); C=[tuple((p**min(h,b[i]+exps[0][i]) if i==j else 0) for i in range(n)) for j in range(n)]+[tuple(x*p**bi for x,bi in zip(z,b)) for z in vecs]
    g=p**(h*n)
    for q in combinations(C,n):
        g=gcd(g,det(q));
        if g==1:return 0
    v=0
    while g%p==0:g//=p;v+=1
    return v

def exhaustive():
    ncases=ngen=0
    for p in (2,3):
      for e0,e1 in [((1,1),(1,0)),((2,1),(1,1)),((1,1,1),(1,0,1)),((2,1,1),(1,1,0))]:
        if p==3 and sum(e0)>3:continue
        exps=(e0,e1,(0,)*len(e0)); slots=(1,2)
        opts=[[tuple(z) for z in product(*(range(0,p**a,p**b) for a,b in zip(e0,exps[t])))] for t in slots]
        for b in [(0,)*len(e0),tuple(i%2 for i in range(len(e0))),tuple(1-i%2 for i in range(len(e0)))]:
          for h in range(1,1+max(x+y for x,y in zip(e0,b))):
            target=mincap(exps,slots,b,p,h); best=h*len(e0)
            for z in product(*opts):
                got=capped(exps,z,b,p,h); assert got>=target;best=min(best,got);ngen+=1
            assert best==target;ncases+=1
    return ncases,ngen

def nativeflow(K0,K1,h,A,v):
    # Two tier-node transport against the twelve types b,x,y (x may be 0,1,2).
    from collections import defaultdict
    from math import comb
    c=defaultdict(int);w={};V=set();base=0
    def edge(i,j,cap,wt):
        c[i,j]+=cap;w[i,j]=wt;w[j,i]=-wt;V.update([i,j]);
    for tier,k in zip((-1,-2),(K0-K1,K1)):
        edge('s',tier,k,0); edge(tier,'t',k,0)
    for b,x,y in product(range(2),range(3),range(2)):
        j=(b,x,y);n=comb(2,x)*24**(4-b-x-y);br=b*int(A);a=min(h,v*(br+x+y));base+=n*a;edge(j,'t',n,0)
        for tier,e in zip((-1,-2),(br+x,br)):edge(tier,j,n,-max(0,a-v*e))
    flow=cost=0
    while True:
        D={'s':0};pr={}
        for i in range(len(V)-1):
            ch=False
            for (u,z),cap in list(c.items()):
                if cap and u in D and D.get(z,100000000)>D[u]+w[u,z]: D[z]=D[u]+w[u,z];pr[z]=u;ch=True
            if not ch:break
        if 't' not in pr:break
        path=[];z='t'
        while z!='s':u=pr[z];path.append((u,z));z=u
        q=min(c[e] for e in path);cost+=q*D['t'];flow+=q
        for u,z in path:c[u,z]-=q;c[z,u]+=q
    assert flow==K0
    return base,-cost

def explicit():
    count=0
    for v in range(0,5):
      for h in range(1,4*v+3):
        for A in (False,True):
            base,opt=nativeflow(26,25,h,A,v)
            a=min(h,3*v);mid=min(h,v);cross=max(min(h,2*v),max(0,min(h,4*v)-v)) if A else a
            assert opt==24*a+cross+mid;count+=1
            if v==1 and h<=4:print('chart v=1','ambient' if A else 'relative','h',h,'baseline',base,'gain',opt,'residual',base-opt)
    for K0,K1,w in ((26,25,76),(26,26,77),(25,25,75)):
        assert nativeflow(K0,K1,6,False,1)[1]==w
    return count

if __name__=='__main__':
    q,n=exhaustive(); print('small lattice/depth cases',q,'actual generator tuples across cases',n)
    print('full 25^4 output-axes, three-tier valuation/depth checks',explicit())

def capped_local(cols,p,h):
    # Elementary divisor elimination over Z/p^h. Pivot of smallest valuation divides all entries.
    P=p**h; A=[[c[i]%P for c in cols] for i in range(len(cols[0]))];total=0
    def val(x):
        if x==0:return h
        k=0
        while x%p==0:x//=p;k+=1
        return k
    while A:
        m=len(A);n=len(A[0]);e,i,j=min((val(a),i,j)for i,row in enumerate(A)for j,a in enumerate(row))
        if e==h: return total+m*h
        u=p**e; A[0],A[i]=A[i],A[0]
        for row in A:row[0],row[j]=row[j],row[0]
        inv=pow(A[0][0]//u,-1,P); A[0]=[x*inv%P for x in A[0]]
        A=[[(a-(row[0]//u)*z)%P for a,z in zip(row[1:],A[0][1:])] for row in A[1:]]
        total+=e
    return total

def crt_fixture():
    from random import Random
    d=14;pz=(2,7);r=3;rng=Random(226)
    # f=X^3+7X+9 is X^3+X+1 mod 2 and X^3+2 mod 7; both have no root.
    assert all(all((a**3+7*a+9)%p for a in range(p)) for p in pz)
    exp=((2,1,1),(1,1,0),(0,0,0));slots=(1,2);braw=(1,0,0)
    def mul(c): # multiplication of c on (1,X,X²), by repeated X mod f
        c=list(c);out=[]
        for _ in range(r):out.append(tuple(c));c=[-9*c[2],c[0]-7*c[2],c[1]]
        return out
    def gains_for(coeff,p):
        got=[]
        for b in ((0,0,0),braw):
            bas=[d**(b[j]+exp[0][j]) for j in range(3) for _ in range(r)]
            C=[tuple(x if i==j else 0 for i,x in enumerate(bas)) for j in range(len(bas))]
            for i,t in enumerate(slots):
                mm=[mul(l) for l in coeff[i]]
                for c in range(r):C.append(tuple(z*d**(b[j]+exp[t][j]) for j in range(3)for z in mm[j][c]))
            for h in range(1,5):got.append((capped_local(C,p,h),r*mincap(exp,slots,b,p,h)))
        return got
    # Find witnesses independently in each residue field, then CRT the resulting 18 coefficients.
    configs={}
    for p in pz:
        for n in range(1,501):
            coeff=[[[rng.randrange(p) for _ in range(r)] for j in range(3)] for i in slots]
            if all(a==b for a,b in gains_for(coeff,p)):configs[p]=coeff;break
        assert p in configs
    join=[[[next(z for z in range(d) if all(z%p==configs[p][i][j][k]for p in pz))for k in range(r)]for j in range(3)]for i in range(2)]
    assert all(a==b for p in pz for a,b in gains_for(join,p))
    # Expected no cap at unramified prime 3 from J0 directly.
    assert gcd(d,3)==1
    print('genuine multiplication-block CRT test: 2 primes, 2 embeddings, depths 1..4; r=3, D=9, coefficient checksum',sum(z for row in join for axis in row for z in axis))
if __name__=='__main__':crt_fixture()
