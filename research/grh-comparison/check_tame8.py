"""Actual mod-eight to mod-two local reductions for the CB72 dual (p odd)."""
from itertools import product
from math import comb
from fractions import Fraction


def sym4(g, mod):
    a,b,c,d = g
    return [[sum(comb(4-j,s)*comb(j,t)*a**(4-j-s)*c**s*b**(j-t)*d**t
                 for s in range(5-j) for t in range(j+1) if s+t==i) % mod
             for j in range(5)] for i in range(5)]


def transpose(mat):
    return [list(row) for row in zip(*mat)]


def local_relation(p, modulus=8):
    # Choose Tate generators with v_p(q)=2 and Frobenius fixing all q roots.
    # Matrix of the dual is Sym^4(g^{-1})^transpose in the dual monomial basis.
    P = transpose(sym4((pow(p,-1,modulus),0,0,1),modulus))
    Mp = transpose(sym4((1,-2*p,0,1),modulus))
    powers = [transpose(sym4((1,-2*n,0,1),modulus)) for n in range(p)]
    return [[(int(i==j)-Mp[i][j])%modulus for j in range(5)]
            +[(P[i][j]-sum(m[i][j] for m in powers))%modulus for j in range(5)]
            for i in range(5)]


def bits(n, size):
    return [(n>>i)&1 for i in range(size)]


def pack(values):
    return sum((n&1)<<i for i,n in enumerate(values))


def images(R):
    # R always even. R/2 is a matrix over Z/4. R/2 times a residual bit lift
    # must be divisible by 2, and the halved value must lie in im(R/2 mod 2).
    assert all(v%2 == 0 for row in R for v in row)
    H = [[v//2 for v in row] for row in R]
    lifts = []
    for n in range(1024):
        x=bits(n,10)
        lifts.append([sum(a*b for a,b in zip(row,x)) % 4 for row in H])
    corrections={pack(y) for y in lifts}
    return {i for i,y in enumerate(lifts) if all(v%2==0 for v in y)
            and pack([v//2 for v in y]) in corrections}


def row_basis(group,n):
    remaining=set(group); result=[]
    for bit in range(n):
        pivot=next((x for x in sorted(remaining) if x&(1<<bit)),None)
        if pivot is None: continue
        result.append(pivot)
        remaining={v if not v&(1<<bit) else v^pivot for v in remaining}
    return result


def parity(x): return x.bit_count()%2


def annihilator(group,n):
    return row_basis({x for x in range(1<<n) if all(not parity(x&y) for y in group)},n)


def punit(a,p):
    a=Fraction(a)
    def split(t):
        k=0
        while t%p==0:
            t//=p
            k+=1
        return k,t
    k,n=split(a.numerator)
    l,d=split(a.denominator)
    return (k-l,n*pow(d,-1,p)%p)


def local_char(u,p,t):
    vu,eu = punit(u,p); vt,et=punit(t,p)
    assert vt==1
    return int(pow((eu*pow(et,-vu,p)) % p,(p-1)//2,p)!=1),vu%2


def global_to_tate(v,p,t,base):
    # base=(a,b,c,d) has Tate e,f in global columns modulo two.
    # A and B transform by evaluating dual global functionals on Tate monomials.
    s=sym4(base,2)
    a=[];b=[]
    for coeff in v:
        f,i=local_char(coeff,p,t)
        a.append(f);b.append(i)
    return pack([sum(s[i][j]*a[i] for i in range(5)) for j in range(5)]
                + [sum(s[i][j]*b[i] for i in range(5)) for j in range(5)])


def direct_images(relation):
    """Enumerate the two mod-four lifts separately and match their mod-eight sums."""
    halves=[]
    for start in (0,5):
        partial={}
        for x in product(range(4), repeat=5):
            signature=tuple(sum(row[start+j]*x[j] for j in range(5)) % 8
                            for row in relation)
            partial.setdefault(signature,set()).add(pack(x))
        halves.append(partial)
    return {a | (b<<5) for key,first in halves[0].items() for a in first
            for b in halves[1].get(tuple((-x)%8 for x in key),())}


def local_two_rank(unit):
    valuation, _ = punit(unit,2)
    odd = unit // (2**valuation)
    return int(odd%8 in (3,7)) | ((valuation%2)<<1) | (int(odd%8 in (3,5))<<2)


def rank(cols):
    pivots={}
    for col in cols:
        while col:
            row=col.bit_length()-1
            if row in pivots: col ^= pivots[row]
            else:
                pivots[row]=col
                break
    return len(pivots)


def integral_relation(p):
    """Clear the odd denominator p^4 in the exact relation (Frobenius first)."""
    def inertia(power, row, col):
        return comb(row,col)*(-2*power)**(row-col) if row >= col else 0
    return [
        [p**4*(int(i==j)-inertia(p,i,j)) for j in range(5)]
        + [int(i==j)*p**i-p**4*sum(inertia(a,i,j) for a in range(p))
           for j in range(5)]
        for i in range(5)
    ]


def v2(x):
    def order(n):
        return (n & -n).bit_length()-1
    return order(abs(x.numerator))-order(x.denominator)


def integral_kernel_lift(relation, residual):
    """Decide R(x+2z)=0 exactly over the 2-adic integers."""
    x=bits(residual,10)
    rows=[[Fraction(a) for a in row]+[-Fraction(sum(a*b for a,b in zip(row,x)),2)]
          for row in relation]
    # Pivot of minimal valuation divides every remaining coefficient in Z_(2).
    # All row operations preserve integral solutions. Once the other variables
    # are chosen, the pivot variable exists exactly when the pivot divides RHS.
    while rows:
        positions=[(v2(a),i,j) for i,row in enumerate(rows)
                   for j,a in enumerate(row[:-1]) if a]
        if not positions:
            return all(row[-1]==0 for row in rows)
        order,i,j=min(positions)
        pivot=rows.pop(i)
        if pivot[-1] and v2(pivot[-1])<order:
            return False
        for row in rows:
            ratio=row[j]/pivot[j]
            row[:]=[a-ratio*b for a,b in zip(row,pivot)]
            del row[j]
    return True


def check_higher_precision(lam):
    # Rows are ordered (A = Frobenius, B = inertia). Their coefficients force
    # A2+A3=0 at 16, and B0=0 at 32, on top of A0=A1=A2=0 at 8.
    r16=local_relation(17,16)
    r32=local_relation(17,32)
    assert r16[4]==[0,0,8,8,0]+[0]*5
    assert r32[0]==[0]*5+[16,0,0,0,0]
    chart={3:(lam,(0,1,1,0)),5:(1/lam,(1,1,1,0)),
           7:(1-lam,(1,0,0,1)),17:(1-lam,(1,0,0,1)),
           43:(1/lam,(1,1,1,0))}
    for p,(t,base) in chart.items():
        relation=integral_relation(p)
        for modulus in (8,16,32):
            finite=local_relation(p,modulus)
            assert all((a-p**4*b)%modulus==0 for ri,rf in zip(relation,finite)
                       for a,b in zip(ri,rf))
        # Check both choices for the complement of the toric line. At these
        # places 34 is a unit except at 17, where -1 is a square.
        a,b,c,d=base
        for frame in (base,(a,b^a,c,d^c)):
            witness=global_to_tate([1,1,1,34,1],p,t,frame)
            assert integral_kernel_lift(relation,witness)
    t,base=chart[17]
    second=global_to_tate([1,2,1,3,1],17,t,base)
    assert second in images(local_relation(17))
    assert sum(a*b for a,b in zip(r16[4],bits(second,10)))%16==8
    print("Witness e3*34 lifts integrally at all five odd bad primes; "
          "(d1,d3)=(2,3) passes mod 8 and fails mod 16 at 17. "
          "The additional row at 32 is B0=0.")


if __name__ == "__main__":
    lam=Fraction(96,215)
    units=[-1,2,3,5,7,17,43]
    data={}
    odd_three = [1,4,32,128,512]
    expected_masks = {3:odd_three, 5:[1,130,4,32,512], 7:odd_three,
                      17:[1,2,4], 43:odd_three}
    for p,want in [(3,5),(5,5),(7,5),(17,7),(43,5)]:
        rel=local_relation(p)
        group=images(rel)
        assert group==direct_images(rel)
        mod_four={n for n in range(1024)
                  if all(sum(a*b for a,b in zip(row,bits(n,10)))%4==0 for row in rel)}
        assert annihilator(group,10)==expected_masks[p]
        if p in (3,7,43):
            assert group==mod_four
        else:
            assert annihilator(mod_four,10)==[1,4]
        assert len(group)==2**want
        print(p, "local dimension",want,"annihilator row masks",annihilator(group,10))
        data[p]=group
    global_rows=[]
    for p,t,base in [(5,1/lam,(1,1,1,0)),(17,1-lam,(1,0,0,1))]:
        G=data[p]
        columns=[global_to_tate([u if j==i else 1 for i in range(5)],p,t,base)
                 for j in (1,3) for u in units]
        ann=annihilator(G,10)
        eqs={pack([parity(z&x) for x in columns]) for z in ann} - {0}
        expected=([u!=-1 for u in units]*2 if p==5 else
                  [u in (3,5,7) for u in units]+[0]*7)
        assert eqs=={pack(expected)}
        global_rows.extend(eqs)
    assert rank(global_rows)==2
    joint=[]
    for j in range(14):
        conditions=pack([int(r>>j)&1 for r in global_rows])
        local=local_two_rank(units[j%7]) << (3*(j//7))
        joint.append(conditions | (local<<2))
    assert rank(joint)==8
    print("Combined remaining dimension 12, image at two dimension 6")
    check_higher_precision(lam)
