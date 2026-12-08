"""Exact log-tricanonical multiplication on two nodally glued elliptic curves."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from math import comb

def mul(a,b):
    z=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):z[i+j]+=x*y
    return z

def add(a,b):return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))]
def power_x(k):return [0]*k+[1]

def cmul(u,v):
    a,b=u;c,d=v
    return add(mul(a,c),mul(mul(b,d),[0,-1,0,1])),add(mul(a,d),mul(b,c))

zero=([0],[0]);one=([1],[0])
# First-component numerators are for a common denominator x^2.
A=[( (power_x(2),[0]),zero),((power_x(3),[0]),zero),
   (([0],power_x(2)),zero),((power_x(1),[0]),zero),
   (([0],power_x(1)),zero), (zero,one),(zero,([0,1],[0])),
   (([0],[1]),([0],[-1]))]

def rank_kernel(cols):
    n=len(cols);piv={};relations=[]
    for j,c in enumerate(cols):
        v=list(map(Q,c));w=[Q(int(i==j)) for i in range(n)]
        for k,(u,h) in sorted(piv.items()):
            b=v[k]
            if b:v=[x-b*y for x,y in zip(v,u)];w=[x-b*y for x,y in zip(w,h)]
        k=next((k for k,x in enumerate(v) if x),None)
        if k is None:relations.append(w)
        else:
            b=v[k];piv[k]=([x/b for x in v],[x/b for x in w])
    assert len(piv)+len(relations)==n
    return len(piv),relations

def main():
    kernels={};mons={}
    for d in (1,2,3):
        mon=list(combinations_with_replacement(range(8),d));products=[]
        for J in mon:
            v=w=one
            for i in J:v=cmul(v,A[i][0]);w=cmul(w,A[i][1])
            products.append(v+w)
        sizes=[max(len(x[j]) for x in products) for j in range(4)]
        cols=[sum((list(a)+[0]*(s-len(a)) for a,s in zip(x,sizes)),[]) for x in products]
        rank,ker=rank_kernel(cols);assert rank==9*d-1
        assert len(ker)==comb(7+d,7)-rank
        for w in ker:assert all(sum(a*c[i] for a,c in zip(w,cols))==0 for i in range(sum(sizes)))
        kernels[d]=ker;mons[d]=mon
        print(f'degree {d}: rank {rank}, kernel {len(ker)}')
    pos={x:i for i,x in enumerate(mons[3])};cols=[]
    for w in kernels[2]:
        for i in range(8):
            v=[Q(0)]*len(pos)
            for J,a in zip(mons[2],w):v[pos[tuple(sorted(J+(i,)))]]+=a
            cols.append(v)
    r,_=rank_kernel(cols)
    assert r<=len(kernels[3])
    print(f'cubic multiples of quadrics: rank {r}; extra cubic generators: {len(kernels[3])-r}')

if __name__=='__main__':main()
