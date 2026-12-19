"""Verify actual CP391 pins and finite, formal CP394 packet-sensor clocks."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import gcd, inf
from pathlib import Path
from runpy import run_path

O=((0,0),(1,0),(0,1),(-1,-1))
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def sc(k,x): return (k*x[0],k*x[1])
def mul(x,y):
    a,b=x; c,d=y
    return (a*c-b*d,a*d+b*c-b*d)
def pw(x,j):
    z=(1,0)
    for _ in range(j): z=mul(z,x)
    return z
def total(xs):
    z=(0,0)
    for x in xs: z=add(z,x)
    return z
def sub(x,y): return add(x,sc(-1,y))
def val(x):
    g=gcd(*x)
    return (g&-g).bit_length()-1 if g else inf
def s(x,j): return total(pw(O[i],j) for i in x)

A=run_path(str(Path(__file__).with_name('check_common_active_filtered_comparison.py')))
N=((0,1),(2,3))
owned=(((0,2,1,3),((0,2),(1,3))),
       ((0,2,3,1),((0,2),(1,3))),
       ((0,3,1,2),((0,3),(1,2))))
assert len({A['src168'](d) for d,_ in owned})==3
for d,M in owned:
    s0,m,_,_=d
    assert d in A['tags'] and A['p390']['mat'](d) == frozenset(map(frozenset,M))
    assert frozenset(map(frozenset,N)) in A['reps']
    assert s0==0 and A['mn'](M,s0)==m!=A['mn'](N,s0)
    sr,tl=A['src168'](d),A['targ168'](d,m,1)
    assert sr[0]==(1,-1,-1,-1) and sum(x==1 for x in tl[0])==2
    assert all(tl[0][i]==(1 if i in (0,m) else -1) for i in range(4))
    assert A["targ168"](d,1,1)[0] == (1,1,-1,-1) != tl[0]
assert [(A["src168"](d)[1][3],A["src168"](d)[2]) for d,_ in owned] == [((2,3),1),((2,3),2),((3,2),1)]

def roots(order): return [r*(24//order) for r in range(order)]
seeds=[(i+j)%24 for i in roots(3)+[0] for j in roots(8)+[0]]
vals=sorted(set(seeds))
assert len(seeds)==36 and vals==list(range(24))
def moment(exps,j):
    z=[0]*24
    for e in exps: z[e*j%24]+=1
    for i in range(23,7,-1):
        z[i-4]+=z[i]; z[i-8]-=z[i]; z[i]=0  # Phi24 = T^8-T^4+1
    assert all(c==0 for c in z[1:])
    return z[0]
assert [moment(seeds,i) for i in range(3)]==[36,1,1]
assert [moment(vals,i) for i in range(3)]==[24,0,0]

def poly(x,w,merge=False):
    packet=[s(x,1)] if merge else [O[i] for i in x]
    g=lambda j:total(pw(y,j) for y in packet)
    return {(1,0):sc(-1,g(1)),(2,0):g(2),(2,1):sc(-2,mul(w,g(1))),
            (3,0):sc(-1,g(3)),(3,1):sc(3,mul(w,g(2))),(3,2):sc(-3,mul(pw(w,2),g(1)))}
def trace(x,m):
    return {ij:sc(m[ij[1]],z) for ij,z in poly(x,O[1]).items()}
def earliest(X,Y,a,d):
    return min(i*a+j*d+val(sub(X[i,j],Y[i,j])) for i,j in X)

comparisons=0
for n in (1,2,3):
    all_packets=list(product(range(4),repeat=n))
    raw_buckets={}; residue_buckets={}
    for x in all_packets:
        typ=tuple(sorted(x))
        raw_buckets.setdefault(s(x,1),set()).add(typ)
        key=(tuple(v%4 for v in s(x,1)), tuple(v%2 for v in s(x,3)))
        residue_buckets.setdefault(key,set()).add(typ)
        for w in O[1:]:
            p=poly(x,w); r=poly(x,w,True)
            e2=sub(s(x,2),pw(s(x,1),2)); e3=sub(s(x,3),pw(s(x,1),3))
            assert [sub(p[ij],r[ij]) for ij in p]==[
                O[0],e2,O[0],sc(-1,e3),sc(3,mul(w,e2)),O[0]]
    assert max(map(len,residue_buckets.values()))==1
    assert [v for v in raw_buckets.values() if len(v)>1]==(
        [{(0,0,0),(1,2,3)}] if n==3 else [])
    xs=sorted({tuple(sorted(x)) for x in all_packets})
    for a,d in [(Q(1,4),Q(1,2)),(Q(3,2),Q(1,5)),(Q(1,8),Q(7,3)),(Q(2),Q(1,3))]:
        for m in ((1,1,1),(4,1,1),(8,1,1),(36,1,1),(3,0,0),(24,0,0)):
            vm=val((m[0],0))
            ka=min(a+vm,2*a+d+val((2*m[1],0)),3*a+d+val((3*m[1],0)))
            cu=3*a+vm; observations=[]
            for x,y in combinations(xs,2):
                v1=val(sub(s(x,1),s(y,1))); v3=val(sub(s(x,3),s(y,3)))
                clock=earliest(trace(x,m),trace(y,m),a,d)
                assert clock==min(ka+v1,cu+v3)
                observations.append(clock); comparisons+=1
                if m==(1,1,1):
                    assert all(earliest(poly(x,w),poly(y,w),a,d)==clock for w in O[1:])
            assert max(observations)==[ka,ka+1,max(ka+1,cu)][n-1]
a,d=Q(1,4),Q(1,2)
for m,clock in [((1,1,1),Q(3,4)),((36,1,1),Q(11,4)),((24,0,0),Q(15,4))]:
    assert earliest(trace((1,2,3),m),trace((0,0,0),m),a,d)==clock
assert val(total(mul(w,z) for w,z in zip((O[1],O[1],O[2]),O[1:])))==0
print(f'Actual shared reader and {comparisons} exact packet/clock comparisons verified.')
# Two native literal-union cuts with the same old f_1 coordinate.
from math import comb
d0=(0,1,2,3)
for B0 in ((1,2),(1,3)):
    assert all(A['src168'](d0)[0][j]==-1 for j in B0)
    for n in (1,2,3):
        assert any(A['targ168'](d0,n,1)[0][j]==1 for j in B0)==(n in B0)
def term(y,w,i,j):
    return sc(comb(i,j),mul(pw(y,i-j),pw(w,j)))
four_seeds=(*O[1:],O[1])
def change_at(i,j):
    return total(sub(term((2,0),w,i,j),term((-2,0),w,i,j)) for w in four_seeds)
assert tuple(min(Q(i,4)+Q(j,2)+val(change_at(i,j)) for j in range(i))
             for i in (1,2,3))==(Q(17,4),4,Q(15,4))
