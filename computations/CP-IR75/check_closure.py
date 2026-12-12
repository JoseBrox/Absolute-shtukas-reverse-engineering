"""Independent ghost construction for the diagonal q-Witt coefficient closure."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "CP-IR74"))

from check_qwitt_oriented import mod_length, ghost_columns, power_eta


def translated(p,e,poly,column,a,b):
    f = len(poly)
    row = [0]*len(column)
    for i, x in enumerate(column):
        if not x:
            continue
        v, c = divmod(i, f)
        t, d = divmod(v, e)
        s, u = divmod(d+a, e)
        for l, y in enumerate(power_eta(poly,b+c)):
            row[f*(e*t+u)+l] += x*y*p**s
    return row


def local(p,e,poly,j):
    f = len(poly)
    M = ghost_columns(p,e,poly,j,j,0,False)
    C = [translated(p,e,poly,x,a,b) for a in range(e) for b in range(f) for x in M]
    lengths = {(mod_length(C,p,k),mod_length([x[e*f:] for x in C],p,k))
               for k in (j+2,j+4)}
    assert len(lengths)==1
    (l,v), = lengths
    assert (l-v)%f==0
    return l, (l-v)//f


def main():
    count = strict = first_strict = 0
    for p,poly in [(2,(0,)),(2,(1,1)),(2,(1,1,0)),(3,(0,)),(3,(1,0)),(5,(0,))]:
        for e in range(1,21):
            before = prev = 0
            j = 1
            while j <= 6 and p**j*len(poly)*e<=200:
                f = len(poly)
                length, a = local(p,e,poly,j)
                assert length == p*before + f*(a-prev)
                assert 0<=a-prev<=e
                assert j//f<=a<=e*(j//f)
                if j == f:
                    assert a == 1
                if j == f+1:
                    assert a == min(e,p)+(f==1)
                    first_strict += e>1
                delta = length-f*sum(p**(j-i) for i in range(f,j+1,f))
                assert (delta>0) == (e>1 and j>f)
                if delta>0:
                    strict += 1
                    assert f*(min(p,e)-1)*p**j <= 2*p**(f+1)*delta
                    assert p**(f+1)*delta <= 3*f*(e-1)*p**j
                else:
                    assert delta == 0
                count += 1
                before,prev=length,a
                j+=1
    print("Local closure matrices",count,"positive discrepancies",strict,
          "first positive depths",first_strict)


if __name__ == '__main__':
    main()
