"""Verify two explicit T/8 classes against global and local lifting equations."""
from itertools import product
from check_fine_four import (PLACES, allowed_parameter, dyadic_unit, matrix,
                             qkummer, sym4)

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

LAM, MU = 1290, 25585
CERTIFICATES = (
    ((119,1), (64715,1,540), LAM, 16, (2,4,0,4,3)),
    ((MU,LAM),(5831,-46440,216), MU, 2, (2,3,2,2,2)),
)


def valuation(n, p):
    v = 0
    while n % p == 0:
        v += 1
        n //= p
    return v, n


def hilbert(a, b, p):
    if p == 'real':
        return int(a < 0 and b < 0)
    v, x = valuation(a, p)
    w, y = valuation(b, p)
    if p == 2:
        return (((x-1)//2)*((y-1)//2) + v*((y*y-1)//8) + w*((x*x-1)//8)) % 2
    return (v*w*((p-1)//2) + v*int(pow(y % p,(p-1)//2,p) != 1)
            + w*int(pow(x % p,(p-1)//2,p) != 1)) % 2


def obstruction(extreme, quartic, w, p):
    h = lambda a, b: hilbert(a,b,p)
    a,b = extreme
    _,z,_ = quartic
    x,y = h(LAM,a), h(MU,b)
    u,v = h(MU,z), h(LAM,z)
    return ((u+h(MU,w))%2, (x+u+h(-1,w))%2, (x+y+h(LAM,w))%2, (y+v)%2, v)


def value(kum, change, extreme, quartic, w):
    s = sym4(change,8)
    return [(s[i][0]*kum(extreme[0])+s[i][4]*kum(extreme[1])
             +2*sum(s[i][2*j]*kum(d) for j,d in enumerate(quartic))
             +4*s[i][1]*kum(w))%8 for i in range(5)]


def check():
    # theta_3(t)=1+2t+2t^4+..., theta_2(t)=2t^(1/4)(1+t^2+t^6+...).
    # For every t of valuation 1, all terms suppressed here are zero mod 32.
    for t in range(2,32,4):
        numerator=pow(1+t*t,4,32)
        denominator=pow(1+2*t+2*t**4,4,32)
        assert numerator==denominator
    assert (3*pow(215,-1,32)-5**5)%32==0
    for extreme,quartic,w,m,dyadic in CERTIFICATES:
        assert all(obstruction(extreme,quartic,w,p)==(0,)*5 for p in (2,*PLACES,'real'))
        assert all(x>0 for x in (*extreme,w))
        tame_count,dyadic_count = 0,0
        for p,(cusp,B) in PLACES.items():
            for s,fu,iu in product((1,-1),(1,3,5,7),(1,3,5,7)):
                t = s*cusp/16
                if not allowed_parameter(p,t,B):continue
                rhs=[]
                for j,u in enumerate((fu,iu)):
                    val=value(lambda d:u*qkummer(d,p,t)[j], B, extreme, quartic, w)
                    rhs.extend(m*x for x in val)
                assert solvable(matrix(p),rhs,8*m)
                tame_count+=1
        for g,a,b in product(range(1,16,2),range(8),range(8)):
            if a%2 != int(g%8 in (3,5)):continue
            def kum(d):
                s,v,h=dyadic_unit(d)
                return s*((g-1)//2)+v*a+h*b
            vals=value(kum,(0,1,1,0),extreme,quartic,w)
            act=sym4((g,2*(a+5*b),0,1),16)
            assert all((g*sum(x*y for x,y in zip(row,dyadic))-dyadic[i]-2*vals[i])%16==0
                       for i,row in enumerate(act))
            dyadic_count+=1
        assert (tame_count,dyadic_count)==(112,256)
        print(f'{extreme}: zero global obstruction, {tame_count} tame and {dyadic_count} dyadic checks.')


if __name__=='__main__':
    check()
