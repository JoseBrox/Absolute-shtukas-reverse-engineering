from fractions import Fraction as F
from itertools import product

e1, e2, e3 = (1, 0, 0), (0, 1, 0), (0, 0, 1)
b1, b2, b3 = (1, 2, 0), (1, 1, 1), (1, 0, 3)

def tensor(*xs):
    out = (1,)
    for x in xs:
        out = tuple(a*b for a, b in product(out, x))
    return out

# Literal active i, fixed terminal j, variable k, fixed l, rest, left1.
words = [tensor(b3, e3, c, b1, b2, e1) for c in (e1, e2, b1)]
assert tuple(a+2*b for a, b in zip(words[0], words[1])) == words[2]
def unit_read(w, k):
    return w[sum(j*3**(5-i) for i,j in enumerate((0,2,k,0,0,0)))]
assert tuple(tuple(unit_read(w, k) for k in (0, 1)) for w in words) == ((1,0),(0,1),(1,2))
print("three original tighter full words: integral relation, primitive axes")

# Coordinates S, X, a, u, t; compare to the selected old extra 3+ at k.
act = (2, 0, 1, 0, 1)
k2 = (0, -2, 0, -1, -1)
l1 = (0, 0, 1, -1, 0)
assert tuple(map(sum, zip(act, k2, l1))) == (2, -2, 2, -2, 0)
F_center = F(20,19)*(F(4,5)+F(2,15)*sum(F(i,100)**2 for i in (44,70,98)))-F(66,100)
assert F_center < F(413,1000)
gain = 2*(F(95,100)-F(414,1000))+2*(F(42,100)-F(70,100))
assert gain == F(512,1000) > F(4,48000*100000*100)
# Left slacks relative to L3. Coefficients of D12,D23 on three words.
assert (0,-1)[0]+(1,0)[0] == 1
assert tuple(sum(t) for t in zip((0,-1),(1,0),(0,0))) == (1,-1)
assert tuple(sum(t) for t in zip((0,-1),(1,0),(1,0))) == (2,-1)
print("same actual DP patch: strict right gain and true left margins")

for a, b, j in product(range(1,7), range(1,7), range(-5,6)):
    A,B,C = F(a,4),F(b,4),F(j,8)
    if A*B <= C*C:
        continue
    D = A+4*B+4*C
    assert (D-1)+(A-1)-2*(B-1) == 2*(A+B+2*C)>0
for k in range(1,100):
    C = -F(k-1,k+1)
    assert 4+4*C == F(8,k+1) and 1-C == k*(1+C)
print("actual-mark norm identity and sharp conditioned comparison")

for a,b,c in product(range(1,10), repeat=3):
    G2, alt = F(b), F(a+c,4)
    t = alt/(G2+alt)
    q = G2*t*t+alt*(1-t)*(1-t)
    assert q == 1/(1/G2+1/alt) < G2
assert 1/(1+4/F(2)) == F(1,3)
M = ((2,2),(2,5))
P = ((F(5,6), F(-2,6)),(F(-2,6),F(2,6)))
assert tuple(tuple(sum(M[i][k]*P[k][j] for k in range(2)) for j in range(2)) for i in range(2)) == ((1,0),(0,1))
print("selected three-word parallel sum contracts the literal quotient")
