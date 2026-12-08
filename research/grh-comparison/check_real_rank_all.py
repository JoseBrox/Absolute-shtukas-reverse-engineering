"""CP-055: exact compact real-rank certificates in positive parity coordinates.
The analytic complement is in CB46; this script checks only 4<=r<=15,
1<=Y^2<=r. No floating-point arithmetic or period comparison is used.
"""
from collections import Counter
from itertools import permutations
import sys

Q = 1 << 64
L = 24

def mul(a,b):
    z=[x*y for x in a for y in b]
    return min(z)//Q, -((-max(z))//Q)

def add(a,b):
    return a[0]+b[0], a[1]+b[1]

def neg(a):
    return -a[1],-a[0]

PERMS=[(p, (-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))) for p in permutations(range(3))]

def enclosure(r,a,c,b):
    # s=Y^2 in [a/b,c/b]. Columns are C(odd,even), D(odd,odd), B(even,odd).
    # Scale C by 1, D by (1+s)^r, B by s^r, all positive.
    cols=[[[0,0] for _ in range(3)] for _ in range(3)]
    for m in range(L+1):
        for n in range(L+1):
            if m%2: col=1 if n%2 else 0
            elif n%2: col=2
            else: continue
            m2,n2=m*m,n*n
            dena=m2*b+n2*a; denc=m2*b+n2*c
            mult=(1 if m==0 else 2)*(1 if n==0 else 2)
            if col==0: ua,uc=b,b
            elif col==1: ua,uc=b+a,b+c
            else: ua,uc=a,c
            # monotone fractional linear ratio; choose actual endpoint min and max.
            if ua*denc<=uc*dena:
                ln,ld,hn,hd=ua,dena,uc,denc
            else: ln,ld,hn,hd=uc,denc,ua,dena
            lo0=mult*Q*ln**r; ld0=ld**r
            hi0=mult*Q*hn**r; hd0=hd**r
            # x=n^2 s/(m^2+n^2 s) is nondecreasing. All terms nonnegative.
            la,lc=n2*a,n2*c
            for j in range(3):
                lo=lo0*la**j//(ld0*dena**j)
                un=hi0*lc**j; ud=hd0*denc**j
                hi=(un+ud-1)//ud
                cols[col][j][0]+=lo; cols[col][j][1]+=hi
    # Omitted full-lattice tail for any coordinate <=8 L^(2-2r)/(2r-2).
    for col in range(3):
        scale=(1 if col==0 else (1+r)**r if col==1 else r**r)
        num=Q*8*scale; den=(2*r-2)*L**(2*r-2)
        tail=(num+den-1)//den
        for j in range(3): cols[col][j][1]+=tail
    result=(0,0)
    for perm,sgn in PERMS:
        t=mul(mul(cols[0][perm[0]],cols[1][perm[1]]),cols[2][perm[2]])
        result=add(result,t if sgn==1 else neg(t))
    return result

def certify(r):
    work=[(1,r,1,0)]; counts=Counter(); n=0; best=None
    while work:
        a,c,b,d=work.pop(); n+=1
        lo,hi=enclosure(r,a,c,b)
        if lo>0:
            counts[d]+=1; best=lo if best is None else min(best,lo)
        else:
            assert d<20, (r,a,c,b,lo,hi)
            work.append((a+c,2*c,2*b,d+1));work.append((2*a,a+c,2*b,d+1))
    assert sum(counts.values())*2-1==n
    return n,counts,best

if __name__=='__main__':
    rs=list(map(int,sys.argv[1:])) or list(range(4,16))
    assert all(4<=r<=15 for r in rs)
    total=0; cover=0; best=None
    for r in rs:
        n,c,lo=certify(r);total+=n;cover+=sum(c.values());best=lo if best is None else min(best,lo)
        print(r,n,sum(c.values()),sorted(c.items()),lo,flush=True)
    print('evaluated',total,'cover',cover,'minimum',best,'scale',Q,flush=True)
