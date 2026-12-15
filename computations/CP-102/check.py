"""CP102. Exact fixed-point enclosures and finite checks, Python 3.12."""
import json
from fractions import Fraction as Q
from math import factorial, comb

S = 10**32
def mul(x,y):
    return x*y//S

def exp_minus(x):
    """x is a signed fixed-point number in [-3.4,32]. Error < 10^-21."""
    assert -34*S//10<=x<=32*S
    # Degree 21 Taylor at -x/128, then 7 squarings.
    t=S
    for j in range(21,0,-1):
        t=S+(-x*t)//(128*S*j)
    for j in range(7):
        t=mul(t,t)
    return t

def grid():
    # A separate exact rational log(2) certificate.
    lo=sum(Q(2,(2*i+1)*3**(2*i+1)) for i in range(10))
    assert Q(693147,10**6)<lo<lo+Q(3,3**21)<Q(693148,10**6)
    assert Q(367,100)*lo>Q(25435,10000)+Q(3,10**4)
    h=S//2000
    b=2920
    u=400
    a=2*b+5087
    def F(i):
        return exp_minus(exp_minus(i*h))
    def pole(i):
        z=exp_minus((b+2*i)*h)
        v=exp_minus(i*h)
        assert v<82*S//100
        out=0
        zk=vk=S
        for k in range(1,8):
            zk=mul(zk,z)
            vk=mul(vk,v)
            out+=(-1)**(k+1)*(zk*S//(factorial(k)*(S-vk)))
        return mul(out,F(a-b-i))
    def trap(f,l,r):
        return Q(f(l)+f(r)+2*sum(f(i) for i in range(l+1,r)),4000*S)
    domain=trap(lambda i:mul(F(i),F(a-i)),-6000,a+6000)
    small=trap(lambda i:mul(F(i),F(a-i)),-6000,b+u)
    poles=trap(pole,u,14800)
    # Error allowances from Sections 2-3, including rounding at nodes.
    def err(length,M):
        return Q(length*M,12*2000**2)+Q(1,10**10)
    lower=domain-err(12,6)
    upper_a=small+err(5,6)+Q(1,10**8)
    upper_b=poles+err(8,200)+Q(1,10**7)
    margin=lower-3*(upper_a+upper_b)
    assert margin>Q(22,100000)
    def interval(x):
        n=x*10**10
        return [n//1, n//1+1]
    return dict(units='1e-10',domain_trap=interval(domain),small_trap=interval(small),
                pole_upper_trap=interval(poles),certified_continuum_margin=interval(margin))

def rectangles():
    # Independent enclosure. Only monotonicity on each interval is used.
    # Bounds are inclusive integers in units 1/R. All divisions directed.
    R=1<<112
    L=40000
    def up(n,d):return -((-n)//d)
    def loexp(z):
        # (1-z/2^42)^(2^42) <= exp(-z) for z >= 0 in range
        t=R-up(z,1<<42)
        assert 0<=t<=R
        for _ in range(42): t=(t*t)>>112
        return t
    def hiexp(z):
        # (1+z/2^42)^(-2^42) >= exp(-z)
        t=up(R*R,R+(z>>42))
        for _ in range(42): t=up(t*t,R)
        return t
    b,u,a=58400,8000,218540
    assert (b,u,a)==(L*146//100,L//5,L*54635//10000)
    L0=3*L
    # Lower & upper step ratios from the alternating Taylor series.
    w=Q(1,L)
    w0=1-w+w*w/2-w**3/6
    w1=w0+w**4/24
    q0=int(w0*R)
    q1=up(w1.numerator*R,w1.denominator)
    x=y=R
    zs=[]
    for j in range(b+2*L*74//10+1):
        zs.append((x,y))
        x=x*q0//R
        y=up(y*q1,R)
    def edges(j):
        if j>=0:return zs[j]
        x,y=zs[-j]
        return R*R//y,up(R*R,x)
    low,high=[],[]
    for i in range(-L0,a+L0+1):
        x,y=edges(i)
        low.append(loexp(y))
        high.append(hiexp(x))
    # e^{-e^3}/e^3 and geometric right tail.
    assert high[0]*10**8<R
    end=L*74//10
    assert zs[b+2*end][1]*10**7<2*(R-zs[end][1])
    domain=sum(low[i+L0]*low[a-i-1+L0] for i in range(-L0,a+L0))
    small=sum(high[i+1+L0]*high[a-i+L0] for i in range(-L0,b+u))
    pole=0
    for i in range(u,end):
        z0,z1=zs[b+2*i]
        r0,r1=zs[i]
        total=0
        a0=a1=b0=b1=R
        for k in range(1,6):
            a0,a1=a0*z0//R,up(a1*z1,R)
            b0,b1=b0*r0//R,up(b1*r1,R)
            if k%2: total+=up(R*a1,factorial(k)*(R-b1))
            else: total-=R*a0//(factorial(k)*(R-b0))
        assert total>0
        pole+=total*high[a-b-i+L0]
    val=Q(domain-3*(small+pole),R**2*L)-Q(33,10**8)
    finite=val-Q(8,2**20)-Q(120,10**6*2**40)
    assert finite>Q(1,10000)
    return dict(mesh_denominator=L,continuum_lower_1e10=int(val*10**10),
                finite_lower_1e10=int(finite*10**10))

def graph():
    cases=0
    for r in (5,6,40,600*6**2):
        for n in (2,3,7,2**21+1):
            D=500*n*n
            s=D-5*n*n
            N=2*D+D//5
            E=[max(0,(j-1)*D-4*n*n*j) for j in range(1,r+1)]
            assert E[4]==4*s
            d=1+r*(r+1)//2
            assert (1+Q(23,10)*s)*d+3*sum(E)<(r+2)**3*(N+1)
            w=(Q(19,100),Q(19,100),Q(1998,10000))
            C=sum(Q(E[4])*u+(1-5*u)*sum(Q(f,j) for j,f in enumerate(E,1) if j!=5)/r
                  for u in w)
            assert C>Q(229,100)*D
            scale=Q(N-2*D,4)/(C-2*D-Q(s,200))
            cutoff=2*D*scale+Q(N-2*D,4)
            assert 0<scale<=Q(1,4)
            assert scale*(C-4*s*sum(w[:2])+1+Q(1501,1000)*s)<cutoff<C*scale
            cases+=1
    # Recheck the p=53 seed in CP101 at the polynomial level.
    p=53
    H=[10,17,45,19,42,49,42,2,21,36,12,5,8,31,30,35,38,1]+[0]*9
    b,c=4*p//5,(4*p+4)//5
    for f in [[comb(b,j) for j in range(b+1)],
              [0]+[-(comb(p,j)//p) for j in range(1,p)]+[0]]:
        vals=[0]*(len(H)+len(f)-1)
        for i,x in enumerate(H):
            for j,y in enumerate(f):
                vals[i+j]+=x*y
        assert all((i>=c or len(vals)-1-i>=c or z%p==0) for i,z in enumerate(vals))
    a=next(j for j in range(1,p-1) if sum(x*j**i for i,x in enumerate(H))%p)
    assert (a+1)%p and a%p
    return dict(graph_weights=cases,seed_prime=p,nonzero_A_over_B=a)

def lattice_test():
    # Direct integer translation of two actual Witt digits.
    def prod(A,B):
        out={}
        for (i,j),v in A.items():
            for (r,s),u in B.items():
                key=(i+r,j+s)
                out[key]=out.get(key,0)+v*u
        return out
    cases=0
    for p in (2,3,5,7):
        def vp(x):
            if not x:return 10**6
            count=0
            while x%p==0:
                x//=p;count+=1
            return count
        for a in (0,1,p,p*p):
            for b in (0,1,p,p**2,p**p):
                X={(1,0):1,(0,0):a}
                Y={(0,1):1,(0,0):b}
                for j in range(1,p):Y[j,0]=-(comb(p,j)//p)*a**(p-j)
                R={(0,0):1}
                cols=[]
                for l in range(15//p+1):
                    T=R
                    for k in range(16-l*p):
                        deg=k+p*l
                        loss=max(deg-i-p*j-vp(v) for (i,j),v in T.items())
                        cols.append((deg,loss,k*(1-vp(a))+l*(p-vp(b))))
                        T=prod(T,X)
                    R=prod(R,Y)
                for d in range(16):
                    assert max(v for h,v,_ in cols if h<=d)==max(v for h,_,v in cols if h<=d)
                    cases+=1
    return cases

def rows():
    # A finite check of raw multiplicities and the two retained cuts.
    import itertools
    s=0
    for p in (2,3,5):
        for m in (1,2):
            P=p**m
            for D in (1,2,3):
                for i in (1,2):
                    for N in (2*D,2*D+1,2*D+3):
                        for a,b in itertools.product(range(0,(N+5)*P+1,p),repeat=2):
                            dom=max(0,N*P-a-b+1)
                            small=max(0,min((D+i)*P,N*P-b+1)-a)
                            poles=sum(max(0,(a-D*P-1)//e-i*P+1) if N*P-b>=(a-D*P-1)//e+D*P
                                      else max(0,N*P-b-(D+i)*P+1)
                                      for e in range(2,(a-D*P)//(i*P)+1))
                            check=[0,0,0]
                            for d in range(0,N*P-b+1):
                                if d>=a:
                                    check[0]+=1
                                    if d<(D+i)*P:check[1]+=1
                                if d>=(D+i)*P:
                                    # (e-1)*D*P+d+a>(e+1)*d
                                    for e in range(2,N+6):
                                        check[2]+=(e-1)*D*P+d+a>(e+1)*d
                            assert check==[dom,small,poles]
                            s+=1
    return s

def moments():
    import itertools
    cases=0
    for p in (2,3,5):
        for r in range(1,4):
            w=[p**j for j in range(1,r+1)]
            for a in range(1,34):
                total=sum(max(0,a-sum(u*v for u,v in zip(b,w)))
                          for b in itertools.product(*(range(1+a//v) for v in w)))
                assert total*factorial(r+1)*p**(r*(r+1)//2)>=a**(r+1)
                cases+=1
    return cases


def smith_profiles():
    # Compute actual Smith exponents by pivoting over Z/p^(D+1).
    def val(x):
        if not x:return D+1
        e=0
        while not x%p:
            e+=1;x//=p
        return e
    def times(f,g):
        ans={}
        for (i,j),v in f.items():
            for (s,t),u in g.items():
                k=i+s,j+t
                ans[k]=(ans.get(k,0)+u*v)%mod
        return ans
    def matrix(a,b):
        X={(1,0):1,(0,0):a}
        Y={(0,1):1,(0,0):b}
        for j in range(1,p):Y[j,0]=-(comb(p,j)//p)*a**(p-j)
        cols={(0,0):{(0,0):1}}
        for i,j in mons[1:]:
            cols[i,j]=times(cols[i-1,j],X) if i else times(cols[i,j-1],Y)
        return [[cols[z].get((i,j),0)*p**(i+p*j)%mod for z in mons] for i,j in mons]
    def pivots(A):
        out=[]
        while A[0]:
            e,i,j=min((val(x),i,j) for i,row in enumerate(A) for j,x in enumerate(row))
            assert e<=D
            out.append(e)
            v=A.pop(i)
            unit=pow(v[j]//p**e,-1,mod)
            v=[x*unit%mod for x in v]
            B=[]
            for row in A:
                u=row[j]//p**e
                B.append([(x-u*y)%mod for l,(x,y) in enumerate(zip(row,v)) if j!=l])
            A=B
        return out
    data=[]
    for p,D in [(7,14),(11,19),(13,20)]:
        mod=p**(D+1)
        mons=sorted(((i,j) for j in range(D//p+1) for i in range(D-p*j+1)),key=lambda t:t[0]+p*t[1])
        costs=[i+p*j for i,j in mons]
        one=matrix(2,1)
        assert pivots(one+one)==costs
        many=pivots(sum((matrix(a,a*a+1) for a in range(6)),[]))
        assert all(2*x<=y for x,y in zip(many,costs))
        data.append(dict(p=p,D=D,one_center_index_exponent=sum(costs),
                         six_center_index_exponent=sum(many),smith=many))
    return data

if __name__=="__main__":
    assert __debug__
    print(json.dumps(dict(trapezoids=grid(),rectangles=rectangles(),
                         graph=graph(),lattice_cases=lattice_test(),
                         smith_profiles=smith_profiles(),row_counts=rows(),moment_boxes=moments()),indent=2))
