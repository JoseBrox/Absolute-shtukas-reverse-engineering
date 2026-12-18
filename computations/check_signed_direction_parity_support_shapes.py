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

m=S.Rational(3,128)
def loss(gam):
    return 4*m+(12-32*m)**2/(4*(15/gam-16-64*m))

# Path: exact phase gauge and word/site/source dual, denominator 25.
G=((0,1),(0,2),(1,3)); O,orb,A,NS=setup(G)
N=S.Matrix.hstack(*NS)
d=[len(orb[o]) for o in O]; D=S.diag(*d)
r=S.Matrix([S.Rational(sum(w[i] for w in orb[o]),d[j]) for j,o in enumerate(O) for i in [o[0]]])
g=N*(N.T*D*N).inv()*N.T*D*r
assert N.T*D*(r-g)==S.zeros(N.cols,1)
assert max(abs(a) for a in g)==S.Rational(6,5)
C=S.Matrix([[int(w in orb[o]) for o in O] for w in W]+[[len(orb[o])*int(o[0]==i) for o in O] for i in range(4)])
b=S.Matrix([S.Rational(1,32)]*16+[S.Rational(3,128)]*4)
u=S.Matrix([12]+[0]*14+[12]+[12,12,16,16])/25
v=S.Matrix([0,24,-24,0,12,0,0,-12,12,0,0,-12])/25
dom=C.T*u+A.T*v
assert all(u0>=0 for u0 in u)
assert all(dom[j]>=d[j]*g[j]**2 for j in range(len(O)))
path_gamma=(b.T*u)[0]/4
assert path_gamma==S.Rational(33,1600) and loss(path_gamma)==S.Rational(48,347)

# Star: layer rays from nonempty indicator profiles at the center.
# For each ray the minimal active leaf plus/minus stock realizes
# x_i(++)-x_i(--)=c_{s+2}-c_s. Neutral rows never raise the phase.
u=S.Matrix([3]+[0]*14+[3]+[8,0,0,0])/5
for k in range(1,32):
    c=[int(k>>h&1) for h in range(5)]
    def row(i,w):
        if i==0: return c[w.count(1)]
        s=sum(w[j]==1 for j in range(1,4) if j!=i)
        delta=c[s+2]-c[s]
        if w[0]==w[i]==1: return max(delta,0)
        if w[0]==w[i]==-1: return max(-delta,0)
        return 0
    M_i=[sum(row(i,w) for w in W) for i in range(4)]
    mass=sum(M_i);phase=sum(row(i,w)*w[i] for i,w in product(range(4),W))
    n=S.Matrix([sum(row(i,w) for i in range(4)) for w in W]+M_i)
    assert (u.T*n)[0]>=S.Rational(phase*phase,mass)
star_gamma=(b.T*u)[0]/4
assert star_gamma==S.Rational(3,160) and loss(star_gamma)==S.Rational(42,313)
def logbox(k,n=32):
    x=S.Rational(k-1,k+1);z=2*sum(x**(2*j+1)/(2*j+1) for j in range(n))
    return z,z+2*x**(2*n+1)/((2*n+1)*(1-x*x))
l2,h2=logbox(2);l3,h3=logbox(3)
p=1-S.Rational(3,8)*h3/l2
for cap in (loss(path_gamma),loss(star_gamma)):
    assert 2*p*(5*p-2)-cap*p*p>S.Rational(11,100000)
    assert 20*p-4-2*cap*p>0
print("path phase bound",path_gamma,"loss cap",loss(path_gamma))
print("star phase bound",star_gamma,"loss cap",loss(star_gamma))
print("signed-direction parity support: only triangle may have three edges")

