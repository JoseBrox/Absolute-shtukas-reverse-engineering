"""Exact finite controls of the abstract delayed-event paired block.
No native valuations, no unbounded determinant or Lean verification.
Python standard library; run without -O.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd

def require(condition):
    if not condition:
        raise AssertionError("exact control failed")

def axis(m,j,c=1):
    return tuple(c if i==j else 0 for i in range(1,m+1))

def add(x,y,q):
    return tuple((a+b)%q for a,b in zip(x,y))

def mul(i,x,q):
    return tuple(i*a%q for a in x)

def col(m,j):
    if j==0:
        return axis(m,1)
    return tuple(2 if i==j else -1 if i==j+1 else 0 for i in range(1,m+1))

def read(m,c,x,q):
    columns=[col(m,j) for j in range(c,m+1)]
    return tuple(sum(v*a[i] for v,a in zip(x,columns))%q for i in range(m))

@lru_cache(None)
def all_reads(m,c,q):
    return frozenset(read(m,c,x,q) for x in product(range(q),repeat=m+1-c))

@lru_cache(None)
def fresh_image(m,c,b,q):
    return frozenset(x for x in all_reads(m,c,q) if not any(x[b:]))

def gen(m,c,b):
    if c==0:
        return tuple(axis(m,j) for j in range(1,b+1))
    if c==b+1:
        return ()
    return tuple(col(m,j) for j in range(c,b))+(axis(m,b,2**(m-b+1)),)

@lru_cache(None)
def span(m,q,G):
    values={(0,)*m}
    for g in G:
        translates={mul(i,g,q) for i in range(q)}
        if translates<=values:
            continue
        values={add(x,y,q) for x in values for y in translates}
    return frozenset(values)

def span_of(m,q,G):
    return span(m,q,tuple(sorted(set(tuple(v%q for v in g) for g in G))))

def states(m):
    return [(0,0)]+[(b,c) for j in range(m) for b,c in ((j,j+1),(j+1,j+1))]+[(m,m+1)]

kernel_checks=flat_checks=partition_checks=phase_checks=norm_checks=depth_controls=0
for m in (1,2,3,4,5,8,16,32,64):
    # C = [-I A; 0 I], explicit full small matrix to check actual bound/involution.
    d=2*m+1
    A=list(zip(*(col(m,j) for j in range(m+1))))
    C=[tuple((-1 if i==j else 0) for j in range(m))+tuple(A[i]) for i in range(m)]
    C += [tuple(1 if j==i else 0 for j in range(d)) for i in range(m,d)]
    require(all(sum(v*v for v in a)<=6 for a in zip(*C)))
    require(max(sum(abs(v) for v in a) for a in C)<=5)
    require(max(sum(abs(v) for v in a) for a in zip(*C))<=5)
    require(all(C[i][j]==0 for i in range(d) for j in range(i)))
    require(all(sum(C[i][k]*C[k][j] for k in range(d))==int(i==j)
                for i in range(d) for j in range(d)))
    norm_checks+=1

for m in range(1,6):
    qs=(2,3,4,5) if m<=3 else (2,3,4) if m==4 else (2,)
    S=states(m)
    for q in qs:
        universe=frozenset(product(range(q),repeat=m))
        # Independently enumerate every modular source read via all donor coefficients.
        for b in range(m+1):
            for c in range(b+2):
                G=gen(m,c,b)
                obs=fresh_image(m,c,b,q)
                require(obs==span_of(m,q,G))
                kernel_checks+=1
        actual_suffix={}
        for b,c in S:
            suffix={x[b:] for x in all_reads(m,c,q)}
            actual_suffix[b,c]=frozenset(x for x in universe if x[b:] in suffix)
            if c==b+1 and b<m:
                div=gcd(q,2**(m-b))
                predicted=frozenset(x for x in universe if
                    sum(2**i*v for i,v in enumerate(x[b:]))%div==0)
            else:
                predicted=universe
            require(actual_suffix[b,c]==predicted)
            flat_checks+=1
        # Exhaust all state sublists containing endpoints; repeated states change no sum.
        for flags in range(1<<(len(S)-2)):
            nodes=[S[0]]+[s for j,s in enumerate(S[1:-1]) if flags>>j&1]+[S[-1]]
            G=[g for (b0,c0),(b1,c1) in zip(nodes,nodes[1:]) for g in gen(m,c0,b1)]
            E=span_of(m,q,G)
            Q=universe.intersection(*(actual_suffix[s] for s in nodes))
            require(E==Q)
            J={b for b,c in nodes if c==b+1 and b<m}
            exp=1
            for b in J:
                exp*=gcd(q,2**(m-b))
            require(len(E)*exp==q**m)
            Z=span_of(m,q,[g for b,c in nodes for g in gen(m,c,b)])
            Ws={b for b,c in nodes if 1<=b==c<=m}
            require(Z==span_of(m,q,[axis(m,j,2**(m-j+1)) for j in Ws]))
            L=span_of(m,q,[axis(m,j,2**(m-j+1)) for j in range(1,m+1)])
            require(Z<=L<=E)
            partition_checks+=1
        for i,j in zip(S,S[1:]):
            b,c=i; B,C=j
            require(fresh_image(m,c,B,q) in (fresh_image(m,c,b,q), fresh_image(m,C,B,q)))
            kernel_checks+=1
        all_reads.cache_clear(); fresh_image.cache_clear(); span.cache_clear()

# Fixed omega cancels in normalized s/omega. Phase boundaries occur at
# fractional parts of 2M(s-1/4) and 2M(s-1/4)+1/2.
def floor(x):
    return x.numerator//x.denominator

def frac(x):
    return x-floor(x)

def counts(M,s,alpha):
    x=2*M*(s-F(1,4))-alpha
    return min(M-1,max(0,floor(x+F(1,2)))),min(M,max(0,floor(x)+1))

def manual_counts(M,s,alpha):
    ts=[F(1,4)+F(j+alpha,2*M) for j in range(M)]
    return sum(t-F(1,4*M)<=s for t in ts[1:]),sum(t<=s for t in ts)

def cells(M,D):
    points={F(0),F(1)}
    for s in D:
        a=2*M*(s-F(1,4))
        points.update((frac(a),frac(a+F(1,2))))
    points=sorted(points)
    return [(u,v) for u,v in zip(points,points[1:]) if u<v]

def phase(M,D):
    global phase_checks
    m=M-1
    ga=F(0); full=F(0); cap2={h:F(0) for h in (1,2,7,19)}
    delta=max(v-u for u,v in zip(D,D[1:]))
    for u,v in cells(M,D):
        alpha=(u+v)/2
        seq=[counts(M,s,alpha) for s in D]
        if M<=8:
            require(seq==[manual_counts(M,s,alpha) for s in D])
        require(seq[0]==(0,0) and seq[-1]==(m,m+1))
        require(all(b<=B and c<=C and c<=B+1 for (b,c),(B,C) in zip(seq,seq[1:])))
        J={b for b,c in seq if c==b+1 and b<m}
        W={b for b,c in seq if 1<=b==c<=m}
        gap=m-len(W)
        cost=sum(m-b for b in J)
        require(cost<=m*(m+1)//2 and cost<=(len(D))*m)
        if delta<F(1,4*M):
            require(gap==0 and cost==m*(m+1)//2)
        ga+=(v-u)*gap
        full+=(v-u)*cost
        for h in cap2:
            e=h*m-sum(min(h,m-b) for b in J)
            z=sum(max(0,h-(m-j+1)) for j in W)
            require(0<=e-z<=h*m)
            if delta<F(1,4*M):
                require(e==z)
            cap2[h]+=(v-u)*(e-z)
        phase_checks+=1
    den=34*(2*M-1)*M # epsilon factored out
    return ga/den,full/den,{h:val/den for h,val in cap2.items()}

for n in (9,27,81,243):
    D=tuple(F(i,n) for i in range(n+1))
    for D in (D,tuple(sorted(set(D)|{F(4,9),F(5,9),F(1,101),F(67,101)}))):
        delta=max(v-u for u,v in zip(D,D[1:]))
        g=F(0); charge=F(0); ds={h:F(0) for h in (1,2,7,19)}
        for k in range(2,12):
            M=2**k
            gg,cc,dd=phase(M,D)
            g+=gg
            charge+=cc
            for h in ds:
                ds[h]+=dd[h]
        require(g<=2*delta/17)
        for h in ds:
            require(ds[h]<=2*h*delta/17)
        if len(D)==n+1:
            require(g>F(1,544*(n+2)))
        require(charge>0)
        # Independent exact coarse/fine estimates for full finite-mesh charge.
        # Charge of an omitted population is bounded by nodes * m/N.
        tail=F(1,2**11)
        k_resolved=[k for k in range(2,12) if delta<F(1,4*2**k)]
        full_type=lambda M:F(M-1,68*(2*M-1))
        require(charge>=sum((full_type(2**k) for k in k_resolved),F(0)))
        cutoff=max(2,len(D).bit_length()-1)
        upper=sum((full_type(2**k) for k in range(2,cutoff+1)),F(0))
        upper+=F(len(D),68*2**cutoff)
        require(charge+F(len(D),68)*tail<=upper)
        # The unknown remaining generic/cap gaps can be bounded directly by rank.
        require(g+tail/68<=2*delta/17)
        for h in ds:
            require(ds[h]+h*tail/68<=2*h*delta/17)
        depth_controls+=1

for r in range(2,51):
    h=2**r
    # Use closed sum of min(h,j); for k>r, sum=h*m-h(h-1)/2.
    val=F(0)
    for k in range(2,r+11):
        M=2**k; m=M-1
        l=min(h,m)
        s=l*(l+1)//2+(m-l)*h
        w=F(s,34*M*(2*M-1))
        if k<=r:
            require(w==F(1,136)-F(1,136*(2*M-1)))
        val+=w
    tail=F(h,68*2**(r+10))
    ideal=F(r-1,136)
    require(ideal-F(1,272)<=val<=ideal+F(1,68))
    require(val+tail<=ideal+F(1,68))
    depth_controls+=1
print("norm_involution=%d modular_kernel_controls=%d flat_suffix_controls=%d" %
      (norm_checks,kernel_checks,flat_checks))
print("event_sublist_controls=%d rational_phase_cells=%d charge_depth_controls=%d" %
      (partition_checks,phase_checks,depth_controls))
print("PASS: exact abstract controls; no native valuation or Lean run")
