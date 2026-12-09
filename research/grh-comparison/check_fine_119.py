"""Independent tame computation of the strict precision of A185's 119 root.
Conventions of A185/check_fine_four.py; exact mod powers of 2."""
from fractions import Fraction as Q
from itertools import product
from math import comb
from collections import Counter
LAM=Q(96,215)
PLACES={3:(LAM,(0,1,1,0)),5:(1/LAM,(0,1,1,-1)),7:(1-LAM,(1,0,0,1)),17:(1-LAM,(1,0,0,1)),43:(1/LAM,(0,1,1,-1))}

def sym4(g, mod):
    a,b,c,d=g
    return [[sum(comb(4-j,s)*comb(j,t)*a**(4-j-s)*c**s*b**(j-t)*d**t for s in range(5-j) for t in range(j+1) if s+t==i)%mod for j in range(5)] for i in range(5)]
def punit(a,p):
    a=Q(a)
    def split(t):
        k=0
        while t%p==0:t//=p;k+=1
        return k,t
    k,n=split(a.numerator); l,d=split(a.denominator)
    return k-l,n*pow(d,-1,p)%p

def qkummer(a,p,t):
    v,u=punit(a,p);vt,ut=punit(t,p);assert vt==1
    g=next(g for g in range(2,p) if len({pow(g,k,p) for k in range(p-1)})==p-1)
    return next(k for k in range(p-1) if pow(g,k,p)==u*pow(ut,-v,p)%p),v

def allowed_parameter(p,t,B):
    a,b,c,d=B;det=a*d-b*c
    G=tuple(x//det*((p-1)//2)%2 for x in (a*d,b*d,-a*c,-b*c))
    s,y,x=[qkummer(u,p,t)[0]%2 for u in (-1,25585,1290)]
    return G[1]==y and G[2]==x and G[0]^G[3]==s

def matrix(p):
    return [[int(i==j)*(p**(5-j)-1) for j in range(5)] for i in range(5)]+[[(comb(j,i)*2**(j-i) if i<=j else 0)-int(i==j) for j in range(5)] for i in range(5)]

def solvable(A,b,n):
    rows=[[x%n for x in row+[r]] for row,r in zip(A,b)]
    while rows and len(rows[0])>1:
        cand=[(x&-x,i,j) for i,row in enumerate(rows) for j,x in enumerate(row[:-1]) if x]
        if not cand:break
        d,i,j=min(cand);rows[0],rows[i]=rows[i],rows[0]
        for row in rows:row[0],row[j]=row[j],row[0]
        if rows[0][-1]%d:return False
        fac=pow(rows[0][0]//d,-1,n//d);pivot=[x*fac%n for x in rows[0]]
        rows=[[(v-row[0]//d*w)%n for v,w in zip(row[1:],pivot[1:])] for row in rows[1:]]
    return not any(row[-1] for row in rows)

def value(kum,B):
    s=sym4(B,8)
    return [(s[i][0]*kum(119)+2*sum(s[i][2*j]*kum(d) for j,d in enumerate((64715,1,540)))+4*s[i][1]*kum(1290))%8 for i in range(5)]

if __name__=='__main__':
    for p,(cusp,B) in PLACES.items():
        cnt=Counter()
        for sign,fu,iu in product((1,-1),(1,3,5,7),(1,3,5,7)):
            t=sign*cusp/16
            if not allowed_parameter(p,t,B):continue
            v=[]
            for i,k in enumerate((fu,iu)):
                v+=value(lambda d:k*qkummer(d,p,t)[i],B)
            successes=tuple(m for m in (1,2,4,8,16) if solvable(matrix(p),[m*x for x in v],8*m))
            assert successes and successes[-1]==16
            cnt[min(successes)]+=1
        print(p,dict(cnt))
