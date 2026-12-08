"""Exact truncations of the rational-iteration germ G=t+G(P)."""
def mul(a,b,n):
    z=[0]*n
    for i,x in enumerate(a[:n]):
        if x:
            for j,y in enumerate(b[:n-i]):z[i+j]+=x*y
    return z

def subst(a,b,n):
    out=[0]*n;one=[1]+[0]*(n-1)
    for c in a[:n]:
        out=[x+c*y for x,y in zip(out,one)]
        one=mul(one,b,n)
    return out

def check(A,d,n):
    P=[A if i>0 and i%d==0 else 0 for i in range(n)]
    t=[0,1]+[0]*(n-2);v=t[:];G=[0]*n
    while any(v):
        G=[x+y for x,y in zip(G,v)]
        v=subst(P,v,n)
    assert G==[x+y for x,y in zip(t,subst(G,P,n))]
    H=t[:]
    for i in range(2,n):H[i]=subst(H,P,n)[i]
    assert G==H and all(x>=0 for x in G)

if __name__=='__main__':
    count=0
    for A in (2,6,30,210):
        for d in range(2,7):
            check(A,d,33);count+=1
    print(f'{count} exact integral iteration and functional-equation checks through degree 32.')
