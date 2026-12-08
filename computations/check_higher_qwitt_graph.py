"""Exact gamma_2 matrix on C=Z_p[t]/(t^e-p)."""
from math import comb

def rank(mat,p):
    a=[[x%p for x in row] for row in mat]; r=0
    for j in range(len(a[0])):
        k=next((k for k in range(r,len(a)) if a[k][j]),None)
        if k is None:continue
        a[r],a[k]=a[k],a[r]; inv=pow(a[r][j],-1,p)
        a[r]=[(v*inv)%p for v in a[r]]
        for k in range(r+1,len(a)):
            if a[k][j]:a[k]=[(x-a[k][j]*y)%p for x,y in zip(a[k],a[r])]
        r+=1
        if r==len(a):break
    return r

def gamma2(p,e):
    M=p*p
    def tpower(k):
        a=[0]*e; a[k%e]=pow(p,k//e,M);return a
    def pipower(j):
        a=[0]*max(p,j+1); a[j]=1
        for k in range(len(a)-1,p-2,-1):
            c=a[k]
            for i in range(p-1):a[k-p+1+i]=(a[k-p+1+i]-c*comb(p,i+1))%M
        return a[:p-1]
    cols=[]
    for i in range(e):
        for j in range(p):
            a=tpower(i*p*p) if j==0 else [0]*e
            b0=tpower(i*p); pi=pipower(j)
            b=[[v*w%M for v in b0] for w in pi]
            lift=[0]*e
            for u,c in enumerate(b[0]):
                for v,x in enumerate(tpower(u*p)):lift[v]=(lift[v]+c*x)%M
            diff=[(x-y)%M for x,y in zip(a,lift)]
            assert all(x%p==0 for x in diff)
            cols.append([x//p for x in diff]+[v%p for row in b for v in row])
    assert len(cols)==e*p
    return rank(list(zip(*cols)),p),cols

if __name__=='__main__':
    cases=0
    for p in (2,3,5,7,11):
        for e in range(1,16):
            r,cols=gamma2(p,e)
            assert e*p-r>=(e-(e+p-1)//p)*(p-1)
            if e==1:assert r==p
            if e==p:
                assert r==p
                assert any(cols[p])
                assert all((x+y)%p==0 for x,y in zip(cols[p],cols[p-1]))
            cases+=1
        print(f'p={p}: e=p second-graph rank {p}; nilpotent recovery verified.')
    print(f'{cases} exact gamma_2 matrix rank checks.')
