from itertools import product,combinations
import sympy as S
W=list(product((1,-1),repeat=4));E=list(combinations(range(4),2))
def setup(G):
    N=[{i} | {j for j in range(4) if tuple(sorted((i,j))) in G} for i in range(4)]
    orb={}
    def key(i,w):
        h=sum(w[k]==1 for k in N[i])
        ext=tuple(w[k] for k in range(4) if k not in N[i])
        return i,h,ext
    for i,w in product(range(4),W):orb.setdefault(key(i,w),[]).append(w)
    O=list(orb); data=[]
    for i,j in G:
        for w in W:
            if w[i]!=1 or w[j]!=1:continue
            z=tuple(-wk if k in (i,j) else wk for k,wk in enumerate(w))
            r=[0]*len(O)
            for s,w0,sg in [(i,w,1),(j,w,-1),(i,z,-1),(j,z,1)]:
                r[O.index(key(s,w0))]+=sg
            data.append(r)
    A=S.Matrix(data)
    return O,orb,A,A.nullspace()

# Word capacities use row order product((+,-),repeat=4). The only two
# unlabelled four-edge supports are paw and cycle. Certificates are integers
# after multiplying every dual coefficient by 9.
cases=[
    (((0,1),(0,2),(1,2),(2,3)), 4,
     [6]+[0]*14+[6]+[3,3,4,4],
     [0,-6,6,0,0,12,-12,0,0,0,0,0,6,0,0,-6],
     S.Rational(5,256),S.Rational(204,1501)),
    (((0,1),(0,2),(1,3),(2,3)), 3,
     [6]+[0]*14+[6]+[3,3,3,3],
     [0,0,0,0,0,6,-6,0,0,6,-6,0,0,0,0,0],
     S.Rational(7,384),S.Rational(60,451)),
]
for G,expect_norm,w0,a0,exact_gamma,exact_loss in cases:
    O,orb,A,kernel=setup(G)
    k=len(O)
    N=S.Matrix.hstack(*kernel)
    d=[len(orb[o]) for o in O]
    D=S.diag(*d)
    r=S.Matrix([S.Rational(sum(w[i] for w in orb[o]),d[k0]) for k0,o in enumerate(O) for i in [o[0]]])
    # Gauge r by source matching: D(r-g) lies in row(A).
    g=N*(N.T*D*N).inv()*N.T*D*r
    assert N.T*D*(r-g)==S.zeros(N.cols,1)
    assert max(abs(v) for v in g)==S.Rational(expect_norm,3)
    C=S.Matrix([[int(w in orb[o]) for o in O] for w in W]+[[len(orb[o])*int(o[0]==i) for o in O] for i in range(4)])
    b=S.Matrix([S.Rational(1,32)]*16+[S.Rational(3,128)]*4)
    w0=S.Matrix(w0)/9;a0=S.Matrix(a0)/9
    assert all(v>=0 for v in w0)
    dom=C.T*w0+A.T*a0
    for j in range(k):
        assert dom[j]>=d[j]*g[j]**2,(G,j,O[j],dom[j],d[j]*g[j]**2)
    gamma=(b.T*w0)[0]/4
    assert gamma==exact_gamma
    m=S.Rational(3,128)
    loss=4*m+(12-32*m)**2/(4*(15/gamma-16-64*m))
    assert loss==exact_loss
    print(G,"phase cap",gamma,"loss cap",loss)
assert max(c[-1] for c in cases)==S.Rational(204,1501)
def logbox(k,n=32):
    x=S.Rational(k-1,k+1)
    l=2*sum(x**(2*j+1)/(2*j+1) for j in range(n))
    return l,l+2*x**(2*n+1)/((2*n+1)*(1-x*x))
l2,h2=logbox(2);l3,h3=logbox(3)
lo=1-S.Rational(3,8)*h3/l2
F=lambda p:2*p*(5*p-2)-S.Rational(204,1501)*p**2
assert F(lo)>S.Rational(51,100000)
assert 20*lo-4-S.Rational(408,1501)*lo>0
print("three is maximum for signed-direction even-incidence standalone parity; gap > .00051")
