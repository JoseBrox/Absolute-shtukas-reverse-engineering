from fractions import Fraction as Q
from itertools import product

B=[(1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1)]
b1,e1,b2,e2,b3,e3=B
assert [v[1] for v in B]==[2,0,1,1,0,0]
assert [v[2] for v in B]==[0,0,1,0,3,1]
j,r,z=(1,0),(0,1),(1,1)
zero=(0,0)
def mul(n,x): return tuple(n*t for t in x)
def matcol(b,x): return tuple(s*t for s in b for t in x)
def plus(*xs): return tuple(map(sum,zip(*xs)))
def synth(amplitudes): return plus(*(matcol(b,x) for b,x in zip(B,amplitudes)))

def inimage(cols,b,p,h):
    mod=p**h
    rows=[list(c)+[d] for c,d in zip(zip(*cols),b)] if cols else [[d] for d in b]
    while rows and len(rows[0])>1:
        piv=next(((i,j) for i,row in enumerate(rows)
                        for j,x in enumerate(row[:-1]) if x%p),None)
        if piv is None:
            rows=[[v%mod for v in row] for row in rows]
            if any(row[-1]%p for row in rows): return False
            if h==1: return True
            return inimage([tuple(v//p for v in c) for c in zip(*(row[:-1] for row in rows))],
                           tuple(row[-1]//p for row in rows),p,h-1)
        i,j=piv
        rr=rows.pop(i)
        inv=pow(rr[j],-1,mod)
        rows=[[(v-row[j]*w*inv)%mod for k,(v,w) in enumerate(zip(row,rr)) if k!=j]
                                 for row in rows]
    return all(row[-1]%mod==0 for row in rows)

def cols(domains):
    return [matcol(b,x) for b,dom in zip(B,domains) for x in dom]

# Actual six coefficient tags, represented here on a rational two-axis
# fixture only. Earlier range J receives from terminal z. The terminal
# complementary line is z, not r.
left  = [(), (j,r), (j,), (r,), (j,), (z,)]
right = [(j,), (r,), (j,), (r,), (j,), (z,)]
bad   = [(), (r,), (j,), (r,), (j,), (z,)]
good  = [(j,), (j,r), (j,), (r,), (j,), (z,)]
L,R,A,G=map(cols,(left,right,bad,good))
count=0
for p,h in product((2,3,5,7),(1,2,3)):
    q=p**h
    accepted=0
    for x in range(q):
        y=matcol(b3,mul(x,z))
        assert inimage(L,y,p,h) and inimage(R,y,p,h)
        assert inimage(G,y,p,h)
        ok=inimage(A,y,p,h)
        assert ok==(3*x%q==0)
        accepted+=ok
        hybrid=(zero,mul(x,r),mul(6*x,j),zero,mul(-2*x,j),mul(3*x,z))
        assert synth(hybrid)==plus(y,matcol(b1,mul(3*x,j)))
        count+=1
    assert accepted==(3 if p==3 else 1)

def J(x): return x[0],0
def T(x): return mul(x[1],z)
for x in (j,r,z):
    assert T(J(x))==zero and J(T(J(T(x))))==zero
assert J(T(z))==j

# Endpoints/cluster guard with rational score parameters, not a simulator
# of the Gaussian implicit balance. All errors are simultaneous corners.
margins=0
a0=Q(43,100); t=Q(96,100); ep=Q(1,48_000_000); s=ep/64; X0=Q(2)
for N in (20,37,100):
  for Y,u,side,da,Xerr,Ferr in product((Q(786,1000),Q(9,10)),
       (Q(66,100),Q(7,10)),(0,1),(-ep-s/4,-ep+s/4,ep-s/4,ep+s/4),
       (-s/16,s/16),(-s/16,s/16)):
    a=a0+da
    f=(N*Y-(N-2)*u+t-X0-s)/(N-2)
    assert f-s/(16*(N-2))>0
    assert max(f+a,-f-u)<f+u
    X=X0+side*3*ep+Xerr
    assert max(-X+u,-X+t)<X-t
    tau=N*Y-((N-2)*(f+u)+Ferr+(X-t))
    assert tau==s-side*3*ep-Xerr-Ferr
    if side: assert tau < -2*ep <= -abs(da)
    else: assert 7*s/8<=tau<=9*s/8
    margins+=1
print(f"two-slot coupled gate: {count} exact full-row modular membership tests")
print("same fixed target: bad band iff 3*x=0; good band all; both singletons all")
print(f"{margins} rational endpoint/cluster corners; true-column upper roster 1,3,1")
print("genuine-frame algebra fixture: TJ=0, JT(z)=Jz, (JT)^2=0")
