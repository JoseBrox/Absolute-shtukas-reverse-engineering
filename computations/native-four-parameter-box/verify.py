from fractions import Fraction as F
from itertools import combinations, product
from sympy import Matrix, zeros, eye, diag
from sympy.matrices.normalforms import hermite_normal_form

b=F(1,4800); v0=F(2,3); a0=F(3,4)
points=list(product((-b,b),(-b,b),(F(407,480),F(408,480)),(F(403,480),F(405,480))))
points += [(F(0),F(0),F(408,480),F(404,480)),(b/3,-b/4,F(815,960),F(404,480))]
def av(p):
    u,y,a1,a2=p
    return (a1,a2,F(400,480)), (v0-4*u-(F(7,2)+6*u)*y,v0+y,v0+4*u+(F(5,2)+6*u)*y)
v_all=sorted({x for p in points for x in av(p)[1]})
a_all=sorted({x for p in points for x in av(p)[0]})
order=sorted(v_all+a_all)
h=len(order)+3; n=2*h; ind={v:h+1+i for i,v in enumerate(order)}
Vm,VM,Am,AM=map(ind.get,(v_all[0],v_all[-1],a_all[0],a_all[-1]))
I=eye(n)
e=[I[:,i] for i in range(n)]
r={}
for i in range(Vm,n):
    r[i]=e[i]+e[n-1-i]
    for j in (i-1,i-2):
        if j>=Vm:r[i]+=e[j]
S=Matrix.hstack(*(e[:Vm]+[r[i] for i in range(Vm,AM)]+e[AM:]))
assert S.det() in (-1,1)
Si=S.inv()
upper=list(range(Am,AM))
central=list(range(Vm,VM))
G=Si*Matrix.hstack(*[e[i] for i in upper])
T=G[Am:AM,:]; K=G[Vm:VM,:]; Kap=G[:Vm,:]
assert T.is_upper and set(T.diagonal())=={1} and T!=eye(AM-Am) and K!=zeros(VM-Vm,AM-Am)
Mir={n-1-i for i in upper}
Pbasis=Matrix.hstack(Kap,*[eye(Vm)[:,i] for i in range(Vm) if i not in Mir])
assert Pbasis.det() in (-1,1)
Pi=Pbasis.inv(); Ti=T.inv()
spill=Si*Matrix.hstack(*[r[i] for i in range(AM,n)])
spill=spill*spill[AM:,:].inv()
assert spill[:AM,:]!=zeros(AM,n-AM)
def chart(col):
    x=Si*col[:n,:];y=Si*col[n:,:]
    add=spill*x[AM:,:]
    add[AM:,:]=zeros(n-AM,1)
    x=x-add;y=y-add
    zf=Pi*y[:Vm,:];z=zf[:len(upper),:]
    eta=y[Vm:VM,:]-K*z
    t=z-Ti*(y[Am:AM,:]-x[Am:AM,:])
    return Matrix.vstack(x,zf,eta,y[VM:Am,:],t,y[AM:,:])
C=Matrix.hstack(*[chart(eye(2*n)[:,i]) for i in range(2*n)])
assert C.det() in (-1,1)
def coeff(a,b,v):return Matrix.vstack(a*v,b*v)
pairs=sorted({(a,v,q) for p in points for a,v in zip(*av(p)) for q in (2,7)})
paid_masks={}
for a,v,q in pairs:
    aa,vv=ind[a],ind[v]
    raw=Matrix.hstack(*([coeff(1,0,e[i]) for i in range(aa)]+[coeff(0,1,e[i]) for i in range(aa,n)]+[coeff(1,1,r[i]) for i in range(vv,n)]+[coeff(1,q,e[i]) for i in range(vv)]))
    target=[1]*(2*n)
    for k,i in enumerate(upper):
        if i<aa:target[n+k]=q
        else:target[n+Am+k]=q
    for i in range(n+len(upper),n+Vm):target[i]=q
    for i in range(Vm,vv):target[n+i]=q
    assert hermite_normal_form(C*raw)==diag(*target),(a,v,q)
    mask={i for i,t in enumerate(target) if t!=1}
    assert paid_masks.setdefault((aa,vv),mask)==mask
print('physical rank in finite graph replay:',n,'dynamic levels:',len(v_all),len(a_all))
print('exact original raw HNFs:',len(pairs),'nonzero upper T, central K, terminal spill verified')
for (aa,vv),mask in paid_masks.items():
    for (aaa,vvv),mask2 in paid_masks.items():
        assert len(mask^mask2)==2*abs(aa-aaa)+abs(vv-vvv)
print('exact earlier-plus-transverse changed-axis counts:',len(paid_masks)**2)

Q=(2,7,7,2,2,7)
B=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
Rplus=((0,2,4),(1,2,4),(1,3,4),(1,3,5))
r1,r3=F(2,3),F(5,6)
rgrid=sorted(set(a0+p[0] for p in points))
rb=[r1,rgrid[0]-r1]+[y-x for x,y in zip(rgrid,rgrid[1:])]+[r3-rgrid[-1],1-r3]
rla=rb[:];rla[0]=rla[-1]=1-r3+r1
vstar=F(133,200); w=F(17,20)
grid=sorted(set(order+[vstar]));lb=[grid[0]]+[y-x for x,y in zip(grid,grid[1:])]+[1-grid[-1]]
lla=lb[:];lla[0]=lla[-1]=vstar+1-w
assert lla[0]==F(163,200)
assert rla[0]*lla[0]+F(1,60)==F(167,240)
D={(r,i): Matrix([v*w for v in B[r] for w in ((1,0),(0,1),(1,1),(1,Q[r]))[i]]) for r,i in product(range(6),range(4))}
price={(r,i):F(2+r*r+i*r+i,1+(r+i)%3) for r,i in D}
H={k:price[k]*D[k]*D[k].T for k in D}
def gram(ids):
 out=Matrix.zeros(6)
 for j in ids:out+=H[j]
 return out
G0=gram(D); checks=0; cache={}; tight=set()
def vp(n,p):
 n=abs(int(n));v=0;assert n
 while n%p==0:v+=1;n//=p
 return v
for pt in points:
 aa,vv=av(pt);ar=a0+pt[0]
 dr=(r1,1-r1,ar,1-ar,r3,1-r3)
 cap={z:F(0) for z in D}; marg=cap.copy(); Gsub=zeros(6); rate=[F(0)]*3
 for i,j in product(range(len(rb)),range(len(lb))):
  if i==0:R=Rplus[0]
  elif i==len(rb)-1:R=Rplus[3]
  elif i < len(rgrid)+1 and rgrid[i-1]<=ar:R=Rplus[1]
  else:R=Rplus[2]
  pair=lambda r: (0,3) if j==0 or (j<len(grid) and grid[j]<=vv[r//2]) else ((0,2) if j<len(grid) and grid[j]<=aa[r//2] else (1,2))
  ids=tuple((r,k) for r in R for k in pair(r))
  lam=rla[i]*lla[j]+(F(1,60) if (i,j)==(0,0) else 0)
  t=rb[i]*lb[j]
  if ids not in cache:
   det=int(Matrix.hstack(*(D[k] for k in ids)).det())
   expected=int(Matrix.hstack(*(Matrix(B[r]) for r in R)).det())**2
   for r in R:
    pp=pair(r);expected*=Q[r] if pp==(0,3) else (-1 if pp==(1,2) else 1)
   assert det==expected!=0
   cache[ids]=det,gram(ids)
  det, GG=cache[ids]; checks+=1
  for k in ids:cap[k]+=lam;marg[k]+=t
  Gsub+=lam*GG
  for l,p in enumerate((2,3,7)):rate[l]+=t*vp(det,p)
 assert all(x<=1 for x in cap.values()) and cap[4,0]==1
 assert all(marg[r,i]==dr[r]*(aa[r//2],1-aa[r//2],1-vv[r//2],vv[r//2])[i] for r,i in D)
 rest=zeros(6)
 for k in D:rest+=(1-cap[k])*H[k]
 assert G0-Gsub==rest
 assert rate==list(map(F,('7/6','1/3','5/6')))
 tight.update(k for k in D if cap[k]==1)
print('support price replay: genuine parameter points',len(points),'signed sectors',checks,'original label masses/caps',len(points)*24,'priced Gram identities',len(points))
print('tight labels, zero-based right/left:',sorted(tight))


# Independent changed-support calculation, using the same actual mass samples.
def literal_tube_check():
    params=[(a0+pt[0],*av(pt)) for pt in points]
    right_levels=sorted({r1,r3,*(u for u,*_ in params)})
    upper_levels=sorted({a for _,A,_ in params for a in A})
    central_levels=sorted({v for _,_,V in params for v in V})
    assert central_levels[-1]<upper_levels[0]
    count=len(params)
    right_atoms=[(r1,[Rplus[0]]*count),(1-r3,[Rplus[3]]*count)]
    for x,y in zip(right_levels,right_levels[1:]):
        z=(x+y)/2
        right_atoms.append((y-x,[Rplus[1] if z<u else Rplus[2]
                                  for u,*_ in params]))
    all_pairs={0,1,2}
    upper_width=upper_levels[-1]-upper_levels[0]
    left_axes=[(central_levels[0]-upper_width,[all_pairs]*count),
               (2-central_levels[-1]-upper_width,[set()]*count)]
    for x,y in zip(central_levels,central_levels[1:]):
        z=(x+y)/2
        left_axes.append((y-x,[{i for i,v in enumerate(V) if v>=z}
                               for _,_,V in params]))
    for x,y in zip(upper_levels,upper_levels[1:]):
        z=(x+y)/2
        masks=[{i for i,a in enumerate(A) if a>=z} for _,A,_ in params]
        left_axes.extend([(y-x,masks),(y-x,[all_pairs-mask for mask in masks])])
    assert sum(w for w,_ in right_atoms)==1 and sum(w for w,_ in left_axes)==2
    means={p:[F(0)]*count for p in (2,3,7)}
    changed={(i,j):F(0) for i,j in combinations(range(count),2)}
    for (rw,triples),(lw,masks) in product(right_atoms,left_axes):
        for i,(tr,mask) in enumerate(zip(triples,masks)):
            for p in (2,7):
                means[p][i]+=rw*lw*sum(Q[r]==p and r//2 in mask for r in tr)/6
            means[3][i]+=rw*lw*(tr in Rplus[1:3])/6
        for i,j in changed:
            if triples[i]!=triples[j] or masks[i]!=masks[j]:
                changed[i,j]+=rw*lw/2
    assert all(means[p]==[mu]*count for p,mu in
               [(2,F(7,36)),(3,F(1,18)),(7,F(5,36))])
    for (i,j),w in changed.items():
        u,A,V=params[i]
        U,AA,VV=params[j]
        assert w<=abs(u-U)+sum(abs(x-y) for x,y in zip(A,AA))+sum(abs(x-y) for x,y in zip(V,VV))/2
    print('independent literal tube bounds:',len(changed),'at',count,'4D points; all prime means agree')

def dyadic_hostile_check():
    hostile=[(b/4,-b/4,F(1629,1920),F(807,960)),
             (-b,b/2,F(815,960),F(404,480)),
             (3*b/4,F(0),F(1631,1920),F(809,960))]
    assert all(pt[2]!=other[2] and pt[3]!=other[3] for pt,other in combinations(hostile,2))
    r,z=b/2,b/16
    def span(cols):
        W={(0,0,0)}
        for v in cols:
            W=W|{tuple((x+y)%2 for x,y in zip(w,v)) for w in W}
        return W
    spaces=[]
    for pt in hostile:
        u,y,aa,aaa=pt
        A,V=av(pt)
        assert abs(u)<=b and abs(y)<=b and F(407,480)<=aa<=F(408,480)
        assert F(403,480)<=aaa<=F(405,480) and max(V)<min(A)
        tr=Rplus[1] if u>=r else Rplus[2]
        cols=[tuple(x*(Q[j] if V[j//2]>=v0+z else 1)%2 for x in B[j]) for j in tr]
        spaces.append(span(cols))
    assert spaces==[span([B[1],B[j]]) for j in [3,4,2]]
    assert len(set(map(frozenset,spaces)))==3 and all(len(W)==4 for W in spaces)
    assert set.intersection(*spaces)==span([B[1]])
    print('moved-upper hostile: three distinct original dyadic planes through the 1- line')

literal_tube_check()
dyadic_hostile_check()
