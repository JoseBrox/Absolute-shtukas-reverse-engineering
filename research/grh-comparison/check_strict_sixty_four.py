"""Finite local coboundary certificates for the strict class 16 alpha at modulus 64."""
from fractions import Fraction
from itertools import product
from math import comb
from check_tame8 import punit, sym4

LAM=Fraction(96,215)
# Entries are the Legendre cusp and Tate-to-marked basis inverse.
PLACES={3:(LAM,(0,1,1,0)),5:(1/LAM,(0,1,1,-1)),
        7:(1-LAM,(1,0,0,1)),17:(1-LAM,(1,0,0,1)),43:(1/LAM,(0,1,1,-1))}
WITNESSES={3:(0,32,16,48,24),5:(48,32,16,16,48),7:(8,8,0,0,0),
           17:(9,8,0,0,8),43:(0,0,0,32,8)}


def unit_log(x,p):
    g=next(g for g in range(2,p) if len({pow(g,k,p) for k in range(p-1)})==p-1)
    return next(k for k in range(p-1) if pow(g,k,p)==x%p)


def qkummer(d,p,t):
    v,u=punit(d,p)
    vt,ut=punit(t,p)
    assert vt==1
    return unit_log(u*pow(ut,-v,p)%p,p),v


def matrix(p):
    rows=[[int(i==j)*(p**(5-j)-1) for j in range(5)] for i in range(5)]
    return rows+[[(comb(j,i)*2**(j-i) if i<=j else 0)-int(i==j)
                  for j in range(5)] for i in range(5)]


def local(p,cusp,change,sign,fu,iu):
    coeff=sym4(change,4)
    k=[qkummer(d,p,sign*cusp/16) for d in (119,5,15)]
    return [16*x*((k[0][j]+2*k[1][j])*coeff[i][0]+2*k[2][j]*coeff[i][2])%64
            for j,x in enumerate((fu,iu)) for i in range(5)]


def solvable(matrix,rhs,n):
    rows=[[x%n for x in row+[r]] for row,r in zip(matrix,rhs)]
    while rows and len(rows[0])>1:
        cand=[(x&-x,i,j) for i,row in enumerate(rows) for j,x in enumerate(row[:-1]) if x]
        if not cand:break
        d,i,j=min(cand)
        rows[0],rows[i]=rows[i],rows[0]
        for row in rows:row[0],row[j]=row[j],row[0]
        if rows[0][-1]%d:return False
        fac=pow(rows[0][0]//d,-1,n//d)
        pivot=[x*fac%n for x in rows[0]]
        rows=[[(v-row[0]//d*w)%n for v,w in zip(row[1:],pivot[1:])] for row in rows[1:]]
    return not any(row[-1] for row in rows)


if __name__=="__main__":
    for p,(cusp,B) in PLACES.items():
        mat=matrix(p);v=WITNESSES[p]
        assert [sum(a*b for a,b in zip(row,v))%64 for row in mat]==local(p,cusp,B,1,1,1)
        for t,f,i in product((1,-1),repeat=3):
            assert solvable(mat,local(p,cusp,B,t,f,i),64)
    assert pow(215%17,8,17)==16 and 119%16==(-25)%16 and 15%8==(-1)%8
    print("Five literal tame trivializers checked; all forty sign variants solved.")

# A second independently specified global class, now in T/8.
Z_UNITS=(4814740,-49,-249615)
W_UNITS=(-2,714,-7,1290,1)


def marked_value(kum,change):
    """Primal gamma in the Tate basis, in terms of normalized local Kummer values."""
    S=sym4(change,8)
    return [(S[i][0]*kum(119)+2*sum(S[i][2*j]*kum(d) for j,d in enumerate(Z_UNITS))
             +4*sum(S[i][j]*kum(d) for j,d in enumerate(W_UNITS)))%8 for i in range(5)]


def allowed_parameter(p,t,B):
    from check_tame8 import local_char
    la,mu=1290,25585
    a,b,c,d=B                               # change from marked to Tate
    # Tate diagonal Frobenius, expressed in the global basis, modulo scalar splitting twist.
    det=a*d-b*c
    G=tuple(x//det*((p-1)//2)%2 for x in (a*d,b*d,-a*c,-b*c))
    s,y,x=[local_char(u,p,t)[0] for u in (-1,mu,la)]
    return G[1]==y and G[2]==x and G[0]^G[3]==s


def check_odd_128():
    for p,(cusp,B) in PLACES.items():
        signs=[s for s in (1,-1) if allowed_parameter(p,s*cusp/16,B)]
        assert signs==([1,-1] if p in (5,17) else [1])
        for s in signs:
            kums={d:qkummer(d,p,s*cusp/16) for d in (119,*Z_UNITS,*W_UNITS)}
            for fu,iu in product((1,3,5,7),repeat=2):
                rhs=[]
                for idx,u in enumerate((fu,iu)):
                    rhs.extend(16*x for x in marked_value(lambda d:u*kums[d][idx],B))
                assert solvable(matrix(p),rhs,128)


def dyadic_unit(d):
    v=0
    while d%2==0:d//=2;v+=1
    s,b=next((s,b) for s,b in product(range(2),range(8)) if ((-1)**s*5**b-d)%32==0)
    return s,v,b


def check_two_128():
    B=(0,1,1,0);w=(0,4,2,4,5)
    units={d:dyadic_unit(d) for d in (119,*Z_UNITS,*W_UNITS)}
    checks=0
    for g,a,b in product(range(1,16,2),range(8),range(8)):
        if a%2!=int(g%8 in (3,5)):continue # action on sqrt(2)
        def kum(d):
            s,v,e=units[d]
            return s*((g-1)//2)+v*a+e*b
        val=marked_value(kum,B)
        for t in range((a+b)%2,8,2):       # shear parity is chi_lambda = chi_2 + chi_5
            m=sym4((g,2*t,0,1),16)
            assert all((g*sum(x*y for x,y in zip(row,w))-w[i]-2*val[i])%16==0
                       for i,row in enumerate(m))
            checks+=1
    assert checks==1024


if __name__=="__main__":
    check_odd_128()
    check_two_128()
    print("Modulus 128: all 112 compatible tame variants and 1,024 dyadic tuples pass.")
