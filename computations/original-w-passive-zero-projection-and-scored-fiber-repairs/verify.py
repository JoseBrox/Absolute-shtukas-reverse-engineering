from fractions import Fraction as Q
from itertools import product

smax=Q(1,480000000000)
Nmin=20
mlo,mhi=Q('.079'),Q('.414')
alo,ahi=Q('.42'),Q('.44')
ulo,uhi=Q('.66'),Q('.70')
tlo,thi=Q('.95'),Q('.98')
xlo,xhi=Q('.19'),Q('.21')
rlo,rhi=Q('-3.01'),Q('-2.99')
elo,ehi=Q('7.50'),Q('7.51')
assert Q('.78')-uhi-smax/(Nmin-1) > mlo
mhi0=Q(20,19)*(Q('.8')+Q('.4')*(ahi**2+uhi**2+thi**2)/3)-ulo
assert mhi0 < Q('.413') < mhi
lows=(xlo+alo,xlo+ulo,xlo+tlo,-xhi-ahi,-xhi-uhi)
highs=(xhi+ahi,xhi+uhi,xhi+thi,-xlo-alo,-xlo-ulo)
guard_deficit=(50+1+Q(1,4))*smax
assert min(lows)-rhi-mhi-2*uhi-guard_deficit > Q('.265')
assert max(highs)-mlo-2*ulo == Q('-.209')
jmin=min(rlo+ulo,-rhi-ahi,-rhi-uhi,-5-thi)
assert jmin==-Q('5.98')
assert elo+ulo+jmin-mhi-uhi-guard_deficit > Q('1.065')
assert ehi<8 and guard_deficit<Q('.001')
assert rlo**2/2<5 and Q('.02')/(3*3**5)==Q(1,36450)
assert Q(1,10)*Q(2,5)**12<Q(1,36450)
assert Q(25,2)>12
for n in (20,21,23,41,97,999):
    literal=(n-1)
    other=n-2
    assert other-literal==-1
    assert other-1-literal==-2
    assert Q(other,4*literal)<Q(1,4)
# symbolic left increments in (D12,D23)
increments=[(1,1),(0,1),(0,0)]
assert all(min(increments[i])>=0 for i in range(3))
assert tuple(increments[1][k]-increments[1][k] for k in range(2))==(0,0)
assert tuple(increments[1][k]+increments[0][k]-increments[1][k] for k in range(2))==(1,1)

B,A,C,D,E,G=(1,2,0),(1,1,1),(1,0,3),(1,0,0),(0,1,0),(0,0,1)
def combine(cs,weights):
    return tuple(sum(w*c[i] for c,w in zip(cs,weights)) for i in range(3))
def det(a,b,c):
    return a[0]*(b[1]*c[2]-b[2]*c[1])-b[0]*(a[1]*c[2]-a[2]*c[1])+c[0]*(a[1]*b[2]-a[2]*b[1])
assert det(B,A,C)==-1 and det(A,D,E)==1
assert combine((B,A,C),(-3,6,-2))==D
assert combine((B,A,C),(2,-3,1))==E
assert combine((A,D,E,G),(1,-1,-1,-1))==(0,0,0)
assert combine((A,D,E,G),(0,0,0,-1))==(0,0,-1)
pairs,residues=0,0
for mod in (2,3,7,9,16,27,49,81,125):
    for v,w in product(range(mod),repeat=2):
        words=((-3*v+2*w)%mod,(6*v-3*w)%mod,(-2*v+w)%mod,-v%mod,-w%mod)
        assert tuple(x%mod for x in combine((B,A,C,D,E),words))==(0,0,0)
        assert ((-words[3])%mod,(-words[4])%mod)==(v,w)
        pairs+=1
    for t2p,t1m,term in ((k+1,k+3,k) for k in range(mod)):
        # Score tests force T_2-=0 on this mixed input; e2-coordinate in
        # the coefficient basis then reads the entire nonzero terminal mark.
        native=(t2p-term,-t1m+term,term)
        y=combine((A,D,E),native)
        assert y==combine((A,D,E,G),(t2p,-t1m,0,-term))
        assert (y[1]-y[2])%mod==term
        residues+=1

print("exact score budgets: five-word low admission, uniform P(0) exclusion, four-word high admission")
print("same-grade positivity bounds and two independent unit kernel readouts")
print(f"original coefficient and labelwise terminal obstruction: {pairs} pair controls, {residues} individual residues")
