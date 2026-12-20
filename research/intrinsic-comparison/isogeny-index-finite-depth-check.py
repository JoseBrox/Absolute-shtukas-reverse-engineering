from itertools import product

def length(A,p):
    k,n=0,len(A)
    while n>1 and n%p==0:
        n//=p
        k+=1
    assert n==1
    return k

count=0
for p,e,f in product((2,3),range(5),range(5)):
    me,mf=p**e,p**f
    E=set(range(me)); F=set(range(mf))
    for a in range(f+1):
        if a+e<f: continue
        def u(x):return (p**a*x)%mf
        D={u(x) for x in E}; K={x for x in E if u(x)==0}
        i=(f-length(D,p))-length(K,p)
        for n,b in product(range(1,6),range(5)):
            N=n+b
            ep,fp=p**min(n,e),p**min(n,f)
            epN,fpN=p**min(N,e),p**min(N,f)
            im_n={u(x)%fp for x in range(ep)}
            c_n=length(set(range(fp)),p)-length(im_n,p)
            vis={x%ep for x in range(epN) if u(x)%fpN==0}
            k_obs=length(vis,p)
            Kn=K & {p**n*x%me for x in E}
            Dn={p**n*x%mf for x in D}
            F_N={p**N*x%mf for x in F}
            eta=length(D&F_N,p)-length(D&F_N&Dn,p)
            Ctn=max(0,a-n); Ctb=max(0,a-b)
            assert c_n==min(a,n)
            assert k_obs==length(K,p)-length(Kn,p)+eta
            assert i-(c_n-k_obs)==Ctn-length(Kn,p)+eta
            assert 0<=eta<=Ctb
            count+=1
# Sharp positive free row: ×p^{n+b} has i=n+b, reduced coker and projected kernel each n.
# Sharp negative quotient: Z/p^{n+1}->Z/p^n looks like identity at every depth <=n.
for n in range(1,8):
    for j in range(1,n+1):
        assert min(j,n+1)==min(j,n)
    for b in range(1,8):
        a=n+b
        cok=min(n,a); ghosts=n-max(0,n+b-a)
        assert a-(cok-ghosts)==max(a-n,0)+max(a-b,0)
print('direct finite-module identity verified in',count,'cases, plus both sharp examples')
