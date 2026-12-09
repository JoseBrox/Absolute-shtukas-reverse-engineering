"""Six global octic/quartic/quadratic corrections certify strict order sixteen in S5."""
from functools import cache
from itertools import product
from math import comb, prod
import numpy as np
from check_c27_fine_eight import FRAMES, ODD, POSITIVE, inv2, scalar_pair, symmetric_column

# Octic radicands in rows 0,4; quartic radicand in row 2;
# positive quadratic radicands in rows 1,3. Other rows have radicand 1.
WITNESSES = [
    (5*7**4*43**5, 2*3**7*5**6, 375, 238, 430),
    (5*7**4*17**6*43**5, 2**5*3**5, 1225, 238, 430),
    (-5**5*17**4*43, 2**5*3**3*5**2, -135, 3, 3),
    (5*7**4*17**2*43**5, 2*3**5, 1225, 238, 430),
    (-5**5*17**6*43, 2*3**5, 1225, 76755, 430),
    (5*7**4*17**4*43**5, 2**5*3**3*5**2, -135, 430, 3),
]
REVERSE = {
    3: ((1,0),(2,1)), 5: ((1,1),(1,1)), 7: ((0,0),(6,1)),
    17: ((0,0),(6,1)), 43: ((1,1),(3,0)),
}


def symmetric(matrix):
    return np.array([symmetric_column(*matrix,j) for j in range(5)],dtype=np.int64).T


def solve(matrix, target):
    """Solve Mx=t mod 32, returning a checked witness or None."""
    a=matrix.copy()%32
    b=target.copy()%32
    m,n=a.shape
    trans=np.eye(n,dtype=np.int64)
    r=0
    while r<min(m,n) and np.any(a[r:,r:]):
        sub=a[r:,r:]
        powers=sub & -sub
        powers[powers==0]=32
        ii,jj=np.unravel_index(np.argmin(powers),powers.shape)
        i,j=r+int(ii),r+int(jj)
        a[[r,i]]=a[[i,r]]
        b[[r,i]]=b[[i,r]]
        a[:,[r,j]]=a[:,[j,r]]
        trans[:,[r,j]]=trans[:,[j,r]]
        t=int(a[r,r]&-a[r,r])
        unit=pow(int(a[r,r])//t,-1,32)
        a[r]=a[r]*unit%32
        b[r]=b[r]*unit%32
        k=a[r+1:,r]//t
        a[r+1:]=(a[r+1:]-k[:,None]*a[r])%32
        b[r+1:]=(b[r+1:]-k*b[r])%32
        k=a[r,r+1:]//t
        a[:,r+1:]=(a[:,r+1:]-a[:,r:r+1]*k)%32
        trans[:,r+1:]=(trans[:,r+1:]-trans[:,r:r+1]*k)%32
        r+=1
    if any(b[i]%a[i,i] for i in range(r)) or any(b[r:]):
        return None
    z=np.zeros(n,dtype=np.int64)
    for i in range(r):
        z[i]=b[i]//a[i,i]
    x=trans@z%32
    assert np.all((matrix@x-target)%32==0)
    return x


def octic_to_sixteen(d,p,k):
    if p!=17:
        return k
    while d%17==0:
        d//=17
    result=next(t for t in range(16) if pow(5,t,17)==d%17)
    assert result%8==k
    return result


def odd_base(p):
    vec=[]
    for f in (0,1):
        (b,h),(a,k)=POSITIVE[p][f],REVERSE[p][f]
        if f:
            a=octic_to_sixteen(1290,p,a)
            b=octic_to_sixteen(25585,p,b)
        vec.append(np.array([b,8*h,8*(h+k),8*k,a]))
    s,h=FRAMES[p]
    change=symmetric(inv2(s))%16
    w,y=(change@v%16 for v in vec)
    inertia=symmetric((1,2,0,1))
    for _ in range(h):
        y=(w+inertia@y)%16
    return 2*np.concatenate([w,y])


def odd_test(p,witness):
    a,b,c,d,e=witness
    target=odd_base(p)
    for j,value,level in [(0,a,3),(4,b,3),(2,c,2),(1,d,1),(3,e,1)]:
        target-=2**(5-level)*np.array(scalar_pair(p,j,value,level,False),dtype=np.int64)
    inertia=symmetric((1,2,0,1))-np.eye(5,dtype=np.int64)
    frob=np.diag([p**(5-j)-1 for j in range(5)])
    assert solve(np.vstack([inertia,frob]),target) is not None


@cache
def unit_log(d,k):
    v=0
    while d%2==0:
        v+=1
        d//=2
    sign=int(d%4==3)
    modulus=2**(k+2)
    power=next(h for h in range(2**k) if ((-1)**sign*pow(5,h,modulus)-d)%modulus==0)
    return sign,v,power


def dyadic_kummer(d,k,g,a,b):
    s,v,w=unit_log(d,k)
    return (s*((g-1)//2)+v*a+w*b)%2**k


def parameters():
    modulus=2**20
    lam=96*pow(215,-1,modulus)%modulus
    invj=(6*pow(215,-1,modulus)*(1-lam))**2 * pow(1-lam+lam*lam,-3,modulus)%modulus
    q=invj
    for _ in range(10):
        sigma=[sum(a**3 for a in range(1,n+1) if n%a==0) for n in range(1,11)]
        e4=1+240*sum(s*pow(q,n,modulus) for n,s in enumerate(sigma,1))
        delta=prod(pow(1-pow(q,n,modulus),24,modulus) for n in range(1,11))
        q=invj*pow(e4,3,modulus)*pow(delta,-1,modulus)%modulus
    t=next(t for t in range(2,modulus,4) if (t*t-q)%modulus==0 and 645*pow(t//2,-1,8)%8==1)
    sd=next(x for x in range(3,modulus,4) if (x*x-25585)%modulus==0)
    return t,sd


def dyadic_value(witness,sd,g,a,b):
    k=lambda d,n:dyadic_kummer(d,n,g,a,b)
    h,r=k(215+sd,1),k(430+2*sd,1)
    v=np.array([4*k(sd,3),16*h,16*(h+r),16*r,2*k(1290,4)],dtype=np.int64)
    a0,a4,c2,d1,d3=witness
    v-=np.array([4*k(a0,3),16*k(d1,1),8*k(c2,2),16*k(d3,1),4*k(a4,3)],dtype=np.int64)
    return v%32


def main():
    for witness in WITNESSES:
        for p in ODD:
            odd_test(p,witness)
    t,sd=parameters()
    # a mod 2 is the action of g on sqrt(2). This superset suffices.
    gens=[(g,a,b) for g in range(1,32,2) for a,b in product(range(16),repeat=2)
          if a%2==int(g%8 in (3,5))]
    assert len(gens)==2048
    matrices=np.array([(g*symmetric((g,2*dyadic_kummer(t,4,g,a,b)%32,0,1))
                        -np.eye(5,dtype=np.int64))%32 for g,a,b in gens])
    probes=[gens.index(z) for z in [(31,0,0),(5,1,0),(1,0,1)]]
    frames=[f for f in product(range(4),repeat=4) if f[2]%2 and f[1]%2 and not f[3]%2]
    assert len(frames)==32
    for root in (sd,-sd):
        values=[np.array([dyadic_value(z,root,*g) for g in gens]) for z in WITNESSES]
        for f in frames:
            change=symmetric(f)
            passed=False
            for v in values:
                target=v@change.T%32
                x=solve(matrices[probes].reshape(15,5),target[probes].reshape(15))
                if x is not None and np.all((matrices@x-target)%32==0):
                    passed=True
                    break
            assert passed,(f,root)
    print('All six global witnesses are strict at the five odd places.')
    print('Every one of 64 dyadic frame/sign cases passes all 2,048 tuple identities.')
    print('S5 contains an order-sixteen class, dim I5=9, log2 |F5|=59.')


def verify_radicals(p):
    from c26_tame_field import Field
    from check_c26_middle import sign
    from check_c27_fine_frames import dihedral
    field=Field(p,4)
    lam=field.integer(96)/215
    r,s=lam.sqrt(),(1-lam).sqrt()
    z=field.ball(field.i8)
    t=field.integer(1290).sqrt().sqrt().sqrt()
    if sign(t**4,24/r):
        t=z*t
    assert (t**4).eq(24/r)
    assert dihedral(t,z,215+4*t**4,215*s)==REVERSE[p]
    return p


if __name__=='__main__':
    import sys
    if '--radicals' in sys.argv:
        from concurrent.futures import ProcessPoolExecutor
        with ProcessPoolExecutor(5) as pool:
            print('Verified the reverse Steinberg signs at',*pool.map(verify_radicals,ODD))
    main()
