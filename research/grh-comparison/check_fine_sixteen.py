"""Left-hand nonmembership certificates for eight-divisibility of the 119 fine direction."""
from itertools import product
from check_gt_pencil_fiber import UNITS
from check_strict_sixty_four import PLACES, unit_log
from check_strict_thirty_two import LAM, SWAP, dyadic_unit
from check_tame8 import punit, sym4

JOBS=[(m,j,u) for m,js in ((2,(0,4)),(4,(0,2,4)),(8,range(5))) for j in js for u in UNITS]
DYADIC=(96,0,196,0,144,240,2,248,0,0,0,0,0,0,0,0,0,244,0,0)
JOINT={
    1:(128,1,184,255,48,64,0,4,0,24,0,0,0,0,0,192,0,108,0,208,
       0,255,112,1,80,40,0,116,0,152,0,0,186,1,64,0,250,8,0,72),
    3:(32,1,184,255,16,208,0,4,0,8,0,0,0,0,0,112,0,108,0,240,
       0,255,112,1,80,40,0,116,0,136,0,0,62,1,80,0,254,0,0,24)}


def column_data(B,gb,k,chi,primary,h,middle):
    """Five coordinates at a single Galois generator, in its local Tate basis."""
    S=sym4(B,16)
    rhs=[16*(row[0]*primary+8*(row[1]+row[2])*h-2*middle*row[2]*k(15))%256 for row in S]
    glob=[[16*m*row[j]*k(u)%256 for row in S] for m,j,u in JOBS]
    action=sym4(gb,256)
    cob=[[chi*row[j]-int(i==j) for i,row in enumerate(action)] for j in range(5)]
    # Relax both dihedral signs of the optional middle class independently at every generator.
    unknown=[[128*(row[j]+row[j+1])%256 for row in S] for j in (0,3)] if middle else []
    return rhs,glob,cob,unknown


def generators(p,fo,middle):
    if p==2:
        assert 67**2%512==(-119)%512 and (71+67)//2==69
        for g,a,b in ((31,0,0),(5,1,0),(1,2,0),(1,0,1)):
            def k(d):
                s,v,e=dyadic_unit(d);return s*((g-1)//2)+v*a+e*b
            gb=(g,2*k(LAM/16),0,1)
            y,c,w,h=column_data(SWAP,gb,k,g,2*k(67),k(69),middle)
            yield y,c,[[8*x%256 for x in z] for z in w],h
        return
    t,B=PLACES[p];t/=16
    assert (71**2+119)%p==0 and 71%p
    for idx,gb,g in ((0,(p,0,0,1),p),(1,(1,2,0,1),1)):
        def k(d):
            v,b=punit(d,p);_,c=punit(t,p)
            return v if idx else fo*unit_log(b*pow(c,-v,p)%p,p)
        yield column_data(B,gb,k,g,2*k(71),k(71),middle)


def verify(witness,places,middle):
    """Literal left product, with separate coboundaries per place and shared global columns."""
    rhs=0;shared=[0]*len(JOBS);off=0
    for p,f in places:
        loc=[0]*5
        for y,globalcols,cob,unknown in generators(p,f,middle):
            row=witness[off:off+5];off+=5
            def dot(v):return sum(a*b for a,b in zip(row,v))
            rhs+=dot(y)
            shared=[a+dot(v) for a,v in zip(shared,globalcols)]
            loc=[a+dot(v) for a,v in zip(loc,cob)]
            assert all(dot(v)%256==0 for v in unknown)
        assert all(x%256==0 for x in loc)
    assert off==len(witness) and rhs%256==128 and all(x%256==0 for x in shared)


if __name__=="__main__":
    assert 71**2-4*1290==-119 and len(JOBS)==70
    verify(DYADIC,((2,1),),True)
    for f3,f5 in product(range(1,16,2),repeat=2):
        verify(JOINT[f5%4],((2,1),(3,f3),(5,f5)),False)
    print("Three literal left witnesses checked. All global and local correction columns")
    print("pair to 0 modulo 256; the target pairs to 128 in every tested orientation.")
