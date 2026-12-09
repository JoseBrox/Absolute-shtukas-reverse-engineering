from itertools import combinations, product
from math import prod

def val(n,p,cap):
    if n==0: return cap
    j=0
    while j<cap and n%p==0:
        n//=p
        j+=1
    return j

def general_cost(p,r,points):
    todo=list(points)
    nodes=[]
    cost=r
    while todo:
        t=min(todo,key=lambda t:sum(val(t-u,p,r) for u in nodes))
        v=sum(val(t-u,p,r) for u in nodes)
        z=sum(val(u,p,r) for u in nodes)
        cost=min(cost,max(0,r-v)+z)
        nodes.append(t)
        todo.remove(t)
    return min(cost,sum(val(u,p,r) for u in nodes))

def attainable(p,r,points):
    # Mod p^r, every point is in pZ/p^r, so terms of degree >=r vanish.
    M=p**r
    attainable=set()
    for c in product(*(range(p**(r-j)) for j in range(1,r))):
        vals={sum(a*pow(x,j+1,M) for j,a in enumerate(c))%M for x in points}
        if len(vals)==1: attainable.add((-vals.pop())%M)
    return attainable

cases=0
for p,r in ((3,2),(3,3),(3,4),(5,2),(5,3)):
    M=p**r
    universe=list(range(p,min(M,10*p+1),p))
    for n in range(1,min(4,len(universe))+1):
        for nodes in combinations(universe,n):
            c=general_cost(p,r,nodes)
            assert attainable(p,r,nodes)==set(range(0,M,p**c)),(p,r,nodes,c)
            distinct=len(set(x//p%p for x in nodes))==len(nodes)
            if distinct: assert c==min(r,sum(val(x,p,r) for x in nodes))
            cases+=1
print(cases)
