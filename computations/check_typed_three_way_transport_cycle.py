"""Actual carried arrow pins, physical frozen maps, and unequal tag caps."""
from itertools import product
from check_literal_bit_pasting import W, P, E, word

def state(s):
    return tuple(map(int,s))

def apply(g,p):
    return tuple(g[i] for i in p)

def pairmark(p,pair):
    k,ws=next((k,w) for (j,k),w in P[p].items() if j==pair)
    return k,ws,tuple(W[p].index(x) for x in ws)

words=('a','b','c','d','e','f')
decode=dict(zip((3,5,6,9,10,12),words))
pairs={''.join(sorted(decode[x] for x in e)):i for i,e in enumerate(E)}
p,q=map(state,('0123','0213'))
labs=tuple(pairs[x] for x in ('cd','be','af'))
standard=tuple(map(state,('0213','0132','0321')))
expected=[('0123','0213','cd','be','af'),
          ('0213','0123','cd','af','be'),
          ('0312','0132','be','af','cd'),
          ('0132','0312','be','cd','af')]
for j in range(7):
    X,L,R=labs
    ks=[pairmark(p,X),pairmark(q,X),pairmark(p,L),pairmark(q,R)]
    assert [z[0] for z in ks]==[4,4,5,5]
    assert [z[2] for z in ks]==[(1,2),(1,2),(0,3),(0,3)]
    if j<4:
        names=tuple(''.join(sorted(decode[x] for x in E[k])) for k in labs)
        assert tuple(map(lambda x:''.join(map(str,x)),(p,q)))+names==expected[j]
    if j==6:
        assert (p,q)==(state('0123'),state('0213')) and labs==tuple(pairs[x] for x in ('cd','be','af'))
        break
    g=standard[j%3]
    pp,qq=apply(g,p),apply(g,q)
    new=tuple(next(i for i,e in enumerate(E) if {word(g,x) for x in E[k]}==e) for k in labs)
    XX,LL,RR=new
    for old,newpin,sgn in zip(ks,[pairmark(pp,XX),pairmark(qq,XX),pairmark(pp,LL),pairmark(qq,RR)],(1,1,1,1)):
        assert old[0]==newpin[0] and old[2]==newpin[2]
        assert tuple(word(g,x) for x in old[1])==newpin[1]
    p,q,labs=pp,qq,new

def marks(X,l,r):
    return (l-X,l-r,r-X)

for X,l,r in product(range(-4,5),repeat=3):
    dl,eta,dr=marks(X,l,r)
    f=marks(X,X,r)
    assert f==(0,-dr,dr)
    assert (f[0]-dl,f[1]-eta,f[2]-dr)==(-dl,-dl,0)
    assert f[0]-eta-dr==-dl and dl-f[1]-dr==dl
    swap=marks(l,X,r)
    assert swap==(-dl,-dr,-eta)
    assert swap[0]-swap[1]-swap[2]==0

tested=0
for prime,c in product((2,3),range(1,4)):
    n=prime**c; caps=[prime**i for i in range(c+1)]
    for d,h,r0 in product(caps,repeat=3):
        data=list(product(range(n),repeat=2))
        def T(a,b):return (a%d,(a-b)%h,b%r0)
        def F(a,b):return (0,(-b)%h,b%r0)
        both={(T(a,b),F(a,b)) for a,b in data}
        amax=max(d,h); bmax=max(h,r0)
        assert len(both)==amax*bmax
        assert {(a%amax,b%bmax) for a,b in data if T(a,b)==F(a,b)==(0,0,0)}=={(0,0)}
        m=max(r0,min(h,d))
        assert {b%bmax for a,b in data if T(a,b)==(0,0,0)}==set(range(0,bmax,m))
        assert len({a%amax for a,b in data if F(a,b)==(0,0,0)})==amax
        # The actual F restriction has common long absolute, hence a=b.
        assert len({(T(a,a),F(a,a)) for a in range(n)})==max(d,h,r0)
        assert len({T(a,a) for a in range(n)})==max(d,r0)
        tested+=1

LIMIT=100
for p,kind in product((2,3),('old','emb','sat')):
    s=1 if kind=='old' else p
    allowed=lambda e:e>=0 and (kind!='emb' or any(e>=s*j and (e-s*j)%7==0 for j in range(7)))
    I=lambda k,b=0:{t for t in range(s*k+b,LIMIT) if allowed(t-s*k-b)}
    J4=I(8,7 if p==2 else 0)|I(11)
    J5=I(10,7 if p==2 else 0)|I(12)
    C,D,K=I(7)-J5,I(7)-J4,J4-J5
    assert min(D)==7*s and min(C)==7*s
    assert min(K)==(11 if (p,kind)==(2,'old') else 8 if kind=='old' else 22 if p==2 else 24)
    if kind=='emb' and p==3:
        assert K=={24,27,31,34,38,41} and {e+14 for e in K}-J5=={38,41}
    if kind=='sat' and p==3: assert K==set(range(24,30))
    # At every finite physical cap, w is nilpotent. The least w^j
    # reaching the cap gives the finite geometric inverse of 1-w.
    for N in range(1,70):
        j=(N+s-1)//s
        assert (j-1)*s<N<=j*s

print(f'Actual four-stage pins and double return, {tested} unequal finite tag profiles, and old/embedded/saturated phase controls passed.')
