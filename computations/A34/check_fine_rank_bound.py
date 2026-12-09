"""Finite obstruction at 2,3,5 to eightfold division of m0 chi_119."""
from itertools import product
from check_fine_four import PLACES, allowed_parameter, matrix, qkummer, sym4, unit_log
from check_simultaneous_fine import solvable

U=(-1,2,3,5,7,17,43)
COLUMNS=[(j,d,m) for m,js in ((2,(0,4)),(4,(0,2,4)),(8,range(5))) for j in js for d in U]


def eliminate_local(rows):
    """Eliminate the five local unknowns without dividing a nonunit."""
    n=256
    for _ in range(5):
        rows=[[x%n for x in row] for row in rows if any(v%n for v in row)]
        choices=[(row[0]&-row[0],i) for i,row in enumerate(rows) if row[0]]
        if not choices:
            rows=[row[1:] for row in rows]
            continue
        d,i=min(choices)
        row=rows.pop(i)
        pivot=[x*pow(row[0]//d,-1,n//d)%n for x in row[1:]]
        rows=[[(v-r[0]//d*w)%n for v,w in zip(r[1:],pivot)] for r in rows]
        if d>1:
            rows.append([x*(n//d)%n for x in pivot])
    normalized=set()
    for r in rows:
        if not any(r):continue
        d=min(x&-x for x in r if x)
        first=next(x for x in r if x&-x==d)
        normalized.add(tuple(x*pow(first//d,-1,n//d)%n for x in r))
    return tuple(sorted(normalized))


def dyadic_character(d,g):
    v=0
    while d%2==0:
        d//=2;v+=1
    s,h=next((s,h) for s,h in product(range(2),range(16)) if ((-1)**s*5**h-d)%64==0)
    x,a,b=g
    return s*((x-1)//2)+v*a+h*b


def local_system(p,sign=1,fu=1,iu=1,alt=0):
    if p==2:
        B=(0,1,1,0)
        generators=((-1,0,0),(5,1,0),(1,2,0),(1,0,1))
        kum=dyadic_character
        local_matrix=[]
        for g,a,b in generators:
            action=sym4((g,2*(a+5*b),0,1),32)
            local_matrix.extend([[8*(g*x-int(i==j)) for j,x in enumerate(row)]
                                 for i,row in enumerate(action)])
        radicand=2
    else:
        cusp,B=PLACES[p]
        generators=(0,1)
        def kum(d,k):
            return (fu,iu)[k]*qkummer(d,p,sign*cusp/16)[k]
        local_matrix=matrix(p)
        unit_generator=next(g for g in range(2,p) if len({pow(g,k,p) for k in range(p-1)})==p-1)
        log=unit_log(-119,p)
        assert log%2==0
        root=pow(unit_generator,log//2,p)
        root=next(r for r in range(root,p**3,p) if (r*r+119)%p**3==0)
        radicand=2*(71+root)
        assert radicand%p**3!=0
    radicand*=1290**alt
    S=sym4(B,16)
    rows=[]
    for k,g in enumerate(generators):
        for i in range(5):
            source=S[i][0]*kum(-119,g)+8*(S[i][1]+S[i][2])*kum(radicand,g)
            correction=[m*S[i][j]*kum(d,g) for j,d,m in COLUMNS]
            rows.append(local_matrix[5*k+i]+[16*x for x in correction+[source]])
    return rows


def check():
    roots=[t for t in range(2,128,4)
           if (t*pow(1+t*t+t**6,4,128)*pow(pow(1+2*t+2*t**4,4,128),-1,128)
               -6*pow(215,-1,128))%128==0]
    assert roots==[106] and (106//2-5**5)%64==0
    assert 71**2-4*1290==-119 and 45**2-15*7**2==1290
    assert 2*(71+29)//8%8==1 and (29**2+119)%64==0
    dyadic={eliminate_local(local_system(2,alt=a)) for a in range(2)}
    odd=[]
    for p in (3,5):
        variants=set()
        for sign,fu,iu,alt in product((1,-1),range(1,16,2),range(1,16,2),range(2)):
            cusp,B=PLACES[p]
            if allowed_parameter(p,sign*cusp/16,B):
                variants.add(eliminate_local(local_system(p,sign,fu,iu,alt)))
        odd.append(variants)
    sizes=[len(dyadic)]+[len(v) for v in odd]
    assert sizes==[2,2,4]
    for systems in product(dyadic,*odd):
        rows=[list(r) for local in systems for r in local]
        certificate=((0,1),(1,1),(11,1),(12,1),(17,1),(19,2))
        combined=[sum(w*rows[i][j] for i,w in certificate)%256 for j in range(len(rows[0]))]
        assert combined==[0]*len(COLUMNS)+[128]
        assert not solvable([r[:-1] for r in rows],[-r[-1] for r in rows],256)
    print('Local variants after elimination:',sizes,'; all 16 joint systems inconsistent.')


if __name__=='__main__':
    check()
