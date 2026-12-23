from fractions import Fraction as F
from itertools import permutations

def dot(a,b): return sum(x*y for x,y in zip(a,b))
def tr(A): return list(map(list,zip(*A)))
def mul(A,B): return [[dot(a,b) for b in tr(B)] for a in A]
def scale(k,A): return [[k*x for x in a] for a in A]
def add(A,B): return [[x+y for x,y in zip(a,b)]for a,b in zip(A,B)]
def tprod(a,b): return [x*y for x in a for y in b]
def col(a): return [[x] for x in a]
def quad(a,B): return dot(a,[dot(b,a) for b in B])
def det(A):
    A=[list(map(F,a)) for a in A]
    ans=1
    for j in range(len(A)):
        k=next((k for k in range(j,len(A)) if A[k][j]),None)
        if k is None: return 0
        if k!=j: A[k],A[j]=A[j],A[k]; ans=-ans
        ans*=A[j][j]
        for k in range(j+1,len(A)):
            c=A[k][j]/A[j][j]
            A[k]=[u-c*v for u,v in zip(A[k],A[j])]
    return ans
def inv(A):
    n=len(A)
    B=[list(map(F,A[j]))+[F(i==j) for i in range(n)] for j in range(n)]
    for j in range(n):
        k=next(k for k in range(j,n) if B[k][j])
        B[j],B[k]=B[k],B[j]; g=B[j][j]
        B[j]=[x/g for x in B[j]]
        for k in range(n):
            if k!=j:
                g=B[k][j];B[k]=[x-g*y for x,y in zip(B[k],B[j])]
    return [b[n:] for b in B]

lines=[[1,0],[0,1],[1,1]]
squares=[tprod(u,u) for u in lines]
ann=[[F(3,4)*a for a in tprod(u,u)] for u in [[0,1],[1,0],[1,-1]]]
pairs=list(permutations(range(3),2))
for i,j in pairs:
    u,v=lines[i],lines[j]
    axes=[tprod(a,b) for a,b in [(u,u),(u,v),(v,u),(v,v)]]
    assert abs(det(tr(axes)))==1
    assert [dot(ann[i],a) for a in axes]==[0,0,0,F(3,4)]
assert abs(det(tr(squares+[[0,1,0,0]])))==1
print("6 original primitive ordered complements; original three-square image primitive, including at 2")

g=[[1,F(-1,2)],[F(-1,2),1]]
base=[tprod(a,b) for a in g for b in g]
trace_line=sum(inv(g),[])
W=mul(tr([trace_line]),mul([trace_line],base))
ref_proj=scale(F(1,2),W)
assert mul(ref_proj,ref_proj)==ref_proj and quad(trace_line,base)==2
E=[[F(i==j) for i in range(4)] for j in range(4)]
samples=[F(1,2),F(2,3),F(3,4),F(4,5),F(6,7),F(1),F(5,4),F(2)]
for r in samples:
    G=mul(base,add(E,scale(r-1,ref_proj)))
    Gi=inv(G)
    DN=[quad(v,G) for v in squares]
    NN=[quad(n,Gi) for n in ann]
    assert DN==[(1+r)/2]*3 and NN==[(1+1/r)/2]*3
    Gram=mul(squares,mul(G,tr(squares)))
    assert det(Gram)/(DN[0]**3)==27*r/(4*(1+r)**3)
    for i,j in pairs:
        assert dot(ann[i],squares[j])**2/(DN[j]*NN[i])==9*r/(4*(1+r)**2)
lams=[F(0),F(1,7),F(1,2),F(1),F(3),F(120)]
for l in lams:
    r=(1+l)/(1+2*l)
    assert (1+3*l)*r/(1+r)-1/(1+r)-l==0
    assert (1+3*l)/(2*(1+r))-r/(2*(1+r))-l==0
print("48 exact matched squares, 8 exact addition determinants, 12 weighted stationarity coefficients")

def K(q):
    a,b=q
    return [[a,-3*b],[-b,-a]]
R=[[F(-1,2),F(-3,2)],[F(1,2),F(-1,2)]]
Z=[[1,0],[0,-1]]
for J in (R,Z):
    for q in ([1,0],[0,1]):
        jq=[dot(row,q) for row in J]
        assert mul(K(jq),J)==mul(J,K(q))
q=[[F(1),F(0)],[F(-1,2),F(1,2)],[F(-1,2),F(-1,2)]]
I=[[1,0],[0,1]]
# In q-basis (1,i*sqrt(3)), K K* contributes K(1)^2 + K(i*sqrt(3))^2/3.
assert add(mul(K([1,0]),K([1,0])),scale(F(1,3),mul(K([0,1]),K([0,1]))))==scale(2,I)
for i,j in pairs:
    A=add(I,scale(F(1,4),K(q[j])))
    B=add(scale(F(31,28),I),scale(F(2,7),K(q[i])))
    AB=mul(A,B)
    assert AB[0][0]+AB[1][1]==F(15,7)
    assert det(AB)==F(13455,12544)
    assert det(add(I,scale(-1,AB)))==F(-881,12544)
print("4 equivariance and 6 hostile multiplicity-mixing characteristic-polynomial tests")
