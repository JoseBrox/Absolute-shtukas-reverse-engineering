"""Independent A239 order-eight pairing replay using AP182's Tate engine.
A205's actual strict class and A239's compact-support formula are inputs.
No integral higher cocycle coordinates are constructed.
"""
from check_c36_tame_parity import *
from collections import Counter

def row128(g):
 a=rho(g,512)[3]-np.eye(5,dtype=np.int64)[3]
 assert np.all(a%4==0)
 return a//4%128

def mpow(g,e):
 if e<0:g=inv(g,512);e=-e
 a=(1,0,0,1)
 while e:
  if e&1:a=mm(a,g,512)
  g=mm(g,g,512);e//=2
 return a

def word_act(T,x,v,k):
 e,c=x
 c=T.F.mul(c,T.F.pow(T.F.zeta,k*e))
 return e,T.F.pow(c,T.p**(v%T.F.n))

def check119():
 assert 160**2-25585==15
 for g in product(range(16),repeat=4):
  a,b,c,d=g
  if not(a%2 and b%2==c%2==0 and d%4==1):continue
  t=row128(g)%8
  assert t[0]==0 and 2*t[4]%8==4*(b//2%2) and 4*t[2]%8==4*(c//2%2)
 results={}
 for p in (5,7,17,43):
  T=Tame(p);L,v=T.kodd(Q(119,215));it=v*((p-1)//2)-L
  stats=Counter();runs=0
  for d,ys in product((1,3),range(2)):
   T.prepare(d,ys)
   if T.mark_sign!=(1,0):continue
   for ori in range(1,8,2):
    if (0,T.F.pow(T.F.zeta,2*pow(ori,-1,8)))!=T.i4:continue
    if ori*det(T.frame0,8)*d%8!=1:continue
    B=mm(T.frame0,(1,0,0,d),512)
    G=[mm(mm(inv(B,512),g,512),B,512) for g in ((p,0,0,1),(1,2,0,1))]
    G=[tuple((-a if g[3]%4==3 else a)%512 for a in g) for g in G]
    AA=np.vstack([rho(g,128)-np.eye(5,dtype=np.int64) for g in G])
    artg=mm(mpow(G[0],v),mpow(G[1],it),512);row=row128(artg);assert artg[2]//2%2==0
    cv=solve(AA.T,row,128);assert cv is not None and np.array_equal(AA.T@cv%128,row)
    a=T.mul(T.rat(215),T.s);assert T.pow(a,2)==T.rat(25585)
    # Norm-pair h0*h1=sqrt15; use norm to handle equal leading cancellation.
    x=T.rat(160)
    zz=T.div(T.rat(15),T.add(x,T.neg(a))) if a==T.neg(x) else T.add(x,a)
    h0=T.sqrt(zz)
    A=T.sign(T.div(word_act(T,a,v,it),a));assert A==artg[1]//2%2
    for sign in (0,1):
     rt=T.root(15,2);rt=T.neg(rt) if sign else rt
     h1=T.div(rt,h0);assert T.pow(h1,2)==T.div(T.rat(15),zz)
     h=T.sign(T.div(word_act(T,h1 if A else h0,v,it),h0))
     o4=T.sign(T.div(T.mul(T.rat(6),rt),T.root(540,2)))
     # All offsets for the first two m0 terms, both m4 offsets of fixed parity.
     ks=[T.kodd(Q(z)) for z in (-119,64715,540,1290)]
     for off0,off1,off2 in product(range(8),range(4),range(o4,4,2)):
      off=(off0,off1,off2,0)
      K=[[(ori*ks[i][gi]+(det(g,32)-1)*off[i])%8 for i in range(4)] for gi,g in enumerate(G)]
      X=np.array([[16*(a+2*b)%128,0,64*(d%2),0,32*c%128] for a,b,c,d in K],dtype=np.int64).ravel()
      w=solve(AA,X,128);assert w is not None and np.array_equal(AA@w%128,X)
      z=(64*h-int(row@w))%128;stats[z]+=1;runs+=1
  assert set(stats)=={{5:0,7:64,17:64,43:0}[p]}
  results[p]=next(iter(stats));print('119',p,runs,dict(stats),flush=True)
 assert sum(results.values())%128==0
 print('Independent 119 Artin sum 0 mod128; both long-factor pairings vanish on the pinned A205/A210/A223 inputs.')

if __name__=='__main__':check119()
