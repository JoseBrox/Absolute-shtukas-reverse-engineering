"""Exact 16-letter witnesses for the native adjacent-two-edge no-go.

No external dependencies; the continuous rank/cut argument is in the note.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product

letters=list(product((0,1), repeat=4))
X,Y,Z,W=tuple(zip(*letters))


def singleton(other, sigma, value):
    return tuple(0 if x == sigma and y == value else 1
                 for x,y in zip(X,other))


def split(other, bias):
    return tuple(y if x == bias else 2 for x,y in zip(X,other))


def carried(other, mark):
    return tuple(zip(other,mark))


def determine(finer, coarse):
    fibres={}
    for u,v in zip(finer,coarse):
        if u in fibres:
            assert fibres[u]==v
        fibres[u]=v


def table(f,g):
    c=Counter(zip(f,g))
    return tuple(tuple(c[i,j] for j in sorted(set(g))) for i in sorted(set(f)))


def key(t):
    return min(tuple(sorted(tuple(r[j] for j in perm) for r in t))
               for perm in permutations(range(len(t[0]))))


def sizes(t):
    return sorted(Counter(t).values())


fine_table=key(((4,0,0),(0,4,8)))
merged_table=key(((0,0,4),(4,4,4)))
opposite_table=key(((0,0,4),(0,0,4),(4,4,0)))
disjoint_table=key(((0,4),(4,8)))

edges=(Y,Z)
count=Counter()
for edge,adj in (edges, edges[::-1]):
    for sigma in (0,1):
        C=split(edge,sigma)
        assert sizes(C)==[4,4,8] and sizes(edge)==[8,8]
        assert key(table(C,split(edge,1-sigma)))==opposite_table
        assert key(table(C,split(adj,1-sigma)))==opposite_table
        count["opposite split tables"]+=2
        for tau in (0,1):
            D=split(adj,tau)
            lift=carried(edge,D)
            assert sizes(lift)==[2,2,2,2,4,4]
            determine(lift,C)
            determine(lift,D)
            determine(lift,edge)
            count["carried split refinements"]+=3
            for bit,val in product((0,1),repeat=2):
                U=singleton(edge,bit,val)
                assert sizes(U)==[4,12]
                determine(lift,U)
                count["carried singleton refinements"]+=1
        for val in (0,1):
            fine=singleton(edge,sigma,val)
            merged=singleton(edge,1-sigma,val)
            determine(C,fine)
            assert key(table(fine,C))==fine_table
            assert key(table(merged,C))==merged_table
            assert key(table(merged,split(adj,sigma)))==merged_table
            count["fine/merged own and equal-table checks"]+=3
            for j,k in product((0,1),repeat=2):
                if (j,k)!=(sigma,val):
                    assert key(table(fine,singleton(edge,j,k)))==disjoint_table
                    count["disjoint singleton tables"]+=1
                if j!=sigma:
                    assert key(table(fine,singleton(adj,j,k)))==disjoint_table
                    count["disjoint singleton tables"]+=1

# Degree-at-most-two coefficient comparisons; evaluate at three exact points
# (in fact at four). No floating entropy comparisons are used.
for p in (F(0),F(1),F(2),F(2,5)):
    Uf=(p,p,0,0); Ug=(p,0,p,0)
    Cf=(1,F(1,2),0,0); Cg=(1,0,F(1,2),0)
    By=(0,1,0,0); lift=(1,1,F(1,2),0)
    dot=lambda a,b: sum(x*y for x,y in zip(a,b))
    assert dot(Cf,Cf)==F(5,4) and dot(Cf,Cg)==1
    assert dot(Cf,lift)==F(3,2) and dot(Cg,lift)==F(5,4)
    assert dot(By,Cg)==0 and dot(By,lift)==1
    assert dot(lift,lift)==F(9,4)
    assert dot(Uf,lift)==2*p and dot(Uf,Cf)==F(3,2)*p
    assert dot(Uf,Cg)==p and dot(Uf,Uf)==2*p*p and dot(Uf,Ug)==p*p

# p=1-(3/8)log_2(3)>2/5 iff log_2(3)<8/5.
assert 3**5<2**8
for item,n in sorted(count.items()):
    print(item+':',n)
print("Native coefficient identities and strict rho²>1/3 certified.")
