"""Check the explicit order-sixteen strict class by direct substitution."""
from itertools import product
from check_fine_four import PLACES, matrix, qkummer, sym4, unit_log
from check_simultaneous_fine import solvable

D=(25585,20640)
Z0=-5**3*17**2*43**7
Z4=2*3**7*5**4
Y2=3**2*7**2
TRIVIALIZERS={2:(2,7,0,8,0),3:(2,15,8,8,0),5:(2,1,4,6,3),
              7:(12,1,8,8,10),17:(0,5,0,0,0),43:(10,9,4,6,7)}
QCOORDS={2:((1,1,0,1),(1,0,0,1)),3:((1,1),(0,1)),5:((0,0),(1,0)),
         7:((1,0),(1,1)),17:((1,0),(1,0)),43:((0,0),(0,0))}


def local_root(p,d,rule):
    roots=[r for r in range(p) if (r*r-d)%p==0]
    for k in range(1,10):
        roots=[r+j*p**k for r in roots for j in range(p) if ((r+j*p**k)**2-d)%p**(k+1)==0]
    return next(r for r in roots if rule(r))


def dyadic_kummer(d,g):
    v=0
    while d%2==0:
        d//=2;v+=1
    sign,h=next((s,h) for s,h in product(range(2),range(16)) if ((-1)**s*5**h-d)%64==0)
    x,a,b=g
    return sign*((x-1)//2)+v*a+h*b


def dyadic():
    B=(0,1,1,0)
    gens=((-1,0,0),(5,1,0),(1,2,0),(1,0,1))
    mat=[]
    for g,a,b in gens:
        mat.extend([[g*v-int(i==j) for j,v in enumerate(row)]
                    for i,row in enumerate(sym4((g,2*(a+5*b),0,1),32))])
    r=local_root(2,D[0],lambda r:r%4==1)
    h=local_root(2,D[0],lambda r:r%4==3)
    ds=(2*(215+r),215-h)
    assert all(v%128!=0 for v in ds)
    return B,dyadic_kummer,gens,mat,tuple(tuple(dyadic_kummer(d,g)%2 for g in gens) for d in ds)


def tame(p):
    cusp,B=PLACES[p]
    t=cusp/16
    def kum(d,k):return qkummer(d,p,t)[k]
    primitive=next(g for g in range(2,p) if len({pow(g,k,p) for k in range(p-1)})==p-1)
    if p in (5,43):
        n=16*(p-1); ii=4*(p-1); neg=8*(p-1)
        signs=[]
        leading_units=(16*unit_log(-96,p),16*unit_log(384,p)+ii)
        for y,R,d in zip((4,1),leading_units,D):
            assert R%2==0 and kum(d,1)==1
            plus=(16*unit_log(y,p)+R)//2
            minus=8*kum(d,0)-plus
            assert (2*(minus-plus)-neg)%n==0
            frob_sign=((p-1)*R)%n
            assert frob_sign in (0,neg)
            cf=((p-1)*minus if frob_sign==0 else p*plus-minus)%n
            ct=(plus+ii-minus)%n
            assert cf in (0,neg) and ct in (0,neg)
            signs.append((cf//neg,ct//neg))
    else:
        def norm_root(d):
            assert kum(d,0)%2==0 and kum(d,1)==0
            return local_root(p,d,lambda r:r%p==pow(primitive,kum(d,0)//2,p))
        if p==3:
            h=local_root(p,D[0],lambda r:r%p==215%p)
            ds=(2*(215+norm_root(D[0])),215-h)
        else:
            h=local_root(p,1290,lambda r:r%p==(-24)%p)
            ds=(215-4*h,2*(215+norm_root(D[1])))
        assert all(v%p**8!=0 for v in ds)
        signs=[tuple(kum(d,g)%2 for g in (0,1)) for d in ds]
    return B,kum,(0,1),matrix(p),tuple(signs)


def evaluate(p):
    B,kum,gens,mat,signs=dyadic() if p==2 else tame(p)
    assert signs==QCOORDS[p]
    S=sym4(B,16);rhs=[]
    for k,g in enumerate(gens):
        for i in range(5):
            f=(S[i][0]*kum(D[0],g)+S[i][4]*kum(D[1],g)
               +8*(S[i][1]+S[i][2])*signs[0][k]+8*(S[i][2]+S[i][3])*signs[1][k]
               +2*(S[i][0]*kum(Z0,g)+S[i][4]*kum(Z4,g))
               +4*S[i][2]*kum(Y2,g)+8*(S[i][1]+S[i][3])*kum(6,g))
            rhs.append(2*f%32)
    return mat,rhs


if __name__=='__main__':
    assert 215**2-16*1290==D[0] and 215**2-D[0]==D[1]
    for p in (2,3,5,7,17,43):
        A,b=evaluate(p)
        assert [sum(x*y for x,y in zip(row,TRIVIALIZERS[p]))%32 for row in A]==b
        assert solvable(A,b,32)
        print(p,'quadratic correction bits',QCOORDS[p],'; strict norm verified.')
