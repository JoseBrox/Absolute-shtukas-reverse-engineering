"""Integral tame cocycle lifts with prescribed residual and global pure fourth powers."""
from fractions import Fraction, Fraction as Q
from math import comb

LAMBDA, MU = 1290, 25585

def sym4(g, mod):
    a,b,c,d = g
    return [[sum(comb(4-j,s)*comb(j,t)*a**(4-j-s)*c**s*b**(j-t)*d**t
                 for s in range(5-j) for t in range(j+1) if s+t==i) % mod
             for j in range(5)] for i in range(5)]



def punit(a,p):
    a=Fraction(a)
    def split(t):
        k=0
        while t%p==0:
            t//=p
            k+=1
        return k,t
    k,n=split(a.numerator)
    l,d=split(a.denominator)
    return (k-l,n*pow(d,-1,p)%p)


def local_char(u,p,t):
    vu,eu = punit(u,p); vt,et=punit(t,p)
    assert vt==1
    return int(pow((eu*pow(et,-vu,p)) % p,(p-1)//2,p)!=1),vu%2


def pack(values):
    return sum((n&1)<<i for i,n in enumerate(values))

def global_to_tate(v,p,t,base):
    # base=(a,b,c,d) has Tate e,f in global columns modulo two.
    # A and B transform by evaluating dual global functionals on Tate monomials.
    s=sym4(base,2)
    a=[];b=[]
    for coeff in v:
        f,i=local_char(coeff,p,t)
        a.append(f);b.append(i)
    return pack([sum(s[i][j]*a[i] for i in range(5)) for j in range(5)]
                + [sum(s[i][j]*b[i] for i in range(5)) for j in range(5)])



def integral_relation(p):
    """Clear the odd denominator p^4 in the exact relation (Frobenius first)."""
    def inertia(power, row, col):
        return comb(row,col)*(-2*power)**(row-col) if row >= col else 0
    return [
        [p**4*(int(i==j)-inertia(p,i,j)) for j in range(5)]
        + [int(i==j)*p**i-p**4*sum(inertia(a,i,j) for a in range(p))
           for j in range(5)]
        for i in range(5)
    ]



LAM=Fraction(96,215)
# Entries are the Legendre cusp and Tate-to-marked basis inverse.
PLACES={3:(LAM,(0,1,1,0)),5:(1/LAM,(0,1,1,-1)),
        7:(1-LAM,(1,0,0,1)),17:(1-LAM,(1,0,0,1)),43:(1/LAM,(0,1,1,-1))}

def allowed_parameter(p,t,B):
    la,mu=1290,25585
    a,b,c,d=B                               # change from marked to Tate
    # Tate diagonal Frobenius, expressed in the global basis, modulo scalar splitting twist.
    det=a*d-b*c
    G=tuple(x//det*((p-1)//2)%2 for x in (a*d,b*d,-a*c,-b*c))
    s,y,x=[local_char(u,p,t)[0] for u in (-1,mu,la)]
    return G[1]==y and G[2]==x and G[0]^G[3]==s



def inputs():
    rows=[]
    for j in range(5):
        e = [int(i == j) for i in range(5)]
        d1 = MU**e[0] * (-1)**e[1] * LAMBDA**e[2]
        d3 = MU**e[2] * (-1)**e[3] * LAMBDA**e[4]
        a = LAMBDA**(e[1] ^ e[2])
        b = MU**(e[2] ^ e[3])
        c = (-LAMBDA * MU)**(e[1] ^ e[3])
        rows.append((d1,d3,a,b,c))
    rows.extend([(1,-1190,1,10,-119),(-34,1,15,10,-51),
                 (1,-714,1,1,-714),(-510,1,15,1,-34)])
    return rows

def b_inverse(mat):
    a,b,c,d=mat
    return (d,-b,-c,a)


def order2(x):
    def v(n):return (n&-n).bit_length()-1
    return v(x.numerator)-v(x.denominator)

def solutions(matrix,targets):
    """Minimum-valuation Gaussian elimination, preserving Z_(2) solutions."""
    n=len(matrix[0]); nout=len(targets)
    M=[[Q(v) for v in z]+[Q(b[i]) for b in targets] for i,z in enumerate(matrix)]
    perm=list(range(n)); piv=0
    while piv<len(M):
        ps=[(order2(x),i,j) for i in range(piv,len(M))
            for j,x in enumerate(M[i][:n]) if j>=piv and x]
        if not ps:break
        v,i,j=min(ps)
        M[piv],M[i]=M[i],M[piv]
        perm[piv],perm[j]=perm[j],perm[piv]
        for row in M:row[piv],row[j]=row[j],row[piv]
        assert all(not x or order2(x)>=v for x in M[piv][n:])
        diag=M[piv][piv]
        M[piv]=[x/diag for x in M[piv]]
        for k,r in enumerate(M):
            if k!=piv and r[piv]:
                c=r[piv]
                M[k]=[x-c*y for x,y in zip(r,M[piv])]
        piv+=1
    assert all(not any(r) for r in M[piv:])
    for c,t in enumerate(targets):
        X=[Q(0)]*n
        for i in range(piv):X[perm[i]]=M[i][n+c]
        assert all(x.denominator%2 for x in X)
        assert all(sum(a*x for a,x in zip(r,X))==b for r,b in zip(matrix,t))
        yield X


def problem(p,cusp,B,sign):
    """Unknowns are F[0:5], I[0:5] and one slack for each congruence."""
    matrix = [row + [0]*16 for row in integral_relation(p)]
    targets = [[0]*5 for _ in inputs()]
    t=sign*cusp/16
    residuals=[global_to_tate([1,d1,1,d3,1],p,t,b_inverse(B)) for d1,d3,*_ in inputs()]
    for i in range(10):
        matrix.append([int(i==j) for j in range(10)]+[-2*int(i==j) for j in range(16)])
        for b,r in zip(targets,residuals):
            b.append((r>>i)&1)
    vectors=((B[0],B[2]),(B[1],B[3]),(B[0]+B[1],B[2]+B[3]))
    for g in range(2):
        for j,(x,y) in enumerate(vectors):
            fourth=[comb(4,i)*x**(4-i)*y**i for i in range(5)]
            row=([0]*5+fourth) if g else (fourth+[0]*5)
            matrix.append(row+[-8*int(k==10+3*g+j) for k in range(16)])
            for b,d in zip(targets,inputs()):
                b.append(4*local_char(d[2+j],p,t)[g])
    return matrix,targets

def main():
    count=0
    for p,(cusp,B) in PLACES.items():
        signs=[s for s in (1,-1) if allowed_parameter(p,s*cusp/16,B)]
        assert signs==([1,-1] if p in (5,17) else [1])
        for s in signs:
            M,targets=problem(p,cusp,B,s)
            xs=list(solutions(M,targets))
            assert len(xs)==9
            count+=len(xs)
            for x in xs:
                assert all(sum(Q(a)*b for a,b in zip(row,x))==0 for row in integral_relation(p))
            print('p',p,'Tate-parameter sign',s,'exact integral solutions',len(xs))
    assert count==63

if __name__=='__main__':
    main()
