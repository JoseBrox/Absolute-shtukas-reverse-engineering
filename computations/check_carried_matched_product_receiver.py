"""CP408 ordered carry, matched-input gluing and fixed-overlap witnesses."""
from itertools import combinations, product

from check_literal_bit_pasting import W, P, E, word

decode=dict(zip((3,5,6,9,10,12),"abcdef"))
names={''.join(sorted(decode[x] for x in t)):j for j,t in enumerate(E)}
p,q=(0,1,2,3),(0,2,1,3)
labs=tuple(names[x] for x in ("cd","be","af"))
moves=((0,2,1,3),(0,1,3,2),(0,3,2,1))
panels=(
    ("0123","0213",("cd","be","af"),("be","cd","af")),
    ("0213","0123",("cd","af","be"),("af","cd","be")),
    ("0312","0132",("be","af","cd"),("af","be","cd")),
    ("0132","0312",("be","cd","af"),("cd","be","af")),
)
def readp(p,q,labs):
    X,L,R=labs
    def mark(chart,j,k,slots):
        ws=P[chart][(j,k)]
        assert tuple(W[chart].index(i) for i in ws)==slots
        return ''.join(decode[i] for i in ws)
    words=(mark(p,X,4,(1,2)),mark(p,L,5,(0,3)),mark(q,R,5,(0,3)))
    pc,qc=''.join(map(str,p)),''.join(map(str,q))
    return pc,qc,words,(words[1],words[0],words[2])

for i in range(7):
    got=readp(p,q,labs)
    if i<4:
        assert got==panels[i]
    if i==6:
        assert got==panels[0]
        break
    g=moves[i%3]
    newp,newq=tuple(g[x] for x in p),tuple(g[x] for x in q)
    nl=tuple(next(j for j,t in enumerate(E) if t=={word(g,x) for x in E[l]})
             for l in labs)
    transport=lambda wr:''.join(decode[word(g,next(k for k in decode if decode[k]==v))]
                                for v in wr)
    assert readp(newp,newq,nl)[3]==tuple(transport(wr) for wr in got[3])
    p,q,labs=newp,newq,nl

# Finite coefficient control of transport/gluing over each residue field
# component. The F2 test suffices to check presence/absence of a line;
# a nonzero leading multiplier is invertible within that component.
gluing=0
for nstages in range(1,5):
    for nu1,nu2 in product((0,1), repeat=2):
        for flat in product((0,1),repeat=2*nstages):
            flags=tuple(zip(flat[::2],flat[1::2]))
            locals_=[{(nu2*u+nu1*v)%2 for u,v in
                       product(range(1+free1),range(1+free2))}
                     for free1,free2 in flags]
            joint={(nu2*u+nu1*v)%2 for u,v in product((0,1),repeat=2)
                   if all(u<=free1 and v<=free2 for free1,free2 in flags)}
            assert (1 in joint)==bool((nu2 and all(u for u,v in flags)) or
                                     (nu1 and all(v for u,v in flags)))
            assert joint<=set.intersection(*locals_)
            for observed in range(1,2**nstages):
                requests=[i for i in range(nstages) if observed>>i&1]
                for desire in (0,1):
                    def possible(ids):
                        return any(all(u<=flags[j][0] and v<=flags[j][1] for j in ids)
                                   and ((nu2*u+nu1*v)%2==desire or
                                        not any(j in requests for j in ids))
                                   for u,v in product((0,1),repeat=2))
                    full=tuple(range(nstages))
                    maxsize=2 if observed==2**nstages-1 else 3
                    if not possible(full):
                        assert any(not possible(part)
                                   for k in range(1,min(maxsize,nstages)+1)
                                   for part in combinations(full,k))
                    gluing+=1

# Actual monic U^7=6 ring witnesses. Tag coefficients are extracted
# at the designated residue levels, not by a finite inverse of w.
mod=2**8
zero=(0,)*7
def mono(e,c=1):
    d,j=divmod(e,7)
    return tuple(c*6**d%mod if i==j else 0 for i in range(7))
def add(a,b):
    return tuple((x+y)%mod for x,y in zip(a,b))
def sc(k,a):
    return tuple(k*x%mod for x in a)
def mul(a,b):
    z=[0]*7
    for i,j in product(range(7),repeat=2):
        d,k=divmod(i+j,7)
        z[k]+=a[i]*b[j]*6**d
    return tuple(x%mod for x in z)
def clip(a,N):
    return tuple(c%(2**max(0,(N-i+6)//7)) for i,c in enumerate(a))
def phasebit(x,e):
    d,j=divmod(e,7)
    return (x[j]>>d)&1
def whole(z,v,a=zero):
    # Old E total w*z in each declared pair. Return roles of reset:
    # D (short), w*A (left), R (right), and keep original A for witnesses.
    w=mono(2)
    x=mul(w,z)
    A=(a,add(x,sc(-1,a)))
    return (v,add(z,sc(-1,v))),tuple(mul(w,i) for i in A),(zero,x),A
def physical(prof,row,capS,capL,capR):
    return {nm:clip(c,cap) for pair,vals,cap in
            zip(panels[row][3],prof,(capS,capL,capR))
            for nm,c in zip(pair,vals)}
def short_tag(a,b):
    vals=[mul(x,y) for x,y in zip(a[0],b[0])]
    total=sc(-1,add(*vals))
    return tuple(phasebit(total,i) for i in (22,23))

bg=whole(zero,mono(8))
baseline=[(bg,bg)]*3
S=((16,15),(15,16),(15,15))
req=((0,None),(0,None),(0,0))  # B middle is one, requested drift is one.
def requests_met(row,mu1,mu2):
    sat=(whole(mono(15,mu1),mono(8)),whole(mono(15,mu2),mono(8)))
    for i in range(2):
        assert short_tag(*baseline[row])==(0,1)
        if physical(sat[i],row,S[row][i],14,14)!=physical(
                baseline[row][i],row,S[row][i],14,14):
            return False
    return all(v is None or t==v for t,v in zip(short_tag(*sat),req[row]))
for i,j,mu in ((0,1,(0,0)),(0,2,(0,1)),(1,2,(1,0))):
    assert requests_met(i,*mu) and requests_met(j,*mu)
assert not any(all(requests_met(row,*mu) for row in range(3))
               for mu in product((0,1),repeat=2))

# At successive caps, on the true first edge short be -> af while the
# frozen physical be is the old right. Both words of each pair are read.
base=whole(zero,zero)
partner=whole(zero,mono(8))
for j in (14,15):
    sat=whole(mono(j),zero)
    gain=j+1
    assert physical(base,1,j,14,gain)==physical(sat,1,j,14,gain)
    assert physical(base,1,gain,14,14)!=physical(sat,1,gain,14,14)
    assert physical(base,1,j,14,j+2)==physical(sat,1,j,14,j+2)
    assert physical(base,1,j,14,j+3)!=physical(sat,1,j,14,j+3)
    assert short_tag(sat,partner)==((1,0) if j==14 else (0,1))
    assert tuple(p[3].index(next(u for u in p[3] if set(u)==set('be')))
                 for p in panels)==(0,2,1,1)
    # P on carried original A is zero with this signed-D partner.
    assert all(mul(x,y)==zero for x,y in zip(sat[3],partner[3]))

# Reversing the arrow exchanges both exterior caps and positions and
# cannot be implemented by retaining the reported-right anchor.
for g,k in product(range(3),repeat=2):
    old=(g+k,k,g)
    reverse=(old[2],-old[1],old[0])
    assert old[0]-old[1]-old[2]==reverse[0]-reverse[1]-reverse[2]==0
aonly=whole(zero,zero,mono(8))
pwords=[mul(x,y) for x,y in zip(aonly[3],aonly[3])]
k=mul(mono(2),add(*pwords))
assert phasebit(k,25)==1 and short_tag(aonly,aonly)==(0,0)
print(f'CP408 two actual laps; {gluing} finite drift/mask gluing profiles; '
      'named true pairwise-but-not-triple witness, first frozen-overlap '
      'failures at caps 23/24, and oriented e25 witness passed.')
