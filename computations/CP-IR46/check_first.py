"""Exact bounds for the proof of weight-four first-digit nonvanishing.

Use Python 3.10+ and the standard library. Run "python3 -B check_first.py".
All reported decimals round down, and all arithmetic is rational or integral.
"""
from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import comb, gcd, isqrt, lcm

ALPHA, BETA = F(33,40), F(5,8)
h, g = F(3,50), F(9,100)
H = max(h,g)
D = 1+ALPHA+BETA
d = D-h-g
C = 2+4*ALPHA+6*BETA
END = 4*(1+h)
RHO = (F(1,4), F(1,3))
MASK = tuple(zip(RHO, (1,-1)))
K12 = (-96,-84,-72,-60,-48,-42,-40,-36,-24,-12,0,12,16,18,20,24)
Q2 = tuple(range(-14,1))
U2 = (1,2,3,4)


def decimal_floor(x,n=7):
    y = (x*10**n)//1
    s = "-" if y<0 else ""
    return f"{s}{abs(y)//10**n}.{abs(y)%10**n:0{n}}"


# Chamber decomposition for t=p/m. Within each chamber every shape
# has affine width in c/m. Every width is evaluated at the chamber midpoint.
JS = tuple(range(-6,7))
ES = tuple((j+sign*x,v) for j in JS for x,v in zip(RHO,(h,g)) for sign in (-1,1))


def chambers(L,R,poles=True):
    assert L>0 and H/L+F(5,6)<7
    lines = {(F(0),F(0)), (F(0),F(1,2))}
    if poles:
        assert 1/L+F(1,2)<7
        lines.update((F(0),x) for x in RHO)
        lines.update((sign*v,F(-j)) for j in JS for v in (F(1),ALPHA,BETA)
                     for sign in (-1,1))
    lines.update((sign*v,-e) for e,v in ES for sign in (-1,1))
    # A boundary can be removed only if it misses the whole strip.
    lines = [(a,b) for a,b in lines if max(a+b*L,a+b*R)>=0
             and min(a+(b-F(1,2))*L,a+(b-F(1,2))*R)<=0]
    cuts={L,R}
    for (a,b),(x,y) in combinations(lines,2):
        if b==y:
            continue
        t=(x-a)/(b-y)
        if L<t<R and 0<=a+b*t<=t/2:
            cuts.add(t)
    if poles:
        cuts.update(F(i,100) for i in range(1,425) if L<F(i,100)<R)
    cuts=sorted(cuts)
    for l,r in zip(cuts,cuts[1:]):
        t=(l+r)/2
        points=sorted(a+b*t for a,b in lines if 0<=a+b*t<=t/2)
        assert points[0]==0 and points[-1]==t/2
        widths=defaultdict(F)
        for u,v in zip(points,points[1:]):
            c=(u+v)/2
            ee=tuple(e for e,w in ES if abs(c+t*e)<w)
            if poles:
                ss=tuple((j,2+2*(y<ALPHA)+2*(y<BETA))
                         for j in JS if (y:=abs(c+t*j))<1)
                mask=sum(c>x*t for x in RHO)
                widths[ss,ee,mask]+=v-u
            else:
                widths[len(ee)%2]+=v-u
        assert sum(widths.values())==t/2
        yield r-l,widths


@cache
def germ(j,i):
    # Taylor coefficient of degree i at j, signed sum from 0 to j.
    return (-1)**i*(1 if j>=0 else -1)*sum(
        h0*((j-r-x)**(-i-1)+(j-r-1+x)**(-i-1))
        for r in range(min(0,j),max(0,j)) for x,h0 in MASK)


@cache
def offset4(shape):
    ss,ee,_=shape
    M=sum(w for j,w in ss)-len(ee)
    return M*M-sum(w*w for j,w in ss)-len(ee)


@cache
def moments(shape):
    """Integer multiples of Lambda(z^a R), decomposed into coefficients
    of 1, p^(3+kappa) X and p^6 Y. Only fixed rational factors are removed.
    """
    ss,ee,mask=shape
    W=sum(w for j,w in ss)
    n=W+2
    L=2*n-1
    mat=[[F(0)]*L for _ in range(3)]

    def add(u,r,coeffs):
        # Linear combination of the r-th Taylor coefficient of z^a at u.
        if not any(coeffs):
            return
        for a in range(r,L):
            weight=comb(a,r)*u**(a-r)
            for k,b in enumerate(coeffs):
                if b:
                    mat[k][a]+=weight*b

    for x,h0 in MASK[:mask]:
        c=F(h0)
        for e in ee:
            c*=(-x-e)
        for j,w in ss:
            c/=(-x-j)**w
        add(-x,0,(c,0,0))
    for j,w in ss:
        # A is the regularized series (z-j)^w R(z) at j.
        A=[F(1)]+[F(0)]*(w-1)
        for k,r in ss:
            if k!=j:
                co=[F((-1)**i*comb(i+r-1,i),(j-k)**(i+r)) for i in range(w)]
                A=[sum(A[a]*co[i-a] for a in range(i+1)) for i in range(w)]
        for e in ee:
            A=[(j-e)*x+y for x,y in zip(A,[0]+A[:-1])]
        for i in range(w):
            a=-sum(A[r]*germ(j,i-r) for r in range(i+1))
            b=A[i-2] if i>=2 else 0
            c=-A[i-4] if i>=4 else 0
            add(j,w-i-1,(a,b,c))
    den=lcm(*(x.denominator for row in mat for x in row))
    nums=[[int(x*den) for x in row] for row in mat]
    common=gcd(*(x for row in nums for x in row))
    if common>1:
        nums=[[x//common for x in row] for row in nums]
    return W-len(ee),n,nums


def exact_quotient(value,den):
    q,r=divmod(value,den)
    if r:
        raise ArithmeticError("Nonexact determinant division")
    return q


def polynomial_supports(B, width):
    """Signed expansion, using a power of two as the base."""
    u=[]
    base=1<<width
    while B:
        c=B%base
        if c>=base//2:
            c-=base
        B=(B-c)>>width
        u.append(c)
    return u


def packing(nums,n):
    m=max(abs(a) for row in nums for a in row)
    # Bound the coefficient l1 norm of any minor by det expansion.
    return 2+n*(3*n*m+1).bit_length()


def expansion_weights(c,w,r):
    a=polynomial_supports(c,w)
    return tuple((i%r,i//r) for i,t in enumerate(a) if t)


@cache
def smith_all(shape):
    # Kronecker substitution.  Every minor has X-degree below r.
    # The base exceeds twice the coefficient bound on every minor.
    ss,_,_=shape
    M,n,nums=moments(shape)
    r=1+sum(max(0,w-2) for _,w in ss)
    width=packing(nums,n)
    data=[a+(b<<width)+(c<<(width*r)) for a,b,c in zip(*nums)]
    A=[data[i:i+n] for i in range(n)]
    out={k:[] for k in K12}

    def eliminate(A,R,C,P,possible):
        if not A or not possible:
            return
        best={k:(24,-1,-1,0) for k,_ in possible}
        for i,row in enumerate(A):
            for j,B in enumerate(row):
                if not B:
                    continue
                exps=expansion_weights(B,width,r)
                cost=12*(R[i]+C[j]-M)
                for k,prev in possible:
                    h=min((k+36)*u+72*v for u,v in exps)
                    now=cost+h-prev
                    if now<best[k][0]:
                        best[k]=now,i,j,h
        options={}
        for k,(b,i,j,w0) in best.items():
            if b<24:
                assert not out[k] or b >= out[k][-1]
                out[k].append(b)
                options.setdefault((i,j),[]).append((k,w0))
        # Bareiss elimination, grouping scales with the same pivot.
        for (i,j),ks in options.items():
            B=A[i][j]
            small=[[exact_quotient(A[h][l]*B-A[h][j]*A[i][l],P)
                    for l in range(len(C)) if l!=j]
                   for h in range(len(R)) if h!=i]
            eliminate(small,R[:i]+R[i+1:],C[:j]+C[j+1:],B,ks)
    eliminate(A,list(range(n)),list(range(n)),1,[(k,0) for k in K12])
    return {k:tuple(v) for k,v in out.items()}


def primitive(coeff):
    a=list(coeff)
    while a and a[-1]==0:
        a.pop()
    if not a:
        return ()
    g=gcd(*a)
    if a[-1]<0:
        g=-g
    return tuple(x//g for x in a)


def derivative(A):
    return primitive(i*x for i,x in enumerate(A) if i)


def divide(A,B):
    # Exact division over the integers, also used to test divisibility.
    c=[0]*(len(A)-len(B)+1)
    a=list(A)
    for i in reversed(range(len(c))):
        q=c[i]=a[i+len(B)-1]//B[-1]
        for j,x in enumerate(B):
            a[i+j]-=q*x
    if any(a):
        raise ArithmeticError("Not an exact polynomial quotient")
    return tuple(c)


def poly_gcd(A,B):
    while B:
        t=A
        while len(t)>=len(B):
            h=len(t)-len(B)
            t=primitive(x*B[-1]-(t[-1]*B[i-h] if i>=h else 0)
                        for i,x in enumerate(t))
        A,B=B,t
    return A


def determinant(A):
    A=[list(r) for r in A]
    n=len(A)
    sign=1
    prev=1
    for i in range(n):
        k=next((k for k in range(i,n) if A[k][i]),None)
        if k is None:
            return 0
        if k!=i:
            A[k],A[i]=A[i],A[k]
            sign=-sign
        pivot=A[i][i]
        for j in range(i+1,n):
            val=A[j][i]
            for k in range(i+1,n):
                A[j][k]=exact_quotient(A[j][k]*pivot-val*A[i][k],prev)
        prev=pivot
    return sign*prev


def interpolate(a):
    # Forward differences at 0,1,...,n, after multiplication by n!.
    b=list(a)
    P=(b[0],)
    factor=[1]
    for k in range(1,len(a)):
        factor=[x-(k-1)*y for x,y in zip([0]+factor, factor+[0])]
        b=[r-l for l,r in zip(b,b[1:])]
        P=tuple(k*x+b[0]*y for x,y in zip(P+(0,),factor))
    # No branches through zero are used.
    P=primitive(P)
    while P and not P[0]:
        P=P[1:]
    return P


def angular_polynomial(shape,l,shift):
    _,n,nums=moments(shape)
    if l+shift>n:
        return ()
    ids=list(range(l))
    ids[-1]+=shift
    a,b,_=nums
    return interpolate([determinant([[a[i+j]+x*b[i+j] for i in ids] for j in ids])
                        for x in range(l+1)])


def minor_count(shape):
    ss,ee,mask=shape
    M,n,nums=moments(shape)
    rank=sum(w if j else max(0,w-2) for j,w in ss)+sum(-x not in ee for x in RHO[:mask])
    return min(max(0,(M+5)//2),rank)


@cache
def raw_factors(shape):
    return [[angular_polynomial(shape,l,s) for s in (0,1)]
             for l in range(1,minor_count(shape)+1)]


def may_intersect(A,B,p=65537):
    """False implies coprimality since both leading terms survive."""
    if not (A[-1]%p and B[-1]%p):
        return True
    b=B
    a=A
    while len(b)>1:
        a=list(a)
        while len(a)>=len(b):
            h=len(a)-len(b)
            c=a[-1]
            d=b[-1]
            a=[(t*d)%p for t in a[:h]]+[(x*d-y*c)%p for x,y in zip(a[h:-1],b)]
            while a and not a[-1]:
                a.pop()
        a,b=b,a
    return not b


def fast_gcd(A,B):
    if len(A)<2 or len(B)<2:
        return (1,)
    if A==B:
        return A
    if not may_intersect(A,B):
        return (1,)
    return poly_gcd(A,B)


def radical_basis(raw):
    # Each gcd split is on a squarefree polynomial.
    all_p={f for arr in raw.values() for row in arr for f in row if len(f)>1}
    basis=[]
    splits=set()
    for f in all_p:
        while len(f)>1:
            deriv=derivative(f)
            g=fast_gcd(f,deriv)
            splits.add(divide(f,g))
            f=g
    for f in sorted(splits,key=lambda x:(len(x),x)):
        for i in range(len(basis)):
            g=fast_gcd(f,basis[i])
            if len(g)>1:
                if g!=basis[i]:
                    basis[i]=divide(basis[i],g)
                    basis.append(g)
                f=divide(f,g)
                if len(f)==1:
                    break
        if len(f)>1:
            basis.append(f)
    # Reconstruct each polynomial as product of factors. No irreducibility needed.
    decompositions={():None,(1,):{}}
    basis.sort(key=lambda x:(len(x),x))
    for f in all_p:
        row=decompositions[f]={}
        for g in basis:
            if len(f)<len(g):
                break
            if len(f)==len(g):
                if f==g:
                    row[g]=1
                    f=(1,)
                    break
                continue
            while len(f)>=len(g) and f[-1]%g[-1]==0 and f[0]%g[0]==0:
                try:
                    q=divide(f,g)
                except ArithmeticError:
                    break
                f=q
                row[g]=row.get(g,0)+1
        assert f==(1,), f
    return decompositions


def smith12(shape,k12):
    return smith_all(shape)[k12]


@cache
def root_sets():
    shapes={s for _,pieces in chambers(F(3,10),2) for s in pieces}
    raw={s:raw_factors(s) for s in shapes}
    return radical_basis(raw)


def factors(shape,l,shift):
    return root_sets()[raw_factors(shape)[l-1][shift]]


@cache
def cap4(shape):
    """Base costs b_c(q) and angular increments, both multiplied by 2."""
    ss,ee,mask=shape
    M,n,nums=moments(shape)
    rank=sum(w if j else max(0,w-2) for j,w in ss)+sum(-x not in ee for x in RHO[:mask])
    data=[(0,{},None)]
    cand=set()
    for l in range(1,min(max(0,(M+5)//2),rank)+1):
        p0=factors(shape,l,0)
        p1=factors(shape,l,1)
        data.append((2*l*(l-1-M),p0,p1))
        cand.update((p0 if p0 is not None else p1) or {})

    def cost(key,u2):
        levels=[b+min(8,u2*f.get(key,0) if f is not None else 8,
                      4+u2*gp.get(key,0) if gp is not None else 8) for b,f,gp in data]
        return tuple(min(y-l*q2 for l,y in enumerate(levels)) for q2 in Q2)

    base=cost(None,1)
    increments={}
    for key in cand:
        inc=tuple(y-x for u2 in U2 for x,y in zip(base,cost(key,u2)))
        assert min(inc)>=0
        if max(inc)>0:
            increments[key]=inc
    return base,increments


def hull(lines,mass,N):
    """Twice the integral of the main polygon, with active -3 width.
    Here y has been multiplied by N and the line values by 12N.
    """
    slopes=[]
    start=[]
    for k12,level in sorted(lines.items(),reverse=True):
        while slopes:
            q,v=slopes[-1]
            x=F(v-level,q-k12)
            if x>start[-1]:
                break
            slopes.pop()
            start.pop()
        if not slopes:
            x=F(0)
        slopes.append((k12,level))
        start.append(x)
    out=F(0)
    active=F(0)
    for (k12,level),l,r in zip(slopes,start,start[1:]+[F(mass)]):
        r=min(r,F(mass))
        if r>l:
            out+=(2*level-k12*(l+r))*(r-l)
            if k12==-36:
                active=r-l
    return out/(12*N*N),active/N


def energy(values):
    """Initial flow and dual gain of the increasing concave hull,
    using each angular depth u2/2.
    """
    pts=[(F(0),F(0))]
    for u2,y in zip(U2,values):
        x=F(u2,2)
        if y<=pts[-1][1]:
            continue
        while len(pts)>1:
            a,b=pts[-1]
            c,e=pts[-2]
            if (b-e)*(x-a)>(y-b)*(a-c):
                break
            pts.pop()
        pts.append((x,y))
    if len(pts)<2:
        return F(0),F(0)
    return pts[1][1]/pts[1][0],sum((b-e)**2/(a-c) for (c,e),(a,b) in zip(pts,pts[1:]))


def midpoint(widths,smith,angular):
    N=lcm(d.denominator,*(x.denominator for x in widths.values()))
    weights={s:int(x*N) for s,x in widths.items()}
    mass=int(d*N)
    offset=sum(3*offset4(s)*w for s,w in weights.items())
    if smith:
        lines={}
        for k12 in K12:
            left=mass
            v=offset
            costs=sorted((z,w) for s,w in weights.items() for z in smith12(s,k12))
            for z,w in costs:
                v+=z*min(left,w)
                left-=min(left,w)
            lines[k12]=v+24*left
        area,active=hull(lines,mass,N)
        if not angular or not active:
            return area,F(0)

    base=[offset+6*q2*mass for q2 in Q2]
    length=len(Q2)
    gain_by_root=defaultdict(lambda:[0]*(length*len(U2)))
    for s,w in weights.items():
        b0,inc=cap4(s)
        for i,z in enumerate(b0):
            base[i]+=6*w*z
        for key,deltas in inc.items():
            a=gain_by_root[key]
            for i,z in enumerate(deltas):
                a[i]+=6*w*z
    if not smith:
        lines={-36:max(base)}
        area,active=hull(lines,mass,N)
    else:
        assert max(base)<=lines[-36]
    flow=val=F(0)
    for key,inc in gain_by_root.items():
        values=[]
        for i in range(len(U2)):
            best=max(b+inc[i*length+j] for j,b in enumerate(base))
            values.append(F(best-lines[-36],12*N))
        f,v=energy(values)
        flow+=(len(key)-1)*f
        val+=(len(key)-1)*v
    if flow>active:
        scale=active/flow
        val*=2*scale-scale**2
    return area,val


def nonarch():
    lo=F(3,10)
    odd=sum(length*widths[1] for length,widths in chambers(F(1,50),lo,False))
    total=lo*(-2*d*(C-(h+g)/2)+3*d*d)+d*odd/2
    print("0 to 3/10",decimal_floor(total),flush=True)
    for L,R in ((lo,F(4,5)),(F(4,5),F(2)),(F(2),END)):
        main=angular=F(0)
        n=0
        for size,widths in chambers(L,R):
            a,b=midpoint(widths,L>=F(4,5),L<2)
            # Round down contributions to keep denominators small.
            main+=F((size*a*10**12)//1,10**12)
            angular+=F((size*b*10**12)//1,10**12)
            n+=1
        print(L,"to",R,n,"chambers",decimal_floor(main),decimal_floor(angular),flush=True)
        total+=main+angular
    tail=4*(D-END/12)**3
    print(END,"to",12*D,decimal_floor(tail),flush=True)
    total+=tail
    print("Nonarchimedean lower bound",decimal_floor(total),flush=True)
    return total

def value_lower(x, J, w, S):
    # g(x) = sqrt(1-z^2) sum_j w_j U_{j-1}(z), z=1-2x/J.
    z = 1 - 2*x/J
    a,b = z.numerator,z.denominator
    assert 0 < b and abs(a) <= b
    u0,u1,body = 0,1,0
    for v in w:
        body = b*body + v*u1
        u0,u1 = u1,2*a*u1 - b*b*u0
    # body / b^{N-1} is the indicated polynomial sum.
    t = isqrt((b*b-a*a)*(body*S)**2)//(b**len(w))
    # A lower bound for S*g(x), losing at most one unit.
    return t if body >= 0 else -t-1


def finite(l,r,J,w,n=8192,S=10**8):
    L = r-l
    q = sum((j+1)*v*v for j,v in enumerate(w))
    d = sum((j+1)*abs(v) for j,v in enumerate(w))
    # On a cell the oscillation of g is at most d times the angle increment.
    # The increments telescope over the interval to at most pi < 22/7.
    # Thus for k cells P_w(k L/n) >= L/(n*S) (sum a[:k] - 22 d S/7).
    a = sorted(value_lower(l+F(2*i+1,2*n)*L,J,w,S) for i in range(n))
    s = -22*d*S
    lower = 0
    for ai in a:
        lower += max(0,s)**2
        s += 7*ai
    # Left endpoints suffice by monotonicity of the positive part.
    return F(4*lower,49*S*S*q)*(L/n)**3


def log_between_1_and_2(x,N=20):
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    lo = 2*sum(z**(2*i+1)/(2*i+1) for i in range(N))
    hi = lo + 2*z**(2*N+1)/((2*N+1)*(1-z*z))
    return lo,hi


def log_lo(x):
    x=F(x)
    assert x>0
    k=0
    while x>2:
        x/=2
        k+=1
    while x<1:
        x*=2
        k-=1
    return log_between_1_and_2(x)[0] + k*log_between_1_and_2(F(2))[int(k<0)]


def infinite(alpha,beta,L):
    M=beta**2/(alpha**2*(alpha**2-beta**2))
    t=1-alpha
    V=alpha**2*(1-alpha**2)
    lamlo=1-t*alpha/(F(314,100)*V)
    assert lamlo>0 and M*V<=1
    G=log_lo(16/(M*V))/4
    h0=log_lo(1/(M*V))/2
    P=G+F(3,2)+log_lo(2*V*lamlo/alpha)
    assert P+log_lo(1/beta)>=F(1,2)
    b=L-2*t
    assert 0<b<=beta-t and P+log_lo(1/(beta-t))>=F(3,2)
    return 2*(G*L**3/3+h0*(b**3/3+t*b**2)
              + b**3/3*(P+F(1,3)+log_lo(1/b)))


def arch():
    w3=(10000,2151,-158,595,72,-419,68,114,-124,48,60,-84)
    w2=(10000,-3873,-1048,2209,-743,-652,692,-72,-186,39,-6,171)
    a=finite(F(0),BETA-H,ALPHA-H,w3,16384)
    b=finite(BETA-H,ALPHA-H,1-H,w2,16384)
    c=infinite(ALPHA,BETA,d-2*ALPHA)
    print("Archimedean lower bound",*(decimal_floor(t) for t in (a,b,c)),
          "=>",decimal_floor(a+b+c),flush=True)
    return a+b+c


if __name__=="__main__":
    print("Exact integer and rational certificate",flush=True)
    real=arch()
    finite_bound=nonarch()
    total=real+finite_bound
    print("Total lower bound",decimal_floor(total),flush=True)
    print("Local shapes for elimination and angular determinants",
          smith_all.cache_info().currsize,raw_factors.cache_info().currsize)
    assert real>F(3986745,10**7)
    assert finite_bound>-F(3797835,10**7)
    assert total>F(1889,100000)
    assert (D-END/12)**2<4*d*BETA
    assert F(1889,100000)/(4*d*BETA*12*D)>F(1,9000)
