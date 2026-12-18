"""Finite check of cross-frame mask separators; not a proof of arithmetic limits."""
from itertools import product, permutations

def canon(labels):
    d = {}
    return tuple(d.setdefault(v,len(d)) for v in labels)

def four():
    return sorted({canon(w) for w in product(range(4),repeat=4)})

bits = tuple(product(range(2),repeat=4))
edges = [((0,1),(2,3)), ((0,2),(1,3)), ((0,3),(1,2))]
def frame(M):
    def val(e,x): i,j=e; return 2*x[i]+x[j]
    return frozenset(canon((f[val(M[0],x)],g[val(M[1],x)]) for x in bits)
                     for f,g in product(four(),repeat=2))
def refines(a,b):
    return len(set(zip(a,b)))==len(set(a))
def mask(s):
    return canon(tuple(x[i] for i in range(4) if (s>>i)&1) for x in bits)

masks = {s:mask(s) for s in range(16)}
frames = [frame(M) for M in edges]
def determined(a):
    return sum(1<<i for i in range(4) if refines(a,masks[1<<i]))
if __name__=="__main__":
    print("frame sizes", [len(t) for t in frames])
    comps = []
    for i,j in permutations(range(3),2):
        assert frames[i] & frames[j] == set(masks.values())
        r = 0; nonshared = 0; proper = 0
        for finer in frames[j]:
            s = masks[determined(finer)]
            assert refines(finer,s)
            for coarser in frames[i]:
                if not refines(finer,coarser): continue
                assert refines(s,coarser)
                r += 1
                if finer not in frames[i] and coarser not in frames[j]:
                    nonshared += 1
                    proper += (finer!=s and coarser!=s)
        comps.append((r,nonshared,proper))
    print("intersection sizes",[len(frames[i]&frames[j]) for i,j in permutations(range(3),2)])
    print("all comparable incl equality, both nonshared, strictly separated both nonshared",comps)

def locally_uses_parity(p):
    # In order (0,0),(0,1),(1,0),(1,1); includes both three-class refinements.
    return refines(p,(0,1,1,0)) and len(set(p)) in (2,3)

def scalar_frame(M):
    def val(e,x): i,j=e; return 2*x[i]+x[j]
    scalar = [p for p in four() if not locally_uses_parity(p)]
    return frozenset(canon((f[val(M[0],x)],g[val(M[1],x)]) for x in bits)
                     for f,g in product(scalar,repeat=2))
if __name__=="__main__":
    from itertools import combinations
    scalar = frozenset.union(*(scalar_frame(m) for m in edges))
    extended = [t|scalar for t in frames]
    allmarks = frozenset.union(*extended)
    covered = sum(any(a in t and b in t for t in extended)
                  for a,b in combinations(allmarks,2))
    print("full union",len(allmarks),"scalar only",len(scalar),
          "individual complete sheets",[len(t) for t in extended])
    print("unordered distinct mark pairs covered",covered,"of", len(allmarks)*(len(allmarks)-1)//2)
