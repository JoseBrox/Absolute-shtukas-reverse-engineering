"""Certified Artin window bounds using only Python rational arithmetic.
Trace data are input enclosures (see README for schema); no L-function zeros used.
"""
from fractions import Fraction as F
from math import factorial, isqrt, ceil
import argparse, json


def iv(x, y=None): return (F(x), F(x if y is None else y))
def add(a,b): return (a[0]+b[0], a[1]+b[1])
def neg(a): return (-a[1],-a[0])
def sub(a,b): return add(a,neg(b))
def mul(a,b):
    z=[x*y for x in a for y in b]; return min(z),max(z)
def sc(a,x): return mul(a,iv(x))
def div(a,b):
    assert b[0]>0
    return mul(a,(1/b[1],1/b[0]))
def ab(a): return max(abs(a[0]),abs(a[1]))
def sq(a):
    return (F(0) if a[0]<=0<=a[1] else min(a[0]**2,a[1]**2),ab(a)**2)
def rd(a,bits):
    q=2**bits; return (F(a[0]*q//1,q),F(-((-a[1]*q)//1),q))


def atan(x,n):
    s=sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(n))
    t=s+(-1)**n*x**(2*n+1)/(2*n+1)
    return min(s,t),max(s,t)


def pi_interval(bits):
    n=bits+4
    return rd(sub(sc(atan(F(1,5),n),16),sc(atan(F(1,239),n),4)),bits)


def log_unit(x,bits):
    assert 1<=x<=2
    z=(x-1)/(x+1); n=bits+4
    s=2*sum(z**(2*k+1)/(2*k+1) for k in range(n))
    return s,s+2*z**(2*n+1)/((2*n+1)*(1-z*z))


def log_iv(x,bits):
    x=F(x); assert x>0
    k=0
    while x<1: x*=2; k-=1
    while x>2: x/=2; k+=1
    return rd(add(log_unit(x,bits),sc(log_unit(F(2),bits),k)),bits)


def sqrt_iv(x,bits):
    q=2**bits; n=isqrt((F(x)*q*q)//1)
    return F(n,q),F(n+1,q)


def trig(a,bits):
    """Cosine and sine on an interval, using Taylor remainder + Lipschitz."""
    x=(a[0]+a[1])/2; rad=(a[1]-a[0])/2
    # Reduce the center by an integral multiple of an enclosed 2*pi.
    p=pi_interval(bits+8); pm=(p[0]+p[1])/2
    k=round(x/(2*pm)); x-=2*k*pm; rad+=abs(k)*(p[1]-p[0])
    re=F(1); im=F(0); t=F(1); n=0
    while True:
        n+=1; t=t*x/n
        if abs(t)<=F(1,2**(bits+4)):
            err=abs(t)+rad; break
        j=n%4
        if j==0: re+=t
        elif j==1: im+=t
        elif j==2: re-=t
        else: im-=t
    return tuple(rd((max(F(-1),v-err),min(F(1),v+err)),bits) for v in (re,im))


def exp_bound(x):
    # e^x <= 2^ceil(2*x) for x>=0.
    return F(2**ceil(2*abs(x)))


def primes(n):
    a=bytearray(b'\x01')*(n+1)
    if n>=0: a[0]=0
    if n>=1: a[1]=0
    for p in range(2,isqrt(n)+1):
        if a[p]: a[p*p:n+1:p]=bytes((n-p*p)//p+1)
    return [p for p in range(2,n+1) if a[p]]


class Window:
    def __init__(self,data,bits=40,terms=64,gamma_n=512):
        self.L=F(data['L']); assert self.L>0
        self.dp=int(data['d_plus']); self.dm=int(data['d_minus']); self.b=int(data['trivial'])
        self.d=self.dp+self.dm; assert self.d>0 and min(self.dp,self.dm,self.b)>=0 and self.b<=self.dp
        self.bits=bits; self.terms=terms; assert terms>=1 and gamma_n>=1
        self.pi=pi_interval(bits)
        H=F(0); err=F(0)
        for k in range(1,gamma_n+1):
            v=rd(iv(F(1,k)),bits); H+=v[0]; err+=v[1]-v[0]
        # 0 < H_n - log(n) - gamma < 1/n.
        gam=sub((H-F(1,gamma_n),H+err),log_iv(gamma_n,bits))
        logpi=(log_iv(self.pi[0],bits)[0],log_iv(self.pi[1],bits)[1])
        self.const=add(log_iv(data['conductor'],bits),
            add(sc(add(add(gam,logpi),sc(log_iv(2,bits),3)),-self.d),sc(self.pi,F(self.dm-self.dp,2))))
        traces={}
        for p,j,rl,rh,il,ih in data['traces']:
            p,j=int(p),int(j); assert (p,j) not in traces
            traces[p,j]=(iv(rl,rh),iv(il,ih))
            assert traces[p,j][0][0]<=traces[p,j][0][1] and traces[p,j][1][0]<=traces[p,j][1][1]
        self.pr=[]
        # e^L <= 2^ceil(2L). Practical only for moderate L.
        limit=int(exp_bound(self.L))
        for p in primes(limit):
            lp=log_iv(p,bits); j=1; z=p
            while z<=limit:
                shift=sc(lp,j)
                if shift[0]>self.L: break
                if shift[1]>=self.L: raise ValueError('Unresolved prime cutoff: increase bits')
                if (p,j) not in traces: raise ValueError(f'Missing trace for {p}^{j}')
                self.pr.append((shift,div(sc(lp,2),sqrt_iv(z,bits)),*traces[p,j]))
                j+=1; z*=p
        self.prime_abs=sum(coef[1]*(ab(re)+ab(im)) for _,coef,re,im in self.pr)

    def gamma_diff(self,a,lo,hi):
        z=sq(iv(lo/2,hi/2)); low=high=F(0)
        for n in range(self.terms):
            x=n+a
            low+=rd(iv(z[0]/(x*(x*x+z[0]))),self.bits)[0]
            high+=rd(iv(z[1]/(x*(x*x+z[1]))),self.bits)[1]
        N=self.terms; high+=z[1]*(F(1,N**3)+F(1,2*N*N))
        return low,high

    def gamma_symbol(self,lo,hi):
        s=self.const
        for a,k in ((F(1,4),self.dp),(F(3,4),self.dm)):
            if k: s=add(s,sc(self.gamma_diff(a,lo,hi),k))
        return s

    def symbol(self,lo,hi):
        s=self.gamma_symbol(lo,hi)
        for shift,coef,re,im in self.pr:
            cs,sn=trig(mul(iv(lo,hi),shift),self.bits)
            s=sub(s,mul(coef,add(mul(re,cs),mul(im,sn))))
        return rd(s,self.bits)

    def tail_lower(self,Y):
        return self.gamma_symbol(Y,Y)[0]-self.prime_abs

    def lower(self,beta,Y,cells,m,target):
        beta,Y,target=map(F,(beta,Y,target)); assert Y>0 and cells>0 and m>0
        if self.tail_lower(Y)<beta:
            return False, 'Tail not certified; increase Y or digamma terms'
        moments=[F(0)]*(2*m-1); step=2*Y/cells
        for k in range(cells):
            lo=-Y+k*step; hi=lo+step
            w=rd(iv(max(F(0),beta-self.symbol(lo,hi)[0])),self.bits)[1]
            if w:
                for j in range(2*m-1): moments[j]+=w*(hi**(j+1)-lo**(j+1))/(j+1)
        moments=[v/(2*self.pi[0]) for v in moments]
        # Replace the positive band kernel by a polynomial rank-m kernel.
        eps=(Y*self.L/2)**m/factorial(m)
        E=moments[0]*self.L*eps*(2+eps)
        Pmax=exp_bound(self.L/4); pe=Pmax*(self.L/4)**m/factorial(m)
        E+=2*self.b*self.L*pe*(2*Pmax+pe)
        if beta<=target+E: return False,'Approximation error exceeds plateau margin'
        G=gram(self.L,m)
        W=[[F(0) for _ in range(m)] for _ in range(m)]
        Wi=[[F(0) for _ in range(m)] for _ in range(m)]
        for i in range(m):
            for j in range(m):
                v=(self.L/2)**(i+j)*moments[i+j]/(factorial(i)*factorial(j))
                phase=(j-i)%4
                if phase%2: Wi[i][j]=v if phase==1 else -v
                else: W[i][j]=v if phase==0 else -v
                if self.b:
                    W[i][j]-=self.b*((-1)**i+(-1)**j)*(self.L/4)**(i+j)/(factorial(i)*factorial(j))
        H=mm(mm(G,W),G); Hi=mm(mm(G,Wi),G)
        A=[[(beta-target-E)*G[i][j]-H[i][j] for j in range(m)] for i in range(m)]
        I=[[-x for x in row] for row in Hi]
        if any(v for row in I for v in row):
            A=[A[i]+[-x for x in I[i]] for i in range(m)]+[I[i]+A[i] for i in range(m)]
        # Rational outward rounding of the symmetric matrix, subtracting
        # an entrywise-error row sum to preserve a lower matrix bound.
        n=len(A); unit=F(1,2**self.bits)
        A=[[rd(iv(A[i][j]),self.bits)[0]-(n*unit if i==j else 0) for j in range(n)] for i in range(n)]
        return positive(A),f'plateau={beta}, polynomial dimension={m}, operator error <= {rd(iv(E),self.bits)[1]}'

    def upper(self,coeff,Y,cells,order):
        """Trial polynomial in x=2t/L with real/imag rational coeffs, zero at endpoints."""
        Y=F(Y); assert Y>1 and cells>0 and order>0
        cr=[F(a) for a,b in coeff]; ci=[F(b) for a,b in coeff]; m=len(cr)
        for c in (cr,ci):
            assert sum(c)==0 and sum((-1)**k*v for k,v in enumerate(c))==0
        norm=normsq(self.L,cr)+normsq(self.L,ci); assert norm>0
        dr=[2*k*cr[k]/self.L for k in range(1,m)]; di=[2*k*ci[k]/self.L for k in range(1,m)]
        deriv=normsq(self.L,dr)+normsq(self.L,di)
        mass=self.L*sum(abs(v) for v in cr+ci)
        # Exact polynomial moments, in t and in x.
        def moment(c,k):
            return self.L*(self.L/2)**k*sum(v/F(j+k+1) for j,v in enumerate(c) if (j+k)%2==0)
        mr=[moment(cr,k)/factorial(k) for k in range(order)]
        mi=[moment(ci,k)/factorial(k) for k in range(order)]
        integral=iv(0); step=2*Y/cells
        for k in range(cells):
            lo=-Y+k*step; hi=lo+step; y=(lo+hi)/2
            re=im=F(0)
            for j in range(order):
                u=mr[j]*y**j; v=mi[j]*y**j
                if j%4==0: re+=u; im+=v
                if j%4==1: re-=v; im+=u
                if j%4==2: re-=u; im-=v
                if j%4==3: re+=v; im-=u
            error=mass*((abs(y)*self.L/2)**order/factorial(order)+step*self.L/4)
            amp=add(sq(iv(re-error,re+error)),sq(iv(im-error,im+error)))
            integral=add(integral,rd(sc(mul(self.symbol(lo,hi),amp),step),self.bits))
        integral=div(integral,sc(self.pi,2))
        # SP1: symbol absolute value <= C + d*|y| (use log(1+t)<=t).
        C=ab(self.const)+7*self.d+self.prime_abs
        tail=(C/Y**2+self.d/Y)*deriv
        poles=[]
        for sign in (-1,1):
            error=mass*exp_bound(self.L/4)*(self.L/4)**order/factorial(order)
            re=sum(mr[k]*(F(sign,2))**k for k in range(order))
            im=sum(mi[k]*(F(sign,2))**k for k in range(order))
            poles.append((iv(re-error,re+error),iv(im-error,im+error)))
        pole=sc(add(mul(poles[0][0],poles[1][0]),mul(poles[0][1],poles[1][1])),2*self.b)
        return rd(div(add(add(integral,iv(-tail,tail)),pole),iv(norm)),self.bits)


def gram(L,m): return [[L/F(i+j+1) if (i+j)%2==0 else F(0) for j in range(m)] for i in range(m)]
def normsq(L,c):
    return sum(L*x*y/F(i+j+1) for i,x in enumerate(c) for j,y in enumerate(c) if (i+j)%2==0)
def mm(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def positive(A):
    A=[row[:] for row in A]; n=len(A)
    for k in range(n):
        p=A[k][k]
        if p<=0: return False
        for i in range(k+1,n):
            for j in range(i,n):
                v=A[i][j]-A[i][k]*A[j][k]/p; A[i][j]=A[j][i]=v
    return True


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--data'); ap.add_argument('--bits',type=int,default=100)
    ap.add_argument('--terms',type=int,default=64); ap.add_argument('--gamma-n',type=int,default=512)
    ap.add_argument('--beta',default='1'); ap.add_argument('--Y',default='5'); ap.add_argument('--cells',type=int,default=160)
    ap.add_argument('--m',type=int,default=14); ap.add_argument('--target',default='1/100')
    ap.add_argument('--upper',action='store_true'); ap.add_argument('--upper-Y',default='16'); ap.add_argument('--upper-cells',type=int,default=128); ap.add_argument('--order',type=int,default=50)
    a=ap.parse_args()
    data=json.load(open(a.data)) if a.data else dict(L='1',conductor=4,d_plus=0,d_minus=1,trivial=0,traces=[[2,1,0,0,0,0]])
    w=Window(data,a.bits,a.terms,a.gamma_n)
    ok,msg=w.lower(a.beta,a.Y,a.cells,a.m,a.target)
    print(('CERTIFIED lower bound > '+a.target if ok else 'No lower certificate')+'; '+msg)
    if a.upper:
        bounds=w.upper(data.get('trial',[['1','0'],['0','0'],['-1','0']]),a.upper_Y,a.upper_cells,a.order)
        print('Certified trial Rayleigh quotient interval:',*bounds)
        print('Outward hundredth enclosure:',F(bounds[0]*100//1,100),F(-((-bounds[1]*100)//1),100))

if __name__=='__main__': main()
