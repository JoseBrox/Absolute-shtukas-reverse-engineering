"""Exact all-subgroup linear-character constraints for BP6.
Character tables: standard S4, A5, and SL(2,3) (binary tetrahedral).
All operations in Z[z]/Phi_N(z); N=12 or 30.
"""
from itertools import permutations, product

# Phi_12=z^4-z^2+1; Phi_30=z^8+z^7-z^5-z^4-z^3+z+1.
def cyclotomic(N):
    p={12:[1,0,-1,0,1],30:[1,1,0,-1,-1,-1,0,1,1]}[N]
    d=len(p)-1
    one=(1,)+(0,)*(d-1)
    def mulz(a):
        return (-a[-1]*p[0],)+tuple(a[i-1]-a[-1]*p[i] for i in range(1,d))
    powers=[one]
    for i in range(N):powers.append(mulz(powers[-1]))
    assert powers[-1]==one and len(set(powers[:-1]))==N
    def sh(a,k):
        return tuple(sum(a[i]*powers[(i+k)%N][j] for i in range(d)) for j in range(d))
    return one,powers,sh

def calc(name):
    if name=='SL2(3)':
        els=[(a,b,c,d) for a,b,c,d in product(range(3),repeat=4) if (a*d-b*c)%3==1]
        e=(1,0,0,1);N=12
        def mul(x,y):
            a,b,c,d=x;w,z,r,s=y
            return ((a*w+b*r)%3,(a*z+b*s)%3,(c*w+d*r)%3,(c*z+d*s)%3)
    else:
        n=4 if name=='S4' else 5
        def parity(x):return sum(x[i]>x[j] for i in range(n) for j in range(i+1,n))%2
        els=[x for x in permutations(range(n)) if n==4 or parity(x)==0]
        e=tuple(range(n)); N=12 if n==4 else 30
        def mul(x,y):return tuple(x[y[i]] for i in range(n))
    ind={x:i for i,x in enumerate(els)}; E=ind[e];size=len(els)
    tab=[[ind[mul(x,y)] for y in els] for x in els]
    inv=[row.index(E) for row in tab]
    def order(i):
        k=1;j=i
        while j!=E:j=tab[j][i];k+=1
        return k
    orders=list(map(order,range(size)))
    one,powers,shift=cyclotomic(N)
    def const(x):return tuple(x*y for y in one)
    def conj(a):return tuple(sum(a[i]*powers[-i%N][j] for i in range(len(a))) for j in range(len(a)))
    if name=='S4':
        def chars(i):
            g=els[i]; fixed=sum(a==b for a,b in enumerate(g));o=orders[i];sgn=(-1)**parity(g)
            # standard rep, sign twist; 2-dim via action on pair partitions.
            k2=2 if o==1 or (o==2 and fixed==0) else -1 if o==3 else 0
            return list(map(const,[1,sgn,k2,fixed-1,(fixed-1)*sgn]))
    elif name=='A5':
        t=orders.index(5); cl={tab[tab[x][t]][inv[x]] for x in range(size)}
        phi=tuple(one[j]+powers[N//5][j]+powers[(-N//5)%N][j] for j in range(len(one)))
        phib=tuple(one[j]-phi[j] for j in range(len(one)))
        def chars(i):
            o=orders[i]
            if o==5:return [one,phi if i in cl else phib,phib if i in cl else phi,const(-1),const(0)]
            return list(map(const,{1:[1,3,3,4,5],2:[1,-1,-1,0,1],3:[1,0,0,1,-1]}[o]))
    else:
        Q={i for i in range(size) if orders[i] in (1,2,4)}; assert len(Q)==8
        t=orders.index(3);coset1={tab[t][q] for q in Q}
        def chars(i):
            k=0 if i in Q else 1 if i in coset1 else 2
            tr={1:2,2:-2,3:-1,4:0,6:1}[orders[i]]
            return [one,powers[k*N//3],powers[(2*k*N//3)%N],const(tr*tr-1),const(tr),shift(const(tr),k*N//3),shift(const(tr),2*k*N//3)]
    C=list(map(chars,range(size)));dim=[a[0] for a in C[E]]
    assert sum(x*x for x in dim)==size
    def inner(h,chi,i):
        a=[0]*len(one)
        for g in h:
            y=shift(C[g][i],-chi[g]%N)
            for k,v in enumerate(y):a[k]+=v
        assert not any(a[1:]) and a[0]%len(h)==0
        return a[0]//len(h)
    # Enumerate subgroups by adding a generator to each subgroup already found.
    def extend(h,g):
        front=[E];gens=list(h)+[g]
        seen={E}
        while front:
            x=front.pop()
            for y in gens:
                z=tab[x][y]
                if z not in seen:seen.add(z);front.append(z)
        return frozenset(seen)
    trivial=frozenset({E}); H={trivial:()};todo=[trivial]
    while todo:
        h=todo.pop()
        for g in range(size):
            if g in h:continue
            j=extend(h,g)
            if j not in H:H[j]=H[h]+(g,);todo.append(j)
    # Enumerate all 1D characters: assignments on subgroup generators, check all relations via BFS.
    allrows=set();cyclicrows=set();num=0
    for h,gens in H.items():
        for vals in product(*(range(0,N,N//orders[g]) for g in gens)):
            v={E:0};front=[E];bad=False
            while front and not bad:
                x=front.pop()
                for g,a in zip(gens,vals):
                    y=tab[x][g]; b=(v[x]+a)%N
                    if y in v:
                        if v[y]!=b:bad=True;break
                    else:v[y]=b;front.append(y)
            if bad:continue
            assert set(v)==set(h)
            row=tuple(inner(h,v,i) for i in range(len(dim)))
            assert min(row)>=0
            allrows.add(row);num+=1
            if max(orders[g] for g in h)==len(h):cyclicrows.add(row)
    for i,j in product(range(len(dim)),repeat=2):
        a=[0]*len(one)
        for g in range(size):
            for k,v in enumerate(conj(C[g][j])):
                for l,w in enumerate(shift(C[g][i],k)):a[l]+=v*w
        assert a==list(const(size if i==j else 0))
    # At full G, every unit row is equivalent to an irreducible induced from a linear character.
    print(name,len(H),'subgroups',num,'linear characters;',len(allrows),'distinct monomial constraints')
    def minpole(rows,M=4,trivial_zero=False):
        for m in range(2,M+1):
            # Parseval forces |n_i|<=m and squared norm<=m^2. Solve final coordinate from degree.
            for v in product(range(-m,m+1),repeat=len(dim)-1):
                rem=m-sum(x*y for x,y in zip(v,dim));d=dim[-1]
                if rem%d:continue
                w=v+(rem//d,)
                if min(w)>=0 or sum(x*x for x in w)>m*m or (trivial_zero and w[0]!=0):continue
                if all(sum(x*y for x,y in zip(row,w))>=0 for row in rows):return m,w
        return None
    cyc=minpole(cyclicrows);full=minpole(allrows);zero=minpole(allrows,trivial_zero=True)
    print('  cyclic, full, full with n_trivial=0:',cyc,full,zero)
    if name=='S4':
        assert cyc[0]==2 and all(tuple(int(j==i) for j in range(5)) in allrows for i in range(5))
        assert full is None
    elif name=='SL2(3)':assert full[0]==2 and all(sum(x*y for x,y in zip(row,(0,0,0,0,1,1,-1)))>=0 for row in allrows)
    else:
        assert full[0]==3 and zero[0]==4
        for w in [(1,1,1,-1,0),(0,-1,1,1,0)]:assert all(sum(x*y for x,y in zip(row,w))>=0 for row in allrows)
for name in ['S4','SL2(3)','A5']:calc(name)
