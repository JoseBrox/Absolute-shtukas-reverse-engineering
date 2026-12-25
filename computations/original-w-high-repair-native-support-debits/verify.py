from fractions import Fraction as F
from itertools import product

u_max = F(1,8*48000*100000*100)
zi = F(1,16)
i,j = -F(1,5),F(3,8)
g = j-i
assert g == F(23,40)
assert g/14 > F(1,25) and g/4 < F(3,20)
assert F(49,50)**2 + F(3,20)**2 < 1
assert (abs(i)+F(3,20)*11)/F(49,50) < 2
assert 2*F(22,7) < 9 and F(1,3)/9 == F(1,27)
assert F(1,25)/27 == F(1,675)
assert 1/(2*F(22,7)*F(11,4)) > F(23,100)**2
assert zi + u_max/4 < F(1,8)
assert u_max < F(1,1000)
assert F(1,8*675*6144) > u_max/256000
seed_pairs = 0
for a,b in product(range(96),range(64)):
    i0 = -10+(F(1,2)+a)*zi
    j0 = (F(1,2)+b)*zi
    assert -10 < i0 < -4 and 0 < j0 < 4
    gap = j0-i0
    assert 4 < gap < 14
    lam = g/gap
    assert F(1,25)<lam<F(3,20)
    assert (zi+u_max/4) < F(1,8)/lam
    for v in (i0-zi/2-u_max/4,i0+zi/2+u_max/4):
        assert abs(v)<11
        assert abs((v+gap)-j0)+zi/2 < F(1,8)/lam
    seed_pairs += 1
assert seed_pairs==6144

# Independent algebra controls over finite fields; not native W tables.
def rk(columns,p):
    basis={}
    for col in columns:
        a=list(col)
        for k in range(len(a)):
            if not (a[k] % p):continue
            if k not in basis:
                b = pow(a[k] % p,-1,p)
                basis[k] = [x*b%p for x in a]
                break
            c=a[k]
            a=[(x-c*y)%p for x,y in zip(a,basis[k])]
    return len(basis)

def n_meet(gens,keep,p):
    return rk(gens,p)-rk([tuple(x for x,t in zip(a,keep) if not t) for a in gens],p)

K_options = (((1,1,0),(0,1,1)),((1,1,1),(1,0,0)),((0,1,1),(0,1,0)))
B_options = (((1,1,0),(0,1,1)),((1,1,1),(1,0,0)),((1,0,0),(0,0,1)))
scores_x=(2,4,8)
scores_y=(0,2,5)
splits=0
for p,ks,bs,H,R,off in product((2,3,7),K_options,B_options,(2,4),(4,6,8),(-1,1,3)):
    if R<=H: continue
    M=R-off
    columns=[tuple(x*y for x in a for y in b) for a in ks for b in bs]
    keep=tuple(x>=H and x-y>=off for x,y in product(scores_x,scores_y))
    rW=n_meet(columns,keep,p)
    a=n_meet(ks,tuple(x>=H for x in scores_x),p)
    b=rk(bs,p)
    l=rk([tuple(y0 for y0,s in zip(b0,scores_y) if s>M) for b0 in bs],p)
    q=sum(x>R for x in scores_x)
    for x,y in product(scores_x,scores_y):
        if x-y>=off and y>M: assert x>R
    assert rW <= a*(b-l)+q*l
    splits+=1

paid=0
for p,h in product((2,3,5,7),range(1,6)):
    j=h-(p==2)
    assert len({2*x % p**h for x in range(p**h)})==p**j
    for detector in (1,2,3,4,6,9,10,14):
        assert len({2*detector*x % p**h for x in range(p**h)})==len({detector*x % p**j for x in range(p**j)})
        paid+=1

print(f"EH native fixed-receiver constants: {seed_pairs} exact grid-pair guards")
print("EH linear debit denominator: 8*675*6144; strict improvement on the actual width range")
print(f"EH full-cut split algebra controls: {splits}; paid coefficient-two controls: {paid}")
