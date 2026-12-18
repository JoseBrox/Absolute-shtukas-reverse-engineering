#!/usr/bin/env python3
"""Exact four-bit debt routing for ordinary insertion plus erased active targets."""
from itertools import product
from fractions import Fraction as Q
from collections import defaultdict
W=list(product((1,-1),repeat=4))
def flip(w,sites):return tuple(-v if i in sites else v for i,v in enumerate(w))
for name,G,expect in [('path',((0,1),(0,2),(1,3)),Q(3)),('star',((0,1),(0,2),(0,3)),Q(9,2))]:
    E={i:set() for i in range(4)}
    for i,j in G:E[i].add(j);E[j].add(i)
    cred=defaultdict(list);used=set()
    for w in W:
        if len(set(w))==1:continue
        unseen=set(range(4));components=[]
        while unseen:
            C={min(unseen)}
            while True:
                D=C|{j for i in C for j in E[i] if w[j]==w[i]}
                if D==C:break
                C=D
            components.append(C);unseen-=C
        for C in components:
            b,j=min((i,j) for i in C for j in E[i] if j not in C)
            e=tuple(sorted((b,j)));swap=flip(w,(b,j))
            cred[swap,e].append(Q(len(C),2))  # pure target debtor
            if len(C)==3:
                assert all(neighbor==b or swap[neighbor]!=swap[j] for neighbor in E[j])
                assert swap[b]!=swap[j]
                assert (swap,j) not in used
                used.add((swap,j))
                cred[swap,e].append(Q(1,2))  # both-incidence debtor
            par={b:None}
            while set(par)!=C:
                for k in sorted(C-set(par)):
                    V=sorted(E[k]&set(par))
                    if V:par[k]=V[0]
            for k,v in par.items():
                if v is None:continue
                D={k}
                while True:
                    D1=D|{j for j in C if par[j] in D}
                    if D1==D:break
                    D=D1
                cred[flip(w,(v,)),tuple(sorted((v,k)))].append(Q(len(D)))
    max_debt=max(sum(max(cred[w,e]+[0]) for e in G) for w in W)
    assert max_debt==expect
    arm_delta=4*(Q(192,10000)+Q(21,10000))-Q(1,16)
    assert arm_delta==Q(227,10000)
    print(name, "max per ordinary-row debt", max_debt,
          "ordinary-only necessary mass",arm_delta/max_debt)
assert 4*(Q(192,10000)+Q(42,10000))-Q(1,16)==Q(311,10000)

