from itertools import product
from random import Random

# Finite integral controls only; these do not replace the original W frames.
R=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
readings=((1,4,7),(1,4,9),(1,5,8),(3,5,8),(2,4,8),(2,6,8))
pair_indices=((2,3),(4,5),(0,1))            # earlier, middle, terminal extrema
pairs=tuple(tuple(readings[i] for i in ii) for ii in pair_indices)
assert tuple((min(a[k] for a in rs),max(a[k] for a in rs)) for k,rs in enumerate(pairs)) == ((1,3),(4,6),(7,9))

# Independent scalar image enumeration: no common lift is presumed.
def allowed(j, rs):
    return tuple(i for i in range(6)
                 if all((j<r[i//2])==(i%2==0) for r in rs))
def images(j, rs, m):
    ids=allowed(j,rs)
    return {tuple(sum(R[k][i]*x for k,x in zip(ids,vals))%m for i in range(3))
            for vals in product(range(m), repeat=len(ids))}
scalar=0
for m in (2,3,4,5,7,9,27):
    for j in range(11):
        assert images(j,readings,m)==set.intersection(*(images(j,rs,m) for rs in pairs))
        scalar+=1

# Different original complement fixtures: earlier projection is coordinate,
# terminal projection is conjugated by an explicit LOWER integral shear.
D=11
ZERO=(0,)*D
def add(x,y,m): return tuple((a+b)%m for a,b in zip(x,y))
def scaled(s,x,m): return tuple(s*a%m for a in x)
def sub(x,y,m): return add(x,scaled(-1,y,m),m)
def pi(v,x): return tuple(a if i<v else 0 for i,a in enumerate(x))
def tr(x,m): return ((x[0]+x[7]+2*x[9])%m,)+x[1:]
def tri(x,m): return ((x[0]-x[7]-2*x[9])%m,)+x[1:]
def rho(v,x,m): return tr(pi(v,tri(x,m)),m)
e9=tuple(int(i==9) for i in range(D))
assert rho(8,e9,3)!=pi(8,e9)
def out(src,m):
    return tuple(tuple(sum(R[k][i]*src[k][j] for k in range(6))%m for j in range(D))
                 for i in range(3))
def admissible(src,rs,m):
    A,B,C,D0,E,F=src
    return all((A,ZERO,C,ZERO,E,ZERO)==(
                   pi(a,A),pi(a,B),pi(u,C),pi(u,D0),pi(t,E),rho(t,F,m))
               for a,u,t in rs)
def mask(lo,hi,x):
    return tuple(v if lo<=i<hi else 0 for i,v in enumerate(x))

rng=Random(27)
runs=repairs=0
for m in (2,3,4,5,7,9,27):
    for _ in range(40):
        x=[tuple(rng.randrange(m) for _ in range(D)) for _ in range(6)]
        true_src=(pi(1,x[0]),mask(3,D,x[1]),pi(4,x[2]),
                  mask(6,D,x[3]),pi(7,x[4]),tr(mask(9,D,x[5]),m))
        assert admissible(true_src,readings,m)
        y1,y2,y3=out(true_src,m)
        pair_sources=[]
        for index,rs in enumerate(pairs):
            source=list(true_src)
            # Add 3-torsion in the terminal pair only, on a grade allowed
            # to 3+ and to its own 1-, but NOT to the global 1-.
            if index==2 and m%3==0:
                e=tuple(m//3 if j==1 else 0 for j in range(D))
                source[4]=add(source[4],e,m)
                source[1]=sub(source[1],e,m)
            assert admissible(source,rs,m)
            assert out(source,m)==(y1,y2,y3)
            pair_sources.append(tuple(source))
        A0,B0,C0,D0,E_t,F0=pair_sources[2]
        Y=rho(7,y3,m)
        assert all(rho(t,y3,m)==Y for _,_,t in readings)
        U=add(add(scaled(-3,y1,m),scaled(2,y2,m),m),Y,m)
        A=pi(1,U)
        assert all(pi(a,U)==A for a,_,_ in readings)
        piY=pi(4,y2)
        assert all(pi(u,y2)==piY for _,u,_ in readings)
        C=sub(piY,scaled(2,A,m),m)
        D1=sub(y2,piY,m)
        F1=sub(y3,Y,m)
        Z=sub(sub(y1,A,m),C,m)
        delta=pi(3,sub(Z,E_t,m))
        assert scaled(3,delta,m)==ZERO and pi(7,delta)==delta
        E=add(E_t,delta,m)
        B=sub(Z,E,m)
        result=(A,B,C,D1,E,F1)
        assert admissible(result,readings,m)
        assert out(result,m)==(y1,y2,y3)
        if delta!=ZERO:
            repairs+=1
            assert not admissible((A,sub(Z,E_t,m),C,D1,E_t,F1),readings,m)
        runs+=1

# All-late middle corridor direct repair on the independent (v,e3) rows.
middle=0
for m in (2,3,4,5,7,9,27):
    for _ in range(100):
        z=tuple(rng.randrange(m) if j>=9 else 0 for j in range(D))
        # Nontrivial projection image fixtures can inject a formal earlier
        # component into z; algebra of (6)-(7) is independent of its grade.
        z=add(z,mask(3,7,tuple(rng.randrange(m) for _ in range(D))),m)
        w=tuple(rng.randrange(m) if j>=9 else 0 for j in range(D))
        n=mask(4,6,z)
        zp=sub(z,n,m)
        p=pi(4,zp)
        q=sub(zp,pi(6,zp),m)
        assert add(p,q,m)==zp
        src=(ZERO,scaled(2,add(q,n,m),m),scaled(3,p,m),scaled(3,q,m),scaled(-1,p,m),w)
        assert out(src,m)==(scaled(2,z,m),scaled(3,sub(z,n,m),m),w)
        middle+=1
print(f"{scalar} exact extrema-pair scalar output enumerations passed")
print(f"{runs} different-complement three-pair reconstructions, including {repairs} nonzero 3-torsion repairs")
print(f"{middle} rank-two middle corridor and exact second-row error checks passed")
