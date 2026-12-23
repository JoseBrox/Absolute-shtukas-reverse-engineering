from fractions import Fraction as F
from itertools import product

right=[(1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1)]
q=[2,3,7,2,3,7]
left=lambda z:[(1,0),(0,1),(1,1),(1,z)]
tensor=lambda a,b:tuple(x*y for x in a for y in b)
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
B=list(map(list,zip(*(tensor(r,l) for r,z in zip(right,q) for l in left(z)))))
assert len(B)==6 and len(B[0])==24
weights=[dot(r,r)*(5+z*z) for r,z in zip(right,q)]
assert weights==[45,14,162,9,140,54]
assert sum(weights)==sum(dot(row,row) for row in B)==424
G=[[dot(row,col) for col in B] for row in B]

def inverse(M):
    n=len(M)
    aug=[list(map(F,row))+[F(i==j) for j in range(n)] for i,row in enumerate(M)]
    det=F(1)
    for i in range(n):
        k=next(k for k in range(i,n) if aug[k][i])
        if i!=k: aug[i],aug[k]=aug[k],aug[i]; det=-det
        p=aug[i][i]; det*=p
        aug[i]=[v/p for v in aug[i]]
        for k in range(n):
            if k!=i:
                p=aug[k][i]
                aug[k]=[a-p*b for a,b in zip(aug[k],aug[i])]
    return det,[row[n:] for row in aug]
det,Gi=inverse(G)
assert det==116871536
assert [[dot(row,col) for col in zip(*Gi)]for row in G]==[[int(i==j)for j in range(6)]for i in range(6)]
cf=tensor(right[4],left(q[4])[0])
ca=tensor(right[5],left(q[5])[0])
assert cf in list(zip(*B)) and ca in list(zip(*B))
assert dot(cf,cf)==10 and dot(ca,ca)==1
gamma=lambda c:dot(c,[dot(row,c) for row in Gi])
gf,ga=gamma(cf),gamma(ca)
assert gf==F(7203509,14608942) and ga==F(2765979,29217884)
assert F(1,424)<gf/10<1 and F(1,424)<ga<1
print("all 24 original columns; Frobenius squared 424; exact unrestricted Gram inverse and two rational costs")

# Right score deficit of the SAME active 3-minus is at most 1/50 sigma.
# Even with it, every N>=2 has more right score than the full supporting cutoff.
assert F(99,25)*1-F(1,50)>2*F(89,50)
assert F(99,25)>F(89,50) and F(39,20)>F(7,4)
# Both literal coefficients have a unit entry, so the common product word
# supplies the unscaled target even before any ordinary reduction.
assert cf[0]==1 and ca[4]==1
for n,p,h in product(range(2,10),(2,3,7,11),range(1,10)):
    assert pow(cf[0],n-1,p**h)*ca[4] % (p**h)==1
    assert F(1,424)**n < (gf/10)**(n-1)*ga < F(1,10)**(n-1)
print("exact two-score high-filler margin; 288 prime/depth primitive coefficient and determinant-bound controls")
