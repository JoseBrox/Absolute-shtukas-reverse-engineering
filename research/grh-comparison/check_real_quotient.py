"""Certified compact-interval determinant test for weight four (CP-053).
All bounds are integer intervals in units of 2**(-64).
"""
from collections import Counter
S=1<<64
L=40

def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[1],-a[0])
def mul(a,b):
    z=[x*y for x in a for y in b]
    return min(z)//S, -(-max(z)//S)
def scale(a,n): return (a[0]*n,a[1]*n) if n>=0 else (a[1]*n,a[0]*n)
def frac(a,b):return a*S//b,-(-a*S//b)
def widen(a,e):return a[0]-e,a[1]+e
s0=(0,0)
for i in range(1,L+1):s0=add(s0,frac(2,i**6))
s0=(s0[0],s0[1]+(2*S+5*L**5-1)//(5*L**5))
tail=(2*S+L**4-1)//L**4
cV0=mul(frac(31,32),s0)
def det(a,b,c):
    out=(0,0)
    for i,j,k,sgn in [(0,1,2,1),(1,2,0,1),(2,0,1,1),(0,2,1,-1),(1,0,2,-1),(2,1,0,-1)]:
        out=add(out,scale(mul(mul(a[i],b[j]),c[k]),sgn))
    return out

def check(a,b,den):
    # Y in [a/den,b/den]. R_odd, R_even, H_odd, H_even.
    rows=[[[0,0] for _ in range(3)] for _ in range(4)]
    aa=a*a; bb=b*b; dd=den*den; base=S*dd**3
    for n in range(1,L+1):
        lo=n*n*aa; hi=n*n*bb; ri=0 if n%2 else 1
        for m in range(L+1):
            x=m*m*dd; dl=x+lo; dh=x+hi
            base2=base*(2 if m==0 else 4)
            nl=nh=base2; dl3=dl**3; dh3=dh**3
            for j in range(3):
                low=nl//dh3; high=-(-nh//dl3)
                rows[ri][j][0]+=low; rows[ri][j][1]+=high
                if m%2:
                    rows[ri+2][j][0]-=high; rows[ri+2][j][1]-=low
                else:
                    rows[ri+2][j][0]+=low; rows[ri+2][j][1]+=high
                nl*=lo;nh*=hi;dl3*=dl;dh3*=dh
    R0,R1,H0,H1=[[widen(z,tail) for z in row] for row in rows]
    V=[add(R0[j],R1[j]) for j in range(3)];V[0]=add(V[0],s0)
    U=[neg(add(scale(R0[j],2),H1[j])) for j in range(3)];U[0]=add(U[0],cV0)
    return det(V,H0,U)

def main():
    # deterministic exhaustive dyadic subdivision, no floating-point proof decisions.
    stack=[(1,2,1,0)];cnt=Counter();minimum=None
    while stack:
        a,b,den,depth=stack.pop();lo,hi=check(a,b,den);cnt['evaluated']+=1
        if lo>0:
            cnt['certified']+=1;cnt['depth_'+str(depth)]+=1
            minimum=lo if minimum is None else min(minimum,lo)
        else:
            assert depth<16,(a,b,den,lo,hi)
            stack.append((a+b,2*b,2*den,depth+1));stack.append((2*a,a+b,2*den,depth+1))
    print(dict(cnt));print('minimum lower bound numerator',minimum,'over',S)
    assert minimum>0
if __name__=='__main__':main()
