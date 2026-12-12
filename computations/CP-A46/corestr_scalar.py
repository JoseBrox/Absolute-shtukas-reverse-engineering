"""Small left-kernel for the scalar compact-support problem over Q(sqrt(lambda))."""
from mixed import *
# H = c divisible4. The integral divided row exists on H.
# For the pairing at mod32 use x=2 beta, so t8 beta is needed mod16.
# Check the entire mixed lattice action and t8 on the mod32 quotient.
N0=np.array([4,32,32,16,16])
I=np.array([0,0,0,1,0],dtype=np.int64)
# Entire ambient group for beta restricted H, using its original six
# radicals with both actual octic phases. The k coordinates vary by
# the six step translations.
G=[g for g in product(range(32),repeat=4) if g[0]%2 and g[1]%2==0 and g[2]%4==0 and g[3]%4==1]
# Scaled lattice; t8 beta mod16 can be tested using the group of all
# section values and six translation values modulo the scalar's kernel.
S=set()
for g in G:
 x=beta(g,step_eps(g,3));assert np.all(x%P==0);S.add(tuple(x//P%16))
st=[2,8,8,1,1,1]
for j in range(6):
 k=np.zeros(6,dtype=np.int64);k[j]=st[j];x=beta((1,0,0,1),k);assert np.all(x%P==0);S.add(tuple(x//P%16))
S=np.array(sorted(S),dtype=np.int64)
print('scalar section/translation generators of image span',len(S))
# Need t8 row modulo16 in scaled coordinates. Since c is divisible4,
# perturbation from any mod32 lift has zero pairing against beta(H).
def t8(g):
 a=(rho(g,128)[3]-I)*P
 assert np.all(a%8==0)
 return (a//8)%16
# full action mod32 lifts checked for all four independent mod32 directions
# as right coset multiplication by 1+32E (these generate mod128 kernel).
ker=[(33,0,0,1),(1,32,0,1),(1,0,32,1),(1,0,0,33)]
for g in G:
 assert np.all(t8(g)*(N0//P)%16==0)
 for h in ker:assert np.all(S@(t8(mm(g,h,128))-t8(g))%16==0)
J=[g for g in G if not np.any(S@t8(g)%16)]
print('H size',len(G),'J size',len(J),'index over Q',32768//len(J),'over K',len(G)//len(J))
print('J residues b',sorted({g[1] for g in J}),'c',sorted({g[2] for g in J}),'a8',sorted({g[0]%8 for g in J}),'d8',sorted({g[3]%8 for g in J}))
assert set(J)=={g for g in G if g[1]%16==0 and g[2]%8==0 and g[0]%8 in (1,7)}
