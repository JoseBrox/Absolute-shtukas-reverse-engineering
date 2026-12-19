#!/usr/bin/env python3
"""Independent CP407 complementary-factor receiver over the actual F16 CRT."""
from itertools import product

FP = tuple(range(16))


def mul(x,y):
    # F16 = F2[z]/(z^4+z+1); the other CRT factor is isomorphic.
    out=0
    while y:
        if y&1: out ^= x
        y >>= 1
        x <<= 1
        if x&16: x ^= 0b10011
    return out


def finite_anchored_profiles():
    count=0
    # All support patterns suffice for the ideal bounds, since each
    # displayed nonzero field coefficient is invertible. Test two
    # representatives outside F2 for a genuine extension coefficient.
    for a0,b0,t0,s0 in product((0,1,7,10),repeat=4):
        for na,nb,MA,MB in product((9,10,11),(9,10,11),(15,16),(15,16)):
            j=(na<=10 and b0!=0) or (nb<=10 and a0!=0)
            i=(na==9 and s0!=0) or (MB==15 and a0!=0) or \
              (nb==9 and t0!=0) or (MA==15 and b0!=0)
            jb = {0}
            for enabled,c in [(na<=10,b0),(nb<=10,a0)]:
                if enabled: jb={g^mul(c,q) for g,q in product(jb,FP)}
            it = {0}
            for enabled,c in [(na==9,s0),(MB==15,a0),(nb==9,t0),(MA==15,b0)]:
                if enabled: it={g^mul(c,q) for g,q in product(it,FP)}
            assert jb==(set(FP) if j else {0})
            assert it==(set(FP) if i else {0})
            count+=1
    return count


def nonlinear_control():
    B=set()
    for a,b,a2,b2 in product(FP,repeat=4):
        B.add((a^b,mul(a,b),mul(a,b2)^mul(a2,b)))
    T={(a^b,mul(a,b)^a1^b1) for a,b,a1,b1 in product(FP,repeat=4)}
    assert len(B)==2161 and T==set(product(FP,repeat=2))
    by_leading={}
    for s,t,u in B:
        by_leading.setdefault((s,t),set()).add(u)
    assert len(by_leading)==136 and by_leading[0,0]=={0}
    assert all(v==set(FP) for k,v in by_leading.items() if k!=(0,0))
    graph={(s,t,u,s,t) for s,t,u in B}
    face={(s,t,u,s,v) for (s,t,u),v in product(B,FP)}
    independent={(s,t,u,v,y) for (s,t,u),(v,y) in product(B,T)}
    assert len(graph)==2161
    assert len(face)==2161*16
    assert len(independent)==2161*16**2
    assert (0,0,0,1,0) in independent and (0,0,0,1,0) not in face
    return len(graph),len(face),len(independent)


def check_monic_rails():
    small=64
    def support(k,embedded):
        return {2*k+z for z in range(small-2*k)
                if (not embedded or any(
                    z-7*d>=0 and (z-7*d)%2==0 for d in range(small//7+1)
                ))}
    seen={}
    for embedded in (True,False):
        I=lambda k:support(k,embedded)
        J=lambda k:{e+7 for e in I(2*k)}|I(7+k)
        D,K=I(7)-J(4),J(4)-J(5)
        seen[embedded]=D,K
    cl,kl=seen[True]; cs,ks=seen[False]
    assert cl=={14,16,18,20,21} and cs==set(range(14,22)) and cl<=cs
    assert kl=={22,23,25} and ks=={22,23}
    # Phase23 baseline has coefficient -2U16 = (-1/3) U23, 1 mod2.
    assert -pow(3,-1,2)%2==1


if __name__=="__main__":
    check_monic_rails()
    print("PASS:",finite_anchored_profiles(),"one-field anchored affine configurations")
    print("PASS: one-field nonlinear graph / matched face / independent counts",nonlinear_control())
