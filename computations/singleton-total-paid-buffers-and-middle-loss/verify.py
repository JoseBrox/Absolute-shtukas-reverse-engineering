from itertools import product

B=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
def synth(slots,m):
    return tuple(sum(B[j][i]*slots[j][k] for j in range(6))%m
               for i in range(3) for k in range(len(slots[0])))

F=list(product(range(3),repeat=2))
Z=frozenset(((0,0),))
lines={frozenset(((0,0),v,tuple(2*a%3 for a in v))) for v in F if any(v)}
subs=[Z,*sorted(lines,key=lambda s:sorted(s)),frozenset(F)]
buf=0
for h,WB,WE,a in product(range(1,5),subs,subs,range(3)):
    m=3**h; k=m//3
    # actual grade in this fixture is a graph, with earlier projection
    # into the first of two earlier coordinates.
    s=(a*k,0,a*k,0)
    admitted=[]
    for c,d in F:
        e=(c*k,d*k,0,0)
        b=tuple((u-v)%m for u,v in zip(s,e))
        # off-grade part of B is -e; signs do not alter subgroups.
        if (c,d) in WB and (c,d) in WE and b[0]==0:
            assert synth(((0,0,0,0),b,(0,0,0,0),(0,0,0,0),e,(0,0,0,0)),m)==s+(0,)*8
            admitted.append((c,d))
    assert bool(admitted)==(a in {c for c,d in WB & WE})
    buf+=1
for desired in ({0},{0,1,2}):
    possible=[(len(WB),len(WE)) for WB,WE in product(subs,repeat=2)
              if desired <= {c for c,d in WB & WE}]
    assert (min(a for a,b in possible),min(b for a,b in possible))==(len(desired),)*2
    assert (len(desired),)*2 in possible

full=0
for p,h in product((2,3,5,7),(1,2,3)):
    m=p**h
    vals=sorted(set((0,1,2,m-1,m//p)))
    for a,b in product(vals, repeat=2):
        x=(a,b,a,b); pp=(a,b,0,0); qq=(0,0,a,b)
        w=(0,0,1,0); O=(0,0,0,0)
        A=(0,)*4
        def k(c,v): return tuple(c*t%m for t in v)
        slots=(A,k(2,qq),k(3,pp),k(3,qq),k(-1,pp),w)
        y=k(2,x)+k(3,x)+w
        assert synth(slots,m)==y
        assert slots[2]==k(3,pp)
        for e0,e1 in product(([0] if p!=3 else [0,m//3,2*m//3]),repeat=2):
            E=((e0-a)%m,(e1-b)%m,0,0)
            bb=((-2*a-e0)%m,(-2*b-e1)%m,0,0)
            assert bb==k(2,E) and slots[2]==k(-3,E)
        if all(v==0 for v in k(3,pp)):
            e=(2*a%m,0,0,0)
            B1=(0,2*b%m,2*a%m,2*b%m)
            assert synth((A,B1,(0,)*4,k(3,x),e,w),m)==y
        full+=1

colon=0
for exps in ((0,1,2),(0,2,3),(1,1,3),(0,0,2)):
    prev=set()
    for h in range(1,5):
        mod=3**h; k=mod//3
        M=set(product(*(range(0,mod,min(mod,3**e)) for e in exps)))
        last={tuple(u//k for u in v) for v in M if all(u%k==0 for u in v)}
        expected=set(product(*((0,1,2) if e<=h-1 else (0,) for e in exps)))
        assert last==expected and prev<=last
        assert len({tuple(3*u%mod for u in v) for v in M})==3**sum(max(0,h-1-e) for e in exps)
        prev=last
        colon+=1

def add(x,y): return tuple((a+b)%3 for a,b in zip(x,y))
def scale(c,x): return tuple(c*a%3 for a in x)
R=list(product(range(3),repeat=3))
step=0
for u,v in product(R,repeat=2):
    S={add(scale(a,u),scale(b,v)) for a,b in product(range(3),repeat=2)}
    for old,new in ((0,1),(0,2),(0,3),(1,2),(1,3),(2,3)):
        before={x[:old] for x in S}; after={x[:new] for x in S}
        swept={x[old:new] for x in S if not any(x[:old])}
        assert len(after)==len(before)*len(swept) and len(swept)<=3**(new-old)
        step+=1
print(f"{buf} asymmetric paid cases; exact shared off-band minima in both slots")
print(f"{full} native-column full-row controls; unpaid middle forcing preserved")
print(f"{colon} nonsaturated colon layers and {step} exact nested endpoint counts")
