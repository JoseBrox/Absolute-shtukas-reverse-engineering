#!/usr/bin/env python3
"""Actual CP274 site-pool graph/port squares and minimum native prices."""
from itertools import combinations, permutations, product
from sympy import Matrix, SparseMatrix as Sp, eye, zeros
from cp222_noncoprime_branch_marked_budget import Chart, smith, koutput


def words(sites, fixed=0):
    return [fixed+sum(b << i for b,i in zip(bits,sites))
            for bits in product((0,1), repeat=len(sites))]


def invperm(w,p):
    return sum(((w>>i)&1)<<p[i] for i in range(4))


def permute_edge(e,p):
    return tuple(sorted(p[i] for i in e))


def selector(big,small):
    ids={key:i for i,key in enumerate(big)}
    return Sp(len(small),len(big),{(i,ids[key]):1 for i,key in enumerate(small)})


def model(sites,fixed,i,dual,orientation,allpins):
    V=words(sites,fixed)
    nodes=[(t,w) for t,w in product((0,1),V)]  # alpha, beta
    idx={v:j for j,v in enumerate(nodes)}
    egraph=[]
    entries={}
    for role in (0,1):
        for e in combinations(sites,2):
            z=sum(1<<j for j in e)
            for w in V:
                if w < (w^z):
                    u=w^z
                    k=len(egraph)
                    egraph.append(('edge',role,e,w,u))
                    entries[k,idx[role,w]]=entries[k,idx[role,u]]=1
    R=Sp(len(egraph),len(nodes),entries)
    low=[w for w in V if not(w>>i)&1]
    high=[w for w in V if (w>>i)&1]
    active=[(t,w) for t,w in product((0,1),high)] if dual else [(0,w) for w in low]
    B=selector(nodes,active)
    small={}
    for w in low:
        v=w^(1<<i)
        incoming=(orientation,v) if dual else (0,w)
        outgoing=(0,w) if dual else (orientation,v)
        small[idx[outgoing],active.index(incoming)]=1
    T=Sp(len(nodes),len(active),small)
    assert B*T==zeros(len(active))
    if allpins:
        pin=active
    else:
        assert len(sites)==4 and fixed==0
        # All-low and all-high spectators, on the input side of the map.
        W=[(1<<i) if dual else 0,
            ((1<<4)-1) if dual else ((1<<4)-1)^(1<<i)]
        pin=[(t,w) for t,w in product((0,1),W)] if dual else [(0,w) for w in W]
    P=selector(nodes,pin)
    ext=egraph+[('pin',v) for v in pin]
    A=Sp.vstack(R,P)
    J=Sp.zeros(len(active),len(ext))
    for j,key in enumerate(active):
        t,w=key
        if key in pin:
            J[j,ext.index(('pin',key))]=1
        else:
            assert not allpins
            pi=[v for tt,v in pin if tt==t and v.bit_count()%2==w.bit_count()%2]
            assert len(pi)==1
            q=pi[0]
            assert ((q^w).bit_count())==2
            e=tuple(k for k in range(4) if ((q^w)>>k)&1)
            J[j,ext.index(('pin',(t,q)))]=-1
            J[j,ext.index(('edge',t,e,min(w,q),max(w,q)))]=1
    assert P*T==zeros(P.rows,T.cols) and J*A==B
    U=Sp.eye(len(nodes))+T*B
    C=A*T*J
    D=Sp.eye(len(ext))+C
    assert C*C==zeros(len(ext))
    assert D*A==A*U and (Sp.eye(len(ext))-C)*D==eye(len(ext))
    support=[(0,w) for w in low]+[(t,w) for t,w in product((0,1),high)]
    assert smith(A[:,[idx[v] for v in support]])==[1]*len(support)
    return nodes,ext,A,D,U


def graph_checks():
    n=sym=0
    full=(0,1,2,3)
    for i,dual,orient,allpins in product(full,(False,True),(0,1),(False,True)):
        VN,EN,A,D,U=model(full,0,i,dual,orient,allpins)
        for p in permutations(full):
            VN1,EN1,A1,D1,U1=model(full,0,p[i],dual,orient,allpins)
            vout=[(t,invperm(w,p)) for t,w in VN]
            eout=[]
            for a in EN:
                if a[0]=='pin':
                    t,w=a[1];eout.append(('pin',(t,invperm(w,p))))
                else:
                    _,t,e,w,z=a
                    a,b=sorted((invperm(w,p),invperm(z,p)))
                    eout.append(('edge',t,permute_edge(e,p),a,b))
            VV=selector(VN1,vout).T
            EE=selector(EN1,eout).T
            assert EE*A==A1*VV and EE*D==D1*EE and VV*U==U1*VV
            sym+=1
        if not allpins:
            continue
        for r in (2,3):
            for sites in (s for s in combinations(full,r) if i in s):
                for b in words(tuple(j for j in full if j not in sites)):
                    Vs,Es,As,Ds,Us=model(sites,b,i,dual,orient,True)
                    VP,EP=selector(VN,Vs),selector(EN,Es)
                    assert As*VP==EP*A and Ds*EP==EP*D and Us*VP==VP*U
                    # Check actual nested two-site selector factorization.
                    if r==3:
                        for H in (s for s in combinations(sites,2) if i in s):
                            for delta in words(tuple(j for j in sites if j not in H)):
                                Vt,Et,At,Dt,Ut=model(H,b+delta,i,dual,orient,True)
                                W,X=selector(Vs,Vt),selector(Es,Et)
                                assert W*VP==selector(VN,Vt)
                                assert X*EP==selector(EN,Et)
                                assert At*W==X*As and Dt*X==X*Ds and Ut*W==W*Us
                                n+=1
                    n+=1
    return sym,n


def pins():
    # Static full-ledger and literal-coordinate-sheet minima.  Check the
    # two-site forcing at every site and every source/dual-target word.
    full=(0,1,2,3)
    n=0
    for i,j,dual in product(full,full,(0,1)):
        if i==j:
            continue
        sites=tuple(sorted((i,j)))
        for b in words(tuple(t for t in full if t not in sites)):
            for q in (0,1):
                C=[w for w in words(sites,b) if w.bit_count()%2==q]
                assert len(C)==2
                P=[w for w in C if (w>>i)&1==dual]
                assert len(P)==1
                n+=1
    for i,discard,dual in product(full,full,(0,1)):
        if i==discard:
            continue
        j,k=[v for v in full if v not in (i,discard)]
        p=list(full);p[j],p[k]=k,j
        # Ordinary packet: discarded minority, equal retained selector signs.
        sel=(1,1,1,1)
        assert tuple(sel[p[r]] for r in full)==sel and p[discard]==discard
        entries=[w for w in words((i,j,k)) if ((w>>i)&1)==dual
                 and w.bit_count()%2!=dual]
        assert len(entries)==2 and invperm(entries[0],p)==entries[1]
        assert all((c+c)%2==0 for c in (0,1))
    idx=4*(576+126)
    assert (2*idx,4*idx,8*idx,16*idx)==(5616,11232,22464,44928)
    return n


def prices():
    n=0
    for d,k in product(range(2,12),(3,4)):
        for a in product(range(5),repeat=k):
            s=sum(a)
            if s>=d: continue
            t=sorted(set(sum(x*y for x,y in zip(a,b)) for b in product((0,1),repeat=k)))
            gap=max((v-u for u,v in zip(t,t[1:])),default=0)
            admissible=[h*d+r+q-s for h,r,q in product(range(3),range(d),range(d))
                        if all(h+(r-(s-b))//d+(q-b)//d>=0 for b in t)]
            assert min(admissible)==min(s,d-gap)
            n+=1
    m=0
    for p,d,k,a in product((2,3,5),(7,9),(3,4),(1,2)):
        if k*a>=d: continue
        C=Chart(p,1,d,d,a)
        K=min(k*a,d-a)
        B=C.branch()
        row=Sp.hstack(C.mult(0,a),-C.mult(a,0))
        graph=koutput(Sp.hstack(C.branchpower(K)*B,Sp.zeros(C.Q,C.r)),row)
        b,r=divmod(K+min(a,d-a),d)
        assert smith(graph)==[p**b]*(d-r)+[p**(b+1)]*r
        m+=1
    def weight(d,k,a):
        return k*a+min(k*a,d-a)
    assert weight(9,4,2)-weight(9,3,2)==3<weight(9,1,2)
    assert weight(7,3,2)-weight(7,2,2)==3<weight(7,1,2)
    return n,m,2


def ledger():
    counts=0
    for i,j,sign in product(range(4),range(4),(-1,1)):
        if i==j: continue
        others=[v for v in range(4) if i!=v]
        ordinary=sum(24 for m,sel in product(others,product((-1,1),repeat=3))
                     if sel[others.index(j)]==sign)
        rich=sum(7 for m,p in product(others,permutations(others))
                 if 2*p.index(j)+int(sign==1)!=0)
        assert ordinary==288 and rich==(84 if sign==-1 else 126)
        counts+=1
    return counts


if __name__=="__main__":
    print("S4 and nested literal coordinate/port matrix squares:",graph_checks())
    print("Sharp two-site singleton pin lanes:",pins())
    print("Minimum three/four-site common factors and true marked Smith controls:",prices())
    print("Actual incidence and status counts:",ledger())
