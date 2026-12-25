from fractions import Fraction as F
from itertools import product

def transpose(a):
    return [list(z) for z in zip(*a)]

def mul(a,b):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]

def sub(a,b):
    return [[x-y for x,y in zip(r,s)] for r,s in zip(a,b)]

def add(a,b):
    return [[x+y for x,y in zip(r,s)] for r,s in zip(a,b)]

def diag(d):
    return [[d[i] if i==j else 0 for j in range(len(d))] for i in range(len(d))]

def rank(a,p=None):
    a=[[F(x) if p is None else x%p for x in r] for r in a]
    k=0
    for j in range(len(a[0])):
        i=next((i for i in range(k,len(a)) if a[i][j]),None)
        if i is None:
            continue
        a[k],a[i]=a[i],a[k]
        inv=1/a[k][j] if p is None else pow(a[k][j],-1,p)
        a[k]=[x*inv if p is None else x*inv%p for x in a[k]]
        for i in range(k+1,len(a)):
            t=a[i][j]
            a[i]=[x-t*y if p is None else (x-t*y)%p
                  for x,y in zip(a[i],a[k])]
        k+=1
    return k

for x,y in product(range(2),repeat=2):
    a,b=x,x^y
    assert (a,a^b)==(x,y) and (a,b,a^b)==(x,x^y,y)

r=F(1,192000000)
delta,eta=r/256,r/8192
assert delta<r/128 and eta<delta/16
insets=0
for k in (3,6,9,12):
    width=(r-delta)/(2**k)
    low=F(43,100)-r/2+delta
    for i,j in ((0,2),(1,4),(2**k-3,2**k-1)):
        a,b,c=(low+i*width,low+(i+1)*width,low+(j+1)*width)
        assert b-a==(c-b)/(j-i)==width
        for t in (-eta/16,F(0),eta/16):
            margin=min(eta/32,width/64)
            for theta in (t-margin,t+margin):
                jr=(a+t+width/4,a+t+width/4+width/128)
                ir=(b+t+(c-b)/4,b+t+(c-b)/2)
                assert a+theta<jr[0]<jr[1]<b+theta
                assert b+theta<ir[0]<ir[1]<c+theta
                assert 0<ir[0]-jr[1]<ir[1]-jr[0]<1
                assert jr[1]-jr[0]<(ir[1]-ir[0])/8
                insets+=1

parity=0
for eps,h,u in product((-1,1),range(1,6),range(1,6)):
    G=[[h,-eps*F(h,2)],[-eps*F(h,2),u+h]]
    g=[[-eps,1],[0,eps]]
    assert mul(mul(transpose(g),G),g)==G
    assert G[0][0]*G[1][1]-G[0][1]**2>0
    assert -G[0][1]==eps*G[0][0]/2
    parity+=1

odd=defects=0
for x,y,z,t in product(range(-2,3),repeat=4):
    T=[[x*z,x*t],[y*z,y*t]]
    for signs in ((1,-1,1,-1),(1,1,-1,-1),(-1,1,1,1)):
        U,V=diag(signs[:2]),diag(signs[2:])
        L=sub(mul(U,T),mul(T,V))
        J=mul(mul(U,T),V)
        assert mul(U,L)==sub(T,J)
        assert add(mul(U,L),mul(L,V))==diag((0,0))
        assert rank(L,3)<=rank(L)<=2*rank(T)
        odd+=1
        H=[[0,signs[0]-signs[3]],[signs[1]-signs[2],0]]
        candidate=sub(L,H)
        B=sub(candidate,sub(mul(U,T),mul(T,V)))
        assert B==sub(diag((0,0)),H)
        h=[U[0]+B[0],U[1]+B[1],[0,0]+V[0],[0,0]+V[1]]
        norm=sub(mul(transpose(h),h),diag((1,1,1,1)))
        assert [row[2:] for row in norm[:2]]==mul(transpose(U),B)
        assert rank(B)>=max(0,rank(candidate)-2*rank(T))
        defects+=1

rank_debit=0
for q,r,n,e,f in product(range(1,6),range(5),range(1,5),range(9),range(5)):
    if e>2*f: continue
    qD,rD=F(e,n),F(f,n)
    assert max(q-qD,0)+2*max(rD-r,0)>=q-2*r
    rank_debit+=1

print("original bit involution: 4 letters; exact same-product inset guards:",insets)
print("exact parity pairing controls:",parity,"; mixed-block and quotient defect checks:",odd,defects)
print("one-sided normalized rank debit controls:",rank_debit)
print("algebra verification only; no supplied finite native Gram or spectral value")
