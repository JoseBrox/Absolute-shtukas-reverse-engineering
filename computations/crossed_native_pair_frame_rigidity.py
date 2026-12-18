#!/usr/bin/env python3
"""Exhaustive integer crossed products and a modular-only carry witness."""
from itertools import product, permutations

words=list(product((0,1),repeat=4))
idx={word:i for i,word in enumerate(words)}

def check():
    n=affine=equiv=0
    for data in product(range(3),repeat=8):
        f,g=data[:4],data[4:]
        R=[f[2*a+b]+g[2*c+d] for a,b,c,d in words]
        n+=1
        # A|B = 13|24: equality after subtracting the basepoint value.
        if any(R[idx[(a,b,c,d)]]+R[0]!=R[idx[(a,0,c,0)]]+R[idx[(0,b,0,d)]]
               for a,b,c,d in words):
            continue
        affine+=1
        u=[tuple(int(i==j) for i in range(4)) for j in range(4)]
        d=[R[idx[e]]-R[0] for e in u]
        assert all(R[idx[w]]==R[0]+sum(e*x for e,x in zip(w,d)) for w in words)
        symmetric=all(R[idx[w]]==R[idx[tuple(w[i] for i in p)]]
                      for w in words for p in permutations(range(4)))
        if symmetric:
            equiv+=1
            assert len(set(d))==1
    return n,affine,equiv

def modular_carry():
    f,g=([0,4,4,3],)*2
    for a,b,c,d in words:
        sums=(f[2*a+b]+g[2*c+d],f[2*a+c]+g[2*b+d],f[2*a+d]+g[2*b+c])
        assert all(x%5==4*(a+b+c+d)%5 for x in sums)
    assert f[3]+g[0]==3
    assert f[2]+g[2]==8

if __name__=='__main__':
    print(check(),'integer first products, two-frame affine cases, site-symmetric cases')
    modular_carry()
    print('one exact modular-only crossed carry example')
