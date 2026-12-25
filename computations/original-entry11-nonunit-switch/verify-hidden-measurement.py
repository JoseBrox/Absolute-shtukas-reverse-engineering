from collections import defaultdict
from itertools import product

W,T=126,-98
def vp(x,p,h):
    if not x:return h
    k=0
    while k<h and x%p==0:k+=1;x//=p
    return k
def ideal(a,p,h):
    return min(h,a)
def data(p,r,n,h):
    b=vp(T,p,h+3)
    B=max(0,h-1-b)
    d=max(0,min(h,r)-1,min(r,B),min(B,n+2*r-2)-n)
    return b,d,min(h,d+1)
def projection(rows,keys,p,h):
    m=p**h
    rows=[{a:v%m for a,v in row.items() if v%m} for row in rows]
    hidden=set().union(*(row.keys() for row in rows))-set(keys)
    for k in sorted(hidden,key=repr):
        active=[(vp(row[k],p,h),i) for i,row in enumerate(rows) if k in row]
        if not active:continue
        val,i=min(active)
        b=rows.pop(i)
        d=p**val; u=pow(b.pop(k)//d,-1,m)
        b={a:v*u%m for a,v in b.items() if v*u%m}
        for v,j in ((row.get(k,0),j) for j,row in enumerate(rows)):
            if not v:continue
            assert v%d==0
            row=rows[j]; del row[k]
            for a,c in b.items():
                z=(row.get(a,0)-v//d*c)%m
                if z:row[a]=z
                else:row.pop(a,None)
        b={a:v*(m//d)%m for a,v in b.items() if v*(m//d)%m}
        if b:rows.append(b)
        rows=[row for row in rows if row]
    return rows
def raw_rows(p,r,n):
    rows=[]
    def add(*terms):
        d=defaultdict(int)
        for k,v in terms:
            if k is not None:d[k]+=v
        rows.append(dict(d))
    def amp(k):return ('A',k) if k<n else None
    for k in range(n):
        a=[None,amp(k)]+[('a',k,j) for j in range(2,p)]+[amp(k+1)]
        for j in range(p):
            x,u,y,v,s,t=[(lab,k,j) for lab in 'xuyvst']
            for weight in [W,T]:
                add((x,weight),(a[j],-weight))
                add((y,weight),(a[j+1],-weight))
            add((x,W*T),(u,W*T*p**r))
            add((y,W*T),(v,W*T*p**r),(('D',k),-W*T))
            add((y,W),(x,-W),(s,-p**(k+r)))
            add((v,W),(u,-W),(t,-p**(k+r)))
    add(('m',1),(amp(0),-W))
    add(('out',p**r),('m',-1),('slack',-p**(r+1)))
    return rows

systems=0
for p,r,n in product((2,7),(1,2,3,5),(1,2,4)):
    b=1 if p==2 else 2
    raw=raw_rows(p,r,n)
    for h in sorted({1,r,r+1,r+b,r+b+1,n+2*r+b-2,n+2*r+b-1,n+2*r+b}):
        rows=projection(raw,('out','m'),p,h)
        _,d,e=data(p,r,n,h)
        if h<=r:
            gs=[(1,0)]; n_expected=h
        elif e==r:
            gs=[(1,p**r),(0,p**(r+1))]; n_expected=2*h-r-1
        else:
            gs=[(p,0),(0,p**e)]; n_expected=2*h-e-1
        for x,m in gs:
            assert all((a.get('out',0)*x+a.get('m',0)*m)%p**h==0 for a in rows)
        dm=max((h-vp(a.get('m',0),p,h) for a in rows),default=0)
        xrows=projection(rows,('out',),p,h)
        dx=max((h-vp(a.get('out',0),p,h) for a in xrows),default=0)
        assert 2*h-dm-dx==n_expected
        assert dx==int(h>r+b)
        draw=min(h,1+max(r,2*r-2))
        hh=r+b+1 if r<3 else n+2*r-1+b
        assert (e!=draw)==(r+1<=h<hh)
        systems+=1

# Local witness with literal original 64-coordinate D4, not a surrogate array.
D4=[0]*64
for a in (26,28,29,42,46,47):D4[a]=1
for a in (19,35):D4[a]=-1
assert len([a for a in D4 if a])==8
def scale(a):return tuple(a*x for x in D4)
def al(a):return a[0]
def be(a,p,r):return a[0]+p**r*a[1]
def vector_row(x):return scale(x)
lifts=0
for p,r in product((2,7),(1,2,4,6)):
    b=1 if p==2 else 2
    for h in (1,r,r+b,r+b+1,r+b+4,2*r+b+7):
        m=p**h
        for k in (0,1,2,5):
            B=max(0,h-1-b);L=max(0,min(h,k+r)-1)
            C=min(B,r); WW=min(B,r+L)
            S=max(C,L); E=max(L,WW)
            a0=p**S; dk=a0+3*p**WW; aend=p*a0+4*p**E
            a=[j*a0 for j in range(p)]+[aend]
            for j in range(p):
                U1,V1=a[j],a[j+1]
                qmod=p**max(0,B-r)
                U2=(-U1//p**C)%qmod
                assert (U1+p**r*U2)%p**B==0
                dv=dk-(V1-U1)
                if B<=r+L: d2=0
                else: d2=(dv//p**r)%qmod
                V2=U2+d2
                U=(U1,U2);V=(V1,V2)
                for q in (W,T):
                    assert all(x%m==0 for x in vector_row(q*(al(U)-a[j])))
                    assert all(x%m==0 for x in vector_row(q*(al(V)-a[j+1])))
                assert all(x%m==0 for x in vector_row(W*T*be(U,p,r)))
                assert all(x%m==0 for x in vector_row(W*T*(be(V,p,r)-dk)))
                assert all((W*(x-y))%p**min(h,k+r)==0 for x,y in zip(V,U))
                lifts+=1

rec=0
for b,h,r,n in product((1,2),range(1,26),range(1,10),range(1,12)):
    B=max(0,h-1-b);t=h
    for k in reversed(range(n)):
        L=max(0,min(h,k+r)-1)
        S=max(L,min(B,r)); E=max(L,min(B,r+L))
        t=max(S,min(E,t)-1,0)
    assert t==max(0,min(h,r)-1,min(B,r),min(B,n+2*r-2)-n)
    rec+=1
print(f"EJ joint original-row projections: {systems}; exact suffix recurrence controls: {rec}")
print(f"EJ literal D4 through all 64 receiver coordinates: {lifts} local lifts")
print("EJ measured delay: r+1 first gap; n+2r-1+v_p(q4) late agreement for r>=3")
