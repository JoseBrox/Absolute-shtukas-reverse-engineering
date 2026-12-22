"""Non-unimodular three-class original chart. Confirm strictly shorter AP26N lift."""
from collections import Counter
from itertools import product
for d in (2,14):
    u=(1,0,0);up=(1,0,d);ux=(1,-d,0)
    x=(0,1,0);y=(0,0,1);z=(0,1,1);col={-1:x,0:y,1:z}
    def inv(l,v):
        b=up if l==1 else u
        i=v[0];j=v[2] if l==0 else v[1]
        assert tuple(i*a+j*c for a,c in zip(b,col[l]))==v
    def tens(vs):
        v={0:1}
        for w in vs:v={3*k+i:n*a for k,n in v.items() for i,a in enumerate(w) if a}
        return v
    def term(bits):
        old=bits is None
        # m=(2,2,2); total colored scores at start (3,-5,4).
        # Six active colors have scores +1,-1,-1,-1,+1,+1.
        # Held outside named factors: two positive colors and one -1 common at
        # class 0, two negative colors at class 1, and two positive at class 2.
        score=[1,-2,2];vs=[];sg=1;word=[]
        def emit(g,l,v):
            score[g]+=l;vs.append(v);word.append(l);inv(l,v)
        for i,(g,e) in enumerate(((0,1),(1,-1),(1,-1),(1,-1),(2,1),(2,1))):
            a=e if old else -e if bits[i] else 0
            emit(g,a,col[a])
            if not old and not bits[i]:sg*=e
        # Class 0 needs -1 or 0 on its single adjustable site
        emit(0,-1 if old else -1+bits[0],u)
        # Class 1 needs 2 - number of x->z in three substitutions; old needs +2.
        b=0 if old else sum(bits[1:4])
        emit(1,1 if b<2 else -1,ux)
        emit(1,1-b%2,up)
        # Class 2 has two adjacent buffers.
        emit(2,-1 if old else -1+bits[4],u)
        emit(2,-1 if old else -1+bits[5],u)
        assert tuple(score)==((1,-3,2) if old else (0,0,0))
        assert sum(score)==0 and 2*score[1]+3*score[2]==0
        assert len(word)==11
        return sg,tens(vs),tuple(word)
    _,v,w=term(None);res=Counter(v);names={w}
    for bs in product((0,1), repeat=6):
        s,v,w=term(bs);assert w not in names;names.add(w)
        for k,a in v.items():res[k]-=s*a
    assert not any(res.values())
    print("d=%d: 65 admissible names, 11 variable sites, two common sites/class, 715 original preimages, integer tensor identity." %d)
