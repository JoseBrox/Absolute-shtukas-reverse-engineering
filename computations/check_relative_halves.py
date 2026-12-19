"""Exact monic lane arithmetic for the named d-only relative optimizer."""
from itertools import product

TABLE = {
 2: ((2,4,11,16,16),(0,2,8,15,16),(0,4,11,14,14),
     (0,2,9,14,14),(0,0,6,13,14),(0,4,11,14,14),
     (0,0,2,7,7),(0,0,0,6,7),(0,0,4,7,7),(3,5,6,6,6),(0,7,8,8,8)),
 3: ((2,4,6,6,6),(0,0,2,4,6),(0,0,6,6,6),
     (0,)*5,(0,)*5,(0,)*5,(0,)*5,(0,)*5,(0,)*5,(3,5,5,10,12),(0,1,5,10,12)),
}

def plus(mask,n):
    return [v+n for v in mask]

def relative_ideal(p,k):
    return [p*int(j<k) for j in range(7)]

def sat_ideal(k):
    return [max(0,(k-j+6)//7) for j in range(7)]

def length(cut,mask):
    return sum(max(0,c-v) for c,v in zip(cut,mask))

def models(p,h):
    half=[2,2,2,2,2,1,1] if p==2 else [3]*7
    return [
        ([h]*7, relative_ideal(p,4), relative_ideal(p,5), [p]*7, half),
        ([max(0,h-(p*j)//7) for j in range(7)], relative_ideal(p,4),
         relative_ideal(p,5), [p]*7, half),
        ([h]*7, sat_ideal(4*p), sat_ideal(5*p), sat_ideal(7*p),
         sat_ideal(10 if p==2 else 21)),
    ]

for p,h in product((2,3),range(1,9)):
    double = int(p==2)
    result = [[] for _ in range(4)]
    for variant,(cut,short,long,total,half) in enumerate(models(p,h)):
        four = plus(half,2*double)
        x,m,z = [length(cut,J) for J in (short,half,four)]
        result[0].append(length(cut,long)-z)
        result[1].append(m-z)
        result[2].append(length(cut,plus(half,double))-z)
        result[3].append(x+m)
        finite_colon=[max(min(a,c),max(0,min(b,c)-double))
                      for c,a,b in zip(cut,long,total)]
        ghosts = length(cut,finite_colon)-m
        assert ghosts == 2*int(p==2 and (h,variant) in ((1,0),(2,1)))
        assert length(cut,plus(finite_colon,double)) == length(cut,plus(half,double))
    ob, ah, at, graph = result
    actual = ob+ah+at+[graph[0]-graph[1],graph[2]-graph[1]]
    assert actual == [n[min(h-1,4)] for n in TABLE[p]], (p,h,actual)

# Z=(w²x4+x5)/(1+w²), with only a long observed normalized input.
for p,cval,sat_exp,first in [(2,2,24,(3,4)),(3,1,22,(2,4))]:
    clocks=[]
    for variant in (0,1):
        outcomes=[]
        for h in range(1,9):
            cut,_,_,_,half=models(p,h)[variant]
            outcomes.append(cval<min(cut[5],plus(half,2*int(p==2))[5]))
        clocks.append(outcomes.index(True)+1)
    assert tuple(clocks)==first
    _,_,_,_,M=models(p,8)[2]
    assert sat_exp//7 >= plus(M,2*int(p==2))[sat_exp%7]

print("176 obstruction, ambiguity, and transport lengths verified; native/image clocks differ.")
