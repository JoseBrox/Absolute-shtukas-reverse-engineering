from fractions import Fraction as F
P=(-1,2,3,5,7,17,43)
def v(x):
    x=F(x);z=int(x<0);a,b=abs(x.numerator),x.denominator
    for i,p in enumerate(P[1:],1):
        c=0
        while a%p==0:a//=p;c^=1
        while b%p==0:b//=p;c^=1
        z|=c<<i
    assert a==b==1,(x,a,b)
    return z
def tens(a,b):return sum(1<<(7*i+j) for i in range(7) for j in range(7) if a>>i&1 and b>>j&1)
rows='''2 -51170 -17 1 128/1505 42/17
2 -51170 17 129 1/10 1505/1377 17/42
2 51170 -17 301 21/17 306/5 301/256
2 51170 17 21 8/17 28/243 96/215
2 -357 -42 129 1/10 128/1505 42/17
2 -357 42 1 1505/1377 17/42
2 357 -42 21 8/17 28/243 215/96
2 357 42 301 4/21 5/306 45/301
3 -51170 -42 129 1/10 243/28 18/17
3 -51170 42 1 16807/14620 17/42
3 51170 -42 21 9/8 243/215 8/17
3 51170 42 301 1/10 28/243 8/17
3 -357 -17 1 243/28 18/17
3 -357 17 129 1/10 16807/14620 17/42
3 357 -17 301 18 243/215 36/85
3 357 17 21 28/243 8/17'''
for row in rows.splitlines():
    c,a,b,g,*xs=row.split();r=tens(v(25585),v(int(a)))^tens(v(int(b)),v(1290))^tens(v(int(g)),v(int(g)))
    for x in map(F,xs):r^=tens(v(x),v(1-x))
    assert all(not(r>>(8*i)&1) for i in range(7))
    assert all((r>>(7*i+j)&1)==(r>>(7*j+i)&1) for i in range(7) for j in range(7))
print('CB106 independent sparse ordered-tensor audit: 16/16 pass; all arguments and complements S-units.')
