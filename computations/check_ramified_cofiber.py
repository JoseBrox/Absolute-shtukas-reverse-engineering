"""Exact trace checks on the ramified coefficient quotient of Q_p(zeta_{p^2})."""
from math import gcd


def reduce_power(n,p):
    n%=p*p
    e=p*(p-1)
    a=[0]*e
    if n<e:a[n]=1
    else:
        for j in range(p-1):a[n-e+j*p]=-1
    return a


def check(p):
    e=p*(p-1)
    for u in range(1,p*p):
        if gcd(u,p)!=1:continue
        cols=[reduce_power(u*i,p) for i in range(e)]
        assert cols[0]==[1]+[0]*(e-1)
        tr=sum(cols[i][i] for i in range(1,e))
        assert tr==(e-1 if u==1 else -1)
    col=reduce_power(1+p,p)
    assert any((col[i]-int(i==1))%p for i in range(1,e))
    return e


if __name__=='__main__':
    count=sum(check(p) for p in (3,5,7,11))
    print(f'{count} exact cyclotomic quotient trace checks; four nontrivial wild actions modulo p.')
