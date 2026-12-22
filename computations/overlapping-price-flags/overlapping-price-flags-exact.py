"""Exact check of the original three-site overlap. Python 3 + SymPy. Actual c,x,z,C frame.
Checks all source operators on 125 physical coordinates for d=2,14.
No modular rank substitute for the ordinary lattice equality."""
from itertools import product, permutations
from sympy import Matrix, eye
from sympy.matrices.normalforms import hermite_normal_form

words=list(product(range(5),repeat=3))
at={a:i for i,a in enumerate(words)}
C0,C1,c,x,z=range(5)
DIMS=(C0,C1)
def E(a):
    w=[0]*125;w[at[tuple(a)]]=1
    return Matrix(w)
def add(a):
    return sum(a,Matrix.zeros(125,1))
def S(d):
    F=[];ex=[]
    # ex=(J12 exponent,J23 exponent, H exponent/None)
    for mask in product((False,True),repeat=3):
        slots=[i for i in range(3) if mask[i]]
        if len(slots)<=1:
            for a in product(*[(c,x,z) if q else DIMS for q in mask]):
                F.append(E(a));ex.append((0,0,0))
        elif len(slots)==2:
            i,j=slots
            l=3-i-j
            for b in DIMS:
                refl=[]
                for u,v in product((c,x,z),repeat=2):
                    a=[b]*3;a[i],a[j]=u,v
                    if {u,v}=={x,z}:
                        refl.append(E(a))
                    else:
                        F.append(E(a));ex.append((0,0,0))
                F.extend([sum(refl,Matrix.zeros(125,1)),refl[0]])
                ex.extend([(0,0,0),(int((i,j)==(0,1)),int((i,j)==(1,2)),1)])
        else:
            for a in product((c,x,z),repeat=3):
                if x not in a or z not in a:
                    F.append(E(a));ex.append((0,0,0))
            ee={};P=[];Q=[]
            for i,j in permutations(range(3),2):
                a=[c]*3;a[i],a[j]=z,x
                ee[i,j]=E(a)
            for i in range(3):
                a=[x]*3;a[i]=z;P.append(E(a))
                a=[z]*3;a[i]=x;Q.append(E(a))
            B=[add(ee[i,j] for j in range(3) if j!=i)+d*P[i] for i in range(3)]
            CC=[]
            for k in range(3):
                i,j=[l for l in range(3) if l!=k]
                CC.append(-ee[i,j]-ee[j,i]+d*(Q[k]-P[i]-P[j]))
            W=add(P)-add(Q)
            F.extend([-B[0],-(B[0]+B[1]),*CC,W,ee[0,1]-B[0],add(P),P[0],P[2],Q[0],Q[2]])
            ex.extend([(1,0,1),(0,1,1)]+[(0,0,0)]*4+[(0,0,None)]*2+
                      [(1,0,None),(0,1,None),(1,0,None),(0,1,None)])
    return Matrix.hstack(*F),ex
def ten(a,b):
    return [x*y for x in a for y in b]
def col(w):
    a,b,c=w
    return ten(ten(a,b),c)
def actual(d,kind):
    std=[list(a) for a in eye(5).tolist()]
    h=[0,0,1,d,0]
    w=[0,0,0,-1,1]
    U=[[std[i] for i in [C0,C1,c,x]],[std[C0],std[C1],h,w],[std[i] for i in [C0,C1,c,z]]]
    W={'J12':lambda a,b,c:a==b,'J23':lambda a,b,c:b==c,'H':lambda a,b,c:a==b==c}[kind]
    return Matrix([col(w) for a,b,c in product(range(3),repeat=3) if W(a,b,c)
                        for w in product(U[a],U[b],U[c])]).T

from collections import Counter
for d in (2,14):
    F,e=S(d)
    det=F.det(method='domain-ge')
    assert abs(det)==1
    Finv=F.inv()
    for j,k in enumerate(('J12','J23','H')):
        B=Finv*actual(d,k)
        sel=[]
        for i,Ei in enumerate(e):
            ei=Ei[j]
            if ei is None:
                assert all(x==0 for x in B.row(i))
            else:
                row=[x/d**ei for x in B.row(i)]
                assert all(x.is_Integer for x in row)
                sel.append(row)
        assert hermite_normal_form(Matrix(sel))==eye(len(sel))
    print(d,'det(frame)=',det,'axis types (J12,J23,H):',Counter(e))

# Native CP105 exact residual padding: all 3^4 marked-name choices, all
# branches for up to 6 free A slots, five genuine C slots, and all four
# original predicate subsets. Source outputs C0,C1 appear in every arm.
checks=[0,0,0,0]
scores=[0]
for k in range(7):
    for a,r1,r2,r3 in product((-1,0,1),repeat=4):
        for core in scores:
            need=-a-(r1+r2+r3)-core
            assert -5<=need<=5
            labels=[1 if need>=0 else -1]*abs(need)+[0]*(5-abs(need))
            shared=core+r1+r2+r3+sum(labels)
            assert shared+a==0 and len(labels)==5
            for z0,pred in enumerate([True,r1==r2,r2==r3,r1==r2==r3]):
                checks[z0]+=int(pred)
    scores=[s+a for s in scores for a in ((-1,-1,0) if s>=0 else (0,0,1))]
    assert set(scores)<=set((-1,0,1))
print('exact original pad checks across unrestricted / equality-12 / equality-23 / joint:',checks)

# Check the chosen pairing's actual subgroup length directly from its
# products of disjoint cyclic coordinates on a representative rare block;
# e+t has order max of its two cyclic orders. No search over mixed lifts
# is needed for necessity in the proof.
counts=0
for h,v in product(range(1,9),range(3)):
    for q in range(51):
        for S in ('I','Praw','M'):
            free=[]
            for e,r in [(1,1),(1,0),(0,1),(0,0)]:
                mult=(4 if e else 2)*(1 if r else 24)
                l=h if S=='I' else max(0,h-(e+(r if S=='M' else 0))*v)
                free.extend([l]*mult)
            tors=[min(v,max(0,h-(r if S=='M' else 0)*v))
                  for r in range(2) for _ in range(2*(1 if r else 24))]
            assert free==sorted(free) and tors==sorted(tors,reverse=True)
            unpaired=tors[q:]
            chosen=sum(free[len(unpaired):])+sum(tors[:q])+sum(max(a,b) for a,b in zip(free,unpaired))
            assert chosen==sum(sorted(free+tors,reverse=True)[:150+q])
            E=sum(free)+sum(tors)-chosen
            assert E==sum(min(a,b) for a,b in zip(free,unpaired))
            if S=='I':assert E==(50-q)*min(v,h)
            if S=='Praw':assert E==(50-q)*min(max(0,h-v),min(v,h))
            counts+=1
print('exact cyclic gain arithmetic on literal paired slots:',counts)
