"""Exact local tests for the stable log-tangent and reduced motion lattices.

Uses integer/Fraction arithmetic only. Tests the cluster-coordinate bases
and images under every prefix of a flag, not the global slope inequality.
"""
from fractions import Fraction as Q
from itertools import combinations
from random import Random


def val(x,p):
    x=Q(x)
    if not x:return float('inf')
    def v(n):
        n=abs(n); k=0
        while n%p==0:n//=p;k+=1
        return k
    return v(x.numerator)-v(x.denominator)


def rank(A,p):
    if not A:return 0
    A=[[Q(x).numerator*pow(Q(x).denominator,-1,p)%p for x in row] for row in A]
    r=0
    for j in range(len(A[0])):
        k=next((k for k in range(r,len(A)) if A[k][j]),None)
        if k is None:continue
        A[k],A[r]=A[r],A[k]; c=pow(A[r][j],-1,p)
        A[r]=[c*x%p for x in A[r]]
        for i in range(r+1,len(A)):
            z=A[i][j]; A[i]=[(x-z*y)%p for x,y in zip(A[i],A[r])]
        r+=1
        if r==len(A):break
    return r


def det(A):
    A=[list(map(Q,row)) for row in A]; d=Q(1)
    for i in range(len(A)):
        k=next((k for k in range(i,len(A)) if A[k][i]),None)
        if k is None:return Q(0)
        if i!=k:A[i],A[k]=A[k],A[i];d=-d
        c=A[i][i];d*=c
        for k in range(i+1,len(A)):
            b=A[k][i]/c
            A[k]=[x-b*y for x,y in zip(A[k],A[i])]
    return d


def cluster(z,I,p):
    if len(I)==1:return {'rep':I[0],'I':I,'children':[]}
    depth=min(val(z[i]-z[j],p) for i,j in combinations(I,2))
    parts=[]
    for i in I:
        for J in parts:
            if val(z[i]-z[J[0]],p)>depth:J.append(i);break
        else:parts.append([i])
    children=[cluster(z,J,p) for J in parts]
    return {'rep':children[0]['rep'],'other':children[1]['rep'], 'I':I,'children':children,'depth':depth}


def coords(z,C):
    """Rows are differentials of nonanchor positions and logarithms of edge scales."""
    m=len(z); rows=[]; good=[]
    def edge(i,j):
        r=[Q(0)]*m;r[i]=1/(z[i]-z[j]);r[j]=-r[i];return r
    def sub(a,b):return [x-y for x,y in zip(a,b)]
    def go(C,parent=None):
        if not C['children']:return
        a,b=C['rep'],C['other']; base=edge(b,a)
        if parent is not None:
            rows.append(sub(base,parent));good.append(False)
        for H in C['children'][2:]:
            c=H['rep'];q=(z[c]-z[a])/(z[b]-z[a])
            rows.append([q*x for x in sub(edge(c,a),base)]);good.append(parent is None)
        for H in C['children']:go(H,base)
    go(C)
    return rows,good


def basis(z,C,p,reduced):
    """Independent maximum-spanning-tree basis, with a forced root anchor edge."""
    m=len(z);a,b=C['rep'],C['other'];parents=list(range(m));tree=[]
    def find(i):
        while i!=parents[i]:i=parents[i]
        return i
    def add(i,j):
        u,v=find(i),find(j)
        if u==v:return False
        parents[u]=v;tree.append((i,j));return True
    assert add(a,b)
    for i,j in sorted(combinations(range(m),2),key=lambda ij:-val(z[ij[0]]-z[ij[1]],p)):add(i,j)
    assert len(tree)==m-1
    cols=[]
    for i,j in tree[1:]:
        S={i}
        while True:
            old=len(S)
            for k,l in tree:
                if (k,l)==(i,j):continue
                if k in S or l in S:S.update([k,l])
            if len(S)==old:break
        if a in S:S=set(range(m))-S
        assert a not in S and b not in S
        e=val(z[i]-z[j],p); power=max(0,e-1) if reduced else e
        cols.append([Q(p**power) if k in S else Q(0) for k in range(m)])
    return cols


def check(a,p):
    m=len(a);root=cluster(a,list(range(m)),p);i,j=root['rep'],root['other']
    z=[Q(x-a[i],a[j]-a[i]) for x in a]
    C=cluster(z,list(range(m)),p)
    rows,good=coords(z,C);assert len(rows)==m-2
    for reduced in (False,True):
        cols=basis(z,C,p,reduced)
        mat=[[sum(x*y for x,y in zip(r,c)) for c in cols] for r in rows]
        adjusted=[[x*(p if reduced and not g else 1) for x in r] for r,g in zip(mat,good)]
        assert all(val(x,p)>=0 for r in adjusted for x in r)
        assert val(det(adjusted),p)==0
        assert rank(adjusted,p)==m-2
        if reduced:
            assert val(det(mat),p)==-(m-len(C['children']))
            # Independently compute projection images to each prefix via minors
            # of the projected tree basis in the smaller log-coordinate frame.
            kprev=0; dprev=0
            for n in range(2,m+1):
                cc=cluster(z,list(range(n)),p);rr,gg=coords(z[:n],cc)
                proj=[[p*sum(x*y for x,y in zip(r,c)) for c in cols] for r in rr]
                assert all(val(x,p)>=0 for r in proj for x in r)
                k=sum(any(j<n for j in H['I']) for H in C['children'])
                d=n-max(2,k)
                assert rank(proj,p)==d
                assert d-dprev in (0,1)
                dprev=d;kprev=k
            assert dprev==m-len(C['children'])


def main():
    rng=Random(5312026);count=0
    for p in (2,3,5,7):
        for m in range(3,9):
            cases=[rng.sample(range(-3*p**5,3*p**5),m) for _ in range(10)]
            cases+=[[0]+[p**i for i in range(1,m)],[0,1]+[1+p**i for i in range(1,m-1)]]
            for a in cases:
                rng.shuffle(a);check(a,p);count+=1
    print(f'{count} exact cluster-coordinate lattice and all-prefix reduction-rank checks passed.')

if __name__=='__main__':main()
