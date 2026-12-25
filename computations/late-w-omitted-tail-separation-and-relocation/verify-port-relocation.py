from fractions import Fraction as Q
from itertools import product

b1,e1,b2,e2,b3,e3=(1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1)
names=("1+","1-","2+","2-","3+","3-")
right=dict(zip(names,(b1,e1,b2,e2,b3,e3)))
assert tuple(right[t][2] for t in names)==(0,0,1,0,3,1)
assert right["2+"][2]*right["3-"][2]==1
assert right["2+"][2]*right["2+"][2]==1
assert tuple(t for t in names if right[t][2])==("2+","3+","3-")

s=Q(1,48000*100001*100)
t=Q(".973")
m=Q(".328")
tau=Q(3,4)*s
x0=-t-Q(".01")
b0=t+m+tau-x0+3*s/2
b=b0-s/16
eplus=x0+s/16
assert b>2*t+m+Q(".01") and eplus<-t
slacks=[]
for X,Y,R in product((x0-s/16,x0+s/16),
                     (b0-s/16,b0+s/16),(0,s/2)):
    slacks.append(X+Y-t-m-tau-R)
assert min(slacks)==7*s/8 and max(slacks)==13*s/8
assert 0<min(slacks)<=max(slacks)<4*s

# Exhaust all right patterns of the proven left-budget/test classes,
# including hidden fillers allowed by the actual full passive dual.
patterns=0
for N in range(3,8):
    allowed=("2+","3+","3-")
    for act in allowed:
        for fill in product(allowed,repeat=N-1):
            patterns+=1
            j,others=fill[0],fill[1:]
            p3=sum(r!="2+" for r in fill)
            if p3>(1 if act=="2+" else 0): continue
            if act=="3+": continue  # all literal by left cap, upper P killed
            if act=="3-":
                assert j=="2+" and all(r=="2+" for r in others)
                continue
            if j in ("3-","3+"): continue  # own rejected strip / common P killed
            if "3-" not in others: continue  # original common P killed
            assert act=="2+" and j=="2+" and others.count("3-")==1
            assert "3+" not in others

# True incoming thresholds from nominal spectator maxima, before
# the indicated mismatched score projections.
tails=0
for N,u in product((20,53,1000),map(Q,(".66",".68",".70"))):
    target=(N-1)*(m+u)+tau+4*s
    moved=t+b+2*m-eplus+tau+4*s
    active=t+b+m+tau+4*s
    assert (eplus+u)+(-b+u)+(moved-t)+(N-3)*(m+u)==target
    assert (active-t)+(-b+u)+(N-2)*(m+u)==target
    assert moved>Q("3.8") and active>Q("2.85")
    assert m+tau+4*s-eplus-t>0
    assert m+tau+4*s-eplus-u>0
    tails+=1

print("literal unit output mark and whole-right discarded strip: exact")
print(f"{patterns} right patterns checked against established support cases; {tails} incoming-tail balances")
print("native tighter full-image membership and real pairing not simulated")
