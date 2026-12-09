"""Exact S-unit obstruction map for the other quadratic Kummer line."""
from check_norm_lift import D, S, PLACES, hilbert, transfer, smooth_class
from math import gcd,isqrt
from search_norm_space import reduce
D1=D
D2=1290
def transfer2(x,y,p):
    N=x*x-D2*y*y
    def sym(A4,B4,norma):
        # t=A4/4+B4/4*a
        if not B4:return hilbert(norma,A4,p)
        if not A4:return hilbert(norma,-B4,p)
        return hilbert(norma,A4,p)^hilbert(-A4*B4,N,p)
    return sym(4*x,-215*y,-D2),sym(4*x+215*y,-215*y,D1),hilbert(D1,N,p)
def basis2():
    tests=[]
    for p in range(11,601,2):
        if p in S or any(p%i==0 for i in range(2,isqrt(p)+1)):continue
        r=next((x for x in range(1,p) if (x*x-D2)%p==0),0)
        if r:tests.extend([(p,r),(p,-r)])
    piv={}
    bas=[]
    def test(x,y):
        w=sum((pow((x+y*r)%p,(p-1)//2,p)!=1)<<i for i,(p,r) in enumerate(tests))
        v,_=reduce(w,0,piv)
        if v:
            piv[v.bit_length()]=v,0
            bas.append((x,y))
    for x in (-1,*S):test(x,0)
    for y in range(1,151):
        for x in range(0,20001):
            if gcd(x,y)!=1 or smooth_class(x*x-D2*y*y) is None:continue
            for z in (x,-x):
                test(z,y)
                if len(bas)==10:return bas
def mask(n):
    return sum((n<0 if p==-1 else not n%p)<<i for i,p in enumerate((-1,*S)))
def go():
    small = {11:(27,1),13:(4,1),19:(25,1),23:(18,1),31:(40,1)}
    primes = [p for p in range(2,36) if all(p%i for i in range(2,isqrt(p)+1))]
    assert set(small) == {p for p in primes if p not in S and pow(D2,(p-1)//2,p)==1}
    for p,(x,y) in small.items():
        n=x*x-D2*y*y
        assert n%p==0 and n%(p*p) and smooth_class(n//p) is not None
    for x,y,n in ((100,10,-1190),(144,6,-714)):
        assert smooth_class(x*x-D2*y*y)==n
        assert all(not any(transfer2(x,y,p)) for p in PLACES)
    bas1=[(-1,0),(2,0),(3,0),(5,0),(7,0),(17,0),(0,1),(85,1),(119,1),(153,1)]
    bas2=basis2()
    assert len(bas2)==10
    print('second basis',bas2)
    spaces=[]
    for idx,bas,d,fun in [(0,bas1,D1,transfer),(1,bas2,D2,transfer2)]:
        space={0:0}
        for x,y in bas:
            n=smooth_class(x*x-d*y*y)
            hand=mask(n)<<(7*idx)
            bits=[fun(x,y,p) for p in PLACES]
            assert all(sum(a)%2==0 for a in zip(*bits))
            raw=sum(bit<<(5*j+2*idx+i) for j,word in enumerate(bits) for i,bit in enumerate(word))
            step=hand|(raw<<14)
            space={v:0 for z in space for v in (z,z^step)}
        assert len(space)==1024
        assert {z&16383 for z in space if not z>>14}=={h<<(7*idx) for h in (0,12,55,59)}
        spaces.append(space)
        print('raw rank',(len(set(z>>14 for z in space))).bit_length()-1,'kernel',[hex(z&16383) for z in space if not (z>>14)])
    shape={}
    for v in spaces[0]:shape.setdefault(v>>14,[]).append(v&16383)
    shared={}
    for w in spaces[1]:
        if w>>14 in shape:
            for v in shape[w>>14]:shared.setdefault((w&16383)|v,w>>14)
    assert set(shared)=={u|(v<<7) for u in (0,12,55,59) for v in (0,12,55,59)}
    print('mixed total zero image',len(shared),'mixed count with actual common nonzero',sum(bool(v) for v in shared.values()))
    common={v>>14 for v in spaces[0]} & {v>>14 for v in spaces[1]}
    print('raw-image intersection size',len(common))
if __name__=='__main__':go()
