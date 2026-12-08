"""Exact first-stage ramified Frobenius graph tests over F_p[t]/t^e."""
from itertools import product
from math import comb


def rank(mat,p):
    a=[list(row) for row in mat]; r=0
    for j in range(len(a[0])):
        k=next((k for k in range(r,len(a)) if a[k][j]%p),None)
        if k is None: continue
        a[r],a[k]=a[k],a[r]; inv=pow(a[r][j],-1,p)
        a[r]=[(v*inv)%p for v in a[r]]
        for k in range(r+1,len(a)):
            a[k]=[(x-a[k][j]*y)%p for x,y in zip(a[k],a[r])]
        r+=1
        if r==len(a): break
    return r


def mul(a,b,e,p):
    c=[0]*e
    for i,x in enumerate(a):
        for j,y in enumerate(b[:e-i]): c[i+j]=(c[i+j]+x*y)%p
    return c


def subst(a,b,e,p):
    c=[0]*e; power=[1]+[0]*(e-1)
    for x in a:
        c=[(v+x*w)%p for v,w in zip(c,power)]
        power=mul(power,b,e,p)
    return c


def frob(a,e,p):
    b=[0]*e
    for i,x in enumerate(a):
        if p*i<e: b[p*i]=x%p
    return b


def main():
    cases=0
    for p in (2,3,5,7,11):
        for e in range(1,31):
            mat=[[int(i==p*j) for j in range(e)] for i in range(e)]
            r=rank(mat,p)
            assert r==(e+p-1)//p
            assert e-r==sum(i*p>=e for i in range(e))==sum(i%p!=0 for i in range(e))
            cases+=1
    print(f'{cases} exact Frobenius rank checks.')
    for p in (3,5,7,11):
        e=p*(p-1); z=[0]*e
        for i in range(1,min(e,p+2)): z[i]=comb(1+p,i)%p
        assert z[1]==z[p]==z[p+1]==1 and sum(z)==3
        # Galois element zeta -> zeta^(1+p) of order p.
        t=[0,1]+[0]*(e-2); v=t
        for _ in range(p): v=subst(v,z,e,p)
        assert v==t
        # Verify action commutes with Frobenius on the full basis.
        for i in range(e):
            a=[0]*e; a[i]=1
            assert subst(frob(a,e,p),z,e,p)==frob(subst(a,z,e,p),e,p)
        # Tor_even = ker F contains t^(p-1), acted on nontrivially.
        a=[0]*e; a[p-1]=1; b=subst(a,z,e,p)
        assert not any(frob(a,e,p)) and not any(frob(b,e,p))
        assert b!=a and b[2*p-2]==p-1
        # Tor_odd = coker F: class of t changes by t^(p+1).
        b=subst(t,z,e,p); diff=[(x-y)%p for x,y in zip(b,t)]
        assert diff[p+1]==1 and (p+1)%p!=0
        print(f'p={p}, e={e}: Tor dimension {e-(p-1)}; nontrivial wild action on both parities verified.')

if __name__=='__main__':main()
