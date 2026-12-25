from fractions import Fraction as Q
from itertools import product
from math import factorial

q=Q
s=q(1,48000*100000*100)
zeta=q(49,8)*s
w=q('.2')
alo,ahi=q('.42'),q('.44')
ulo,uhi=q('.66'),q('.70')
tlo,thi=q('.95'),q('.98')
eupper=sum(q(1,factorial(j)) for j in range(7))+q(1,5040)/(1-q(1,8))
assert eupper<q('2.72')<q('1.65')**2
assert q(44,7)<q('2.51')**2 and q(7,11)>q('.79')**2
assert 1/(q('2.51')*q('1.65'))>q('.24')
alpha=q('.79')+q('.24')*(alo*alo+ulo*ulo+tlo*tlo)/3
assert alpha==q('.91116')
fbound=alpha-q('.01')-uhi-q(5,4)*s/19
assert fbound>q('.20')
assert thi-ulo-w+zeta<q('.121')<w
assert w+2*q('.20')+ulo-thi-zeta>q('.279')>w
assert zeta<w and -uhi+alo<0 and -ulo+ahi<0 and -tlo+ahi<0
f=q('.20')
hupper=(f+alo,-f-alo,-f-ulo,-f-tlo)
assert all(x<hupper[0] for x in hupper[1:])
assert 2*q('-.35')+q('.95')+0==q('.25')
assert q('.95')-q('.5')==q('.45')
assert q('.035')+q('.076')-2*q('.064')==q('-.017')
assert q('.035')+2*q('.076')-3*q('.064')==q('-.005')
guard=4*s
assert -w+(6-q(2,16)-q(1,2))*s+2*alo>guard
assert -w+(6-q(2,16)-q(1,2))*s+ulo+alo>guard
for n in (20,33,99,601):
    assert (n-3)-(n-1)==-2
    assert (n-4)-(n-1)==-3
print("exact native score bounds: helper and left releases, disjoint earlier k strips")

B,A,C,D,E,G=(1,2,0),(1,1,1),(1,0,3),(1,0,0),(0,1,0),(0,0,1)
names=(B,A,C,D,E,G)
dot=lambda u,v:sum(x*y for x,y in zip(u,v))
b2=(6,-3,-2)
b3=(-2,1,1)
e3=(0,0,1)
def read(r):
    return tuple(dot(r,c) for c in names)
# The correct dual beta_1 is obtained by subtracting the beta_2 and
# beta_3 rows from the coefficient first-coordinate functional, since
# all three original plus columns have first coordinate one.
b1=tuple(x-y-z for x,y,z in zip((1,0,0),b2,b3))
assert read(b1)==(1,0,0,-3,2,1)
assert read(b2)==(0,1,0,6,-3,-2)
assert read(b3)==(0,0,1,-2,1,1)
assert read(e3)==(0,1,3,0,0,1)
assert all(-3*b+6*a-e==2*c for b,a,e,c in zip(B,A,D,C))
assert tuple(b-e for b,e in zip(B,D))==tuple(2*x for x in E)
classes=(1,2,3,1,2,3)
count=0
for n in range(1,6):
    for slots in product(range(6),repeat=n):
        for k in range(6):
            if read(b3)[k]==0: continue
            one=sum(classes[z]==1 for z in slots)
            three=sum(classes[z]==3 for z in slots)
            lp=q('.035')+(1+(classes[k]==1)+one)*q('.076')-(1+(classes[k]==3)+three)*q('.064')
            if all(read(e3)[z] for z in slots) and lp>=0:
                if k==3 and 2 in slots:  # index 3 = actual 1-
                    assert slots.count(2)==1 and all(z in (1,2) for z in slots)
                    assert (read(b3)[k]*3)%6==0
                else:
                    assert k in (3,4) and 2 not in slots
                    if k==4: assert 5 not in slots
                count+=1
            if all(read(b2)[z] for z in slots) and lp>=0 and k==2:
                assert 3 in slots and read(b2)[3]%6==0
                count+=1
print(f"two original row readers, exact signed recipe and {count} finite label controls")

rc=0
for p,h in product((2,3,5,7),(1,2,3)):
    pmod=p**h
    for v in range(pmod):
        gate=(2*v)%pmod==0
        assert gate == (v==0 if p!=2 else v%(pmod//2)==0)
        assert all((-3*b+6*a-e)*v%pmod==0 for b,a,e in zip(B,A,D))==gate
        assert all((b-e)*v%pmod==0 for b,e in zip(B,D))==gate
        rc+=1
print(f"patched marked full-output test, last dyadic layer: {rc} exact residue controls")
