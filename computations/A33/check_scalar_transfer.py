"""Finite necessary norm tests for individually S-unramified scalar transfers. Needs NumPy."""
from collections import Counter, defaultdict
from itertools import product
from math import comb, prod
import numpy as np

S = (2, 3, 5, 7, 17, 43)
LAM, MU = 1290, 25585
GENERATORS = [(15,0,0,1), (1,2,0,1), (1,0,2,1), (5,0,0,1), (1,0,0,5)]


def twisted(g):
    a,b,c,d = g
    inverse_det = pow((a*d-b*c) % 16, -1, 16)
    a,b,c,d = d*inverse_det%16, -b*inverse_det%16, -c*inverse_det%16, a*inverse_det%16
    matrix = np.zeros((5,5), dtype=np.int64)
    for j in range(5):
        for t in range(5-j):
            for k in range(j+1):
                matrix[j,t+k] += (comb(4-j,t)*comb(j,k)*a**(4-j-t)*c**t*b**(j-k)*d**k)
    return matrix*inverse_det % 16


def unit(a,p):
    v = 0
    while a%p == 0:
        a //= p
        v += 1
    return v,a


def hilbert(a,b,p):
    if p == 'real':
        return int(a < 0 and b < 0)
    m,x = unit(a,p)
    n,y = unit(b,p)
    if p == 2:
        return ((x-1)*(y-1)//4 + m*(y*y-1)//8 + n*(x*x-1)//8) % 2
    return (m*n*((p-1)//2)+m*int(pow(y%p,(p-1)//2,p)!=1)+n*int(pow(x%p,(p-1)//2,p)!=1))%2


def admissible_residuals(mask):
    def l5(d): return sum(d%p == 0 for p in (2,3,5,7,17,43))%2
    def l17(d): return sum(d%p == 0 for p in (3,5,7))%2
    answer = []
    for bits in product(range(2),repeat=7):
        d = prod(s for s,bit in zip((-1,*S),bits) if bit)
        a,b = d if mask&2 else 1, d if mask&8 else 1
        v,u = unit(b,2)
        if (l5(a)^l5(b)) or l17(a) or l17(b) or ((b%7==0)^(b%17==0)) or (v%2)^int(u%8 in (3,5)):
            continue
        answer.append(d)
    return answer


def edges(vectors, matrices):
    powers = np.array([16**j for j in range(5)])
    index = {int(key):i for i,key in enumerate(vectors@powers)}
    return np.array([[index[int(key)] for key in ((vectors@m.T)%16)@powers] for m in matrices])


def orbits(edge):
    labels = [-1]*edge.shape[1]
    for i in range(len(labels)):
        if labels[i] >= 0:
            continue
        labels[i] = 0
        members, loops = [i], set()
        for vertex in members:
            for j,ej in enumerate(edge):
                target = int(ej[vertex]); step = labels[vertex]^(1<<j)
                if labels[target]<0:
                    labels[target] = step; members.append(target)
                else:
                    loops.add(step^labels[target])
        yield members, loops


def local_matrices(p):
    # First column is the marked toric bottom. The second completes it to a basis.
    a,b,c,d = (0,1,1,0) if p == 3 else ((1,0,0,1) if p in (7,17) else (1,0,1,1))
    C = np.array([[a,b],[c,d]])
    inv = pow((a*d-b*c)%16,-1,16)*np.array([[d,-b],[-c,a]])
    return [twisted(tuple(int(i) for i in (C@M@inv%16).flat)) for M in
            (np.array([[1,2],[0,1]]), np.diag([p,1]))]


def fixed_inertia_orbit(members, inertia, frobenius):
    for i in members:
        x=i
        while True:
            if x == frobenius[i]: return True
            x = inertia[x]
            if x == i: break
    return False


def main():
    # Global character values on the five generators, encoded by bit positions.
    quadratics = []
    for bits in product(range(2),repeat=4):
        if not any(bits): continue
        s = prod(x for x,b in zip((-1,MU,LAM,2),bits) if b)
        char = bits[0]+2*bits[1]+4*bits[2]+24*bits[3]
        quadratics.append((s,char))
    expected = {2:{-1190,1}, 8:{-1190,-714,1,15,25585}, 10:{1}}
    expected_surviving_orbits = {2:64,8:128,10:0}
    for mask in (2,8,10):
        vectors = np.array(list(product(range(8),repeat=5)))*2+np.array([(mask>>j)&1 for j in range(5)])
        global_edges = edges(vectors,[twisted(g) for g in GENERATORS])
        local = {p:edges(vectors,local_matrices(p)) for p in S[1:]}
        allowed = admissible_residuals(mask)
        norm_ok = {s:{d for d in allowed if all(hilbert(s,d,p)==0 for p in (*S,'real'))}
                   for s,_ in quadratics}
        sizes, outputs = Counter(), Counter()
        all_surviving = set()
        for members,loops in orbits(global_edges):
            sizes[len(members)] += 1
            possible = set(allowed)
            for s,char in quadratics:
                if all((t&char).bit_count()%2==0 for t in loops):
                    possible &= norm_ok[s]
            for p,(inertia,frob) in local.items():
                if not fixed_inertia_orbit(members,inertia,frob):
                    possible={d for d in possible if d%p!=0}
            outputs[tuple(sorted(possible))]+=1
            all_surviving |= possible
        assert sizes == {16:128, 32:160, 64:144, 128:128}
        assert all_surviving == expected[mask]
        assert sum(count for vals,count in outputs.items() if vals!=(1,)) == expected_surviving_orbits[mask]
        print('Residual mask', mask, 'orbit sizes',dict(sorted(sizes.items())),
              'necessary norm survivors',dict(sorted(outputs.items())))


if __name__ == '__main__':
    main()
