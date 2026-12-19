#!/usr/bin/env python3
"""Replay G-001 on CP391's 168 rows. 0 as modulus denotes Z."""
from itertools import product, permutations

MATES = ((1,0,3,2),(2,3,0,1),(3,2,1,0))
RINGS = (0,2,3,4,8,9,25)

def mod(n, q):
    return n % q if q else n

def word(s, i):
    return 1 << s if i == 0 else (1 << s) | (1 << MATES[i-1][s])

DESC = tuple(permutations(range(4)))

def row(d, arm, kind):
    return (d, arm, kind)

AMBIENT = tuple(row(d, i, k) for d in DESC for i,k in
                ((0,"s"),(1,"l"),(1,"h"),(2,"l"),(2,"h"),(3,"l"),(3,"h")))
assert len(AMBIENT) == 168 and len(set(AMBIENT)) == 168

def check_ambient(s, v, selected, mask, requested, q):
    source_desc = tuple(d for d in DESC if d[0] == s)
    rr = {e: 0 for e in AMBIENT}
    for d, val in zip(source_desc, v):
        for i,k in ((0,"s"),(1,"l"),(2,"l"),(3,"l")):
            rr[row(d,i,k)] = val
    # The unprojected lift satisfies all three actual compensation equations.
    assert all(rr[row(d,0,"s")] == rr[row(d,i,"l")]
               for d in DESC for i in (1,2,3))
    rr = {e: a for e, a in rr.items()
          if e[0][0] != s or word(s,e[1]) in mask}
    # All highs and all source-resolved physical endpoint totals remain zero.
    assert all(a == 0 for e,a in rr.items() if e[2] == "h")
    for t in range(4):
        for i,k in ((0,"s"),(1,"l"),(2,"l"),(3,"l")):
            assert mod(sum(a for (d,j,h),a in rr.items()
                           if d[0] == t and i == j and k == h),q) == 0
    for j,d in enumerate(source_desc):
        i = next(i for i in selected if MATES[i-1][s] == d[1]) if any(
                MATES[i-1][s] == d[1] for i in selected) else None
        if i is not None and word(s,i) in mask:
            assert rr[row(d,i,"l")] == requested[j]

def main():
    checks = failed = pair_lifts = strict_failed = 0
    for s in range(4):
        ds = tuple(d for d in DESC if d[0] == s)
        assert len(ds)==6
        arm = [next(i+1 for i,m in enumerate(MATES) if m[s]==d[1]) for d in ds]
        assert [arm.count(i) for i in (1,2,3)]==[2,2,2]
        native_star = tuple(word(s,i) for i in range(4))
        literal = set()
        for signs in product((None,0,1), repeat=4):
            literal.add(tuple(w for w in native_star if all(
                z is None or ((w >> j)&1)==z for j,z in enumerate(signs))))
        assert native_star in literal  # positive cut at source s
        assert all(len(k)<=1 for k in literal if native_star[0] not in k)
        for hot,sign,q,charts,sel in product(range(6),(-1,1),RINGS,range(1,8),range(16)):
            which = {i for i in (1,2,3) if charts & (1 << (i-1))}
            mask = {w for i,w in enumerate(native_star) if sel & (1 << i)}
            reads = [j for j,i in enumerate(arm) if i in which and word(s,i) in mask]
            asked = [mod(sign if j==hot else 0,q) for j in range(6)]
            known = [asked[j] if j in reads else 0 for j in range(6)]
            total = mod(sum(known),q)
            unseen = [j for j in range(6) if j not in reads]
            possible = not mask or bool(unseen) or total==0
            if possible:
                v = known[:]
                if mask and unseen:
                    v[unseen[0]] = mod(-total,q)
                check_ambient(s,v,which,mask,asked,q)
            else:
                assert mask and len(reads)==6 and total!=0
            if sel==15 and len(which)==2:
                assert possible
                pair_lifts += 1
            if sel==15 and len(which)==3:
                assert not possible
            if not (possible if sel==15 else not any(known)):
                strict_failed += 1
            failed += not possible
            checks += 1
    assert (checks,failed,pair_lifts,strict_failed)==(37632,672,1008,9744)
    print(f"cases={checks} projected_incompatible={failed} full_mask_pair_lifts={pair_lifts} strict_incompatible={strict_failed}")
if __name__=="__main__":
    main()
