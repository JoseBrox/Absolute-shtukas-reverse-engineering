#!/usr/bin/env python3
"""Exact native sectors, folded-sheet obstruction, passive port and sharp budgets."""
from itertools import combinations, product

from sympy import Matrix, ZZ, diag, eye, kronecker_product, zeros
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form


def dist(x, d):
    return min(x % d, (-x) % d)


def budget(a, d):
    _, a1, _, a3 = a
    x, y = a[0] - a1, a[2] - a3
    e = (0, y, x, x + y)
    slots = sorted(range(4), key=lambda j: e[j] % d)
    levels = [e[j] % d for j in slots]
    gaps = [levels[i+1] - levels[i] for i in range(3)] + [d + levels[0] - levels[3]]
    cut = gaps.index(max(gaps))
    delta = d - gaps[cut]
    d0, d1 = min(dist(x, d), dist(x+y, d)), min(dist(x, d), dist(x-y, d))
    c = dist(y, d)
    xi = min(d0+d1, d0+c, d1+c)
    t = min(d0, d1, c)
    ss = sorted(set(sum(bit*b for bit, b in zip(bits, a)) for bits in product(range(2), repeat=4)))
    G = max((y-x for x,y in zip(ss, ss[1:])), default=0)
    K = min(sum(a), d-G)
    return (e, slots, gaps, cut, delta, xi, t, K)


def mon(u, d, p):
    """Multiplication by U^u on Z[U]/(U^d-p)."""
    E = zeros(d)
    for i in range(d):
        E[(i+u) % d, i] = p ** ((i+u) // d)
    return E


def smith(A):
    S = smith_normal_form(A, domain=ZZ)
    return [abs(int(S[i, i])) for i in range(min(S.shape)) if S[i, i]]


def valuation(x, p):
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def base_smith(exps, d, p):
    return sorted(p ** ((u+i)//d) for u in exps for i in range(d))


signs = (1,-1,-1,1)


def generator(i, j, l, d, p):
    W = zeros(4*d, d)
    W[i*d:(i+1)*d,:] = signs[i] * mon(l,d,p)
    W[j*d:(j+1)*d,:] = -signs[j] * mon(l,d,p)
    return W


def range4(inds, d):
    return [k for ii in inds for k in range(d*ii,d*(ii+1))]


samples = [
    (3,(1,0,0,0)),(3,(0,0,1,0)),(3,(0,1,1,0)),
    (5,(1,0,1,0)),(5,(0,0,0,4)),(6,(0,1,3,0)),(7,(3,0,3,0)),
    (7,(0,3,3,0)),(7,(1,2,0,3)),(8,(2,0,1,0)),(8,(0,3,0,4)),
]
sector_checks=0
for (d,a), p in product(samples,(2,3)):
    e,slots,gaps,cut,delta,xi,t,K = budget(a,d)
    # Construct the true kernel's image separately in each sector from its actual pivot.
    sector_columns = []
    for r in range(d):
        ex = [(r-x) % d for x in e]
        i = ex.index(min(ex))
        sector_columns.extend(generator(i,j,ex[j],d,p) for j in range(4) if j != i)
    inherited = Matrix.hstack(*sector_columns)
    path_exps = [gaps[j] for j in range(4) if j!=cut]
    path = Matrix.hstack(*(generator(slots[j],slots[(j+1)%4],gaps[j],d,p) for j in range(4) if j!=cut))
    assert hermite_normal_form(inherited) == hermite_normal_form(path)
    assert smith(path) == base_smith(path_exps,d,p)
    left, right = (path[range4(inds,d),:] for inds in ((0,1),(2,3)))
    assert smith(left) == smith(right) == base_smith((t,xi-t),d,p)
    assert smith(diag(left,right)) == base_smith((t,xi-t,t,xi-t),d,p)
    assert smith(kronecker_product(eye(4),mon(K,d,p))*path) == base_smith([K+u for u in path_exps],d,p)
    assert sum(path_exps)==delta
    for r in range(d):
        assert max((r+x) % d for x in e) >= delta
    assert min(max((r+x) % d for x in e) for r in range(d))==delta
    sector_checks += 1

# Actual CP-283 fold basis on B, order (retained one literal B middle port, graph q).
fold = Matrix([[1,1],[0,1]])
Q = fold * diag(0,1) * fold.inv()
assert Q == Matrix([[0,1],[0,1]])
d=7
for p in (2,3,5):
    Z=zeros(d)
    I=eye(d)
    U=mon(1,d,p)
    U3=mon(3,d,p)
    H=Matrix.vstack(
         Matrix.hstack(Z,Z,-U),
         Matrix.hstack(I,Z,Z),
         Matrix.hstack(-I,U3,Z),
         Matrix.hstack(Z,U3,U),
    )
    q_proj=Matrix.vstack(H[d:2*d,:],H[3*d:4*d,:])
    assert smith(q_proj)==base_smith((0,1),d,p)
    q_constraint=Matrix.vstack(H[:d,:]-H[d:2*d,:],H[2*d:3*d,:]-H[3*d:4*d,:])
    # True T-lattice preimage: alpha=-U gamma, beta and gamma are free.
    section_parameters=Matrix.vstack(Matrix.hstack(Z,-U),Matrix.hstack(I,Z),Matrix.hstack(Z,I))
    assert q_constraint == Matrix.vstack(Matrix.hstack(-I,Z,-U),Matrix.hstack(-I,Z,-U))
    assert q_constraint*section_parameters == zeros(2*d,2*d)
    q_section=q_proj*section_parameters
    assert smith(q_section)==base_smith((1,3),d,p)
    assert smith(diag(q_section[:d,:],q_section[d:,:]))==base_smith((1,1),d,p)
    assert smith(diag(q_proj[:d,:],q_proj[d:,:]))==base_smith((0,1),d,p)
    old = H[:,0]
    projected_old = kronecker_product(kronecker_product(eye(2),Q),I)*old
    assert projected_old[:d,0] == I[:,0]
    assert smith(Matrix.hstack(H,projected_old)) != smith(H)
    K=4
    assert smith(diag(mon(K,d,p),mon(K,d,p))*q_section)==base_smith((5,7),d,p)
    B=mon(8,d,p)             # actual inherited top after K=4 and delta=4
    off_top_with_plus_read=2*B
    on_top_with_plus_read=B
    if p==2:
        assert smith(off_top_with_plus_read)==base_smith((15,),d,p)
    off_depths = [valuation(s, p) for s in smith(off_top_with_plus_read)]
    on_depths = [valuation(s, p) for s in smith(on_top_with_plus_read)]
    assert off_depths == [v + int(p == 2) for v in on_depths]
    for h in range(1,6):
        raw_gap = sum(max(h-v,0) for v in on_depths) - sum(max(h-v,0) for v in off_depths)
        assert raw_gap == (0 if p != 2 or h == 1 else 6 if h == 2 else 7)
    assert smith(off_top_with_plus_read)==[2*s for s in smith(B)]
    assert smith(on_top_with_plus_read)==base_smith((8,),d,p)

# Actual external graph restriction: a cross color has a unit read at each double-middle word.
words=list(product(range(2),repeat=4))
word_idx={w:i for i,w in enumerate(words)}
double=[j for j,w in enumerate(words) if w[0]!=w[1] and w[2]!=w[3]]
def graph(color):
    mate=[]
    for i,w in enumerate(words):
        other = tuple(v^int(j in color) for j,v in enumerate(w))
        k=word_idx[other]
        if i<k: mate.append((i,k))
    R=zeros(8,16)
    for r,(i,j) in enumerate(mate):
        R[r,i]=R[r,j]=1
    return R

cross=graph((0,2))[:,double]
assert smith(cross)==[1]*4
aa=graph((0,1))[:,double]
assert smith(aa)==[1,1]
pin=eye(4)[[0,1],:]
assert smith(Matrix.vstack(aa,pin))==[1]*4
assert aa*Matrix([1,1,1,1]) != zeros(8,1)
assert smith(aa*Matrix([1,1,1,1]))==[2]

count=0
actual=set()
intrinsic=set()
for d in range(2,16):
    for a in product(range(d),repeat=4):
        if sum(a)>=d: continue
        e,slots,gaps,cut,delta,xi,t,K=budget(a,d)
        assert 0<=t<=xi-t and 0<=xi<=delta<=K<d
        if not K: continue
        actual.add((5*K+2*delta+xi, K+xi))
        assert 4*(K+xi) <= 5*K+2*delta+xi <= 7*(K+xi)
        L=max(xi,delta-xi)
        assert 2*L <= 2*delta+xi <= 5*L
        if L: intrinsic.add((2*delta+xi,L))
        count+=1
assert any(a==4*b for a,b in actual) and any(a==7*b for a,b in actual)
assert any(a==2*b for a,b in intrinsic) and any(a==5*b for a,b in intrinsic)
print(f"{sector_checks} independent integer sector/Smith cases, three folded and passive prime examples, and {count} exact phase budget comparisons passed")
