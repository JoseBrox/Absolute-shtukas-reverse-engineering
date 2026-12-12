"""Exact finite local inequality checks for the line and hyperplane from a basis."""
from itertools import product
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "CP-IR74"))

from check_qwitt_oriented import mod_length, q_power, r

def pi_table(p, f, u, twist, bound):
    """pi^e=p sum u_i pi^i (f=1) or pi^e=p omega^twist (f=2)."""
    e = len(u)
    tbl = []
    v = [1]+[0]*(e-1)
    for k in range(bound+1):
        tbl.append(v)
        t = [0]+v[:-1]
        v = [x+p*b*v[-1] for x,b in zip(t,u)]
    if f == 1:
        return lambda i, t: tbl[i]
    assert p == 2 and f == 2 and u == (1,0,0)
    def value(i,t):
        b = ((1,0),(0,1),(-1,-1))[(twist*(i//e)+t)%3]
        return [x*y for x in tbl[i] for y in b]
    return value


def check(p, f, j, u, twist=0):
    e=len(u)
    n=e*f
    size=n*p**j
    val=pi_table(p,f,u,twist,(e-1)*(p**j+1))
    M=[]
    closure=[]
    line=[]
    for i in range(j+1):
        for a,b,t in product(range(e),range(f),range(r(p,i))):
            gen=[]
            for c,d in product(range(e),range(f)):
                col=[]
                for l in range(i+1):
                    q=q_power(p,l,t)
                    c0=val(a*p**(i-l)+c,b*p**(i-l)+d)
                    col.extend(p**(j-i)*x*y for x in q for y in c0)
                col.extend([0]*(size-len(col)))
                gen.append(col)
            M.append(gen[0])
            closure.extend(gen)
            line.append([x for col in gen[1:] for x in col])
    for col in M:
        line.extend([[0]*(size*b)+col+[0]*(size*(n-2-b)) for b in range(n-1)])
    total=n*(p**j-1)//(p-1)
    assert mod_length(M,p,j+1)==total
    h=total-mod_length(closure,p,j+1)
    x=(n-1)*total-mod_length(line,p,j+1)
    return h,x


if __name__ == '__main__':
    cases = [(2,1,3,4),(2,1,4,3),(2,1,5,3),(2,1,6,2),(2,1,7,2),
             (2,1,8,2),(2,1,9,2),(2,1,10,2),(3,1,3,2),(2,2,3,2)]
    for p,f,e,limit in cases:
        for j in range(1,limit+1):
            if p==2 and f==1 and e%2:
                models=[((1,)+(0,)*(e-1),0)]
            elif f==2:
                models=[((1,0,0),t) for t in range(3)]
            else:
                models=[(u,0) for u in product(range(p**(j-1)),repeat=e) if u[0]%p]
                if j==1:
                    models=[((1,)+(0,)*(e-1),0)]
            records=[check(p,f,j,u,t) for u,t in models]
            diff=min(h-l for h,l in records)
            print(p,f,e,j,len(records),diff,max(h-l for h,l in records))
            assert diff>=0
            if j==limit:
                assert (p-1)*diff>=e*f
