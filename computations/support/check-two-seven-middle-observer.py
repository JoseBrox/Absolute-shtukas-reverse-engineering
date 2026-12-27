#!/usr/bin/env python3
"""Exact replay of two uses of a linear observer on the actual AP26c.2 cut."""
from fractions import Fraction as F
from itertools import product
from math import gcd

q, b = 14, -4441
shift = {"L": F(4), "M": F(4), "H": F(1, 2), "K": F(1, 2)}
plain = {"L": (1, 0), "M": (0, 1), "H": (7, 2)}
stock_a, stock_b = dict(plain, K=(2, 7)), dict(plain, K=(2, 7*b))
offers = ["LL MM LK HL KH".split(), "LL MM MH KM HK".split()]
right_centers = (-7, -5)
names = ("A", "B")
banks = {}
for k, name in enumerate(names):
    bank = {}
    for i, j in offers[k]:
        center = shift[i] + 2*shift[j] + right_centers[k]
        if center + F(3, 100) < -3:
            continue
        assert center - F(3, 100) > -3
        u, v = (stock_a[i], stock_b[j]) if k == 0 else (stock_a[j], stock_b[i])
        scale = q**((i in "LM") + (j in "LM"))
        bank[i+j] = tuple(scale*x*y for x in u for y in v)
    banks[name] = bank
assert list(banks["A"]) == ["LL", "MM", "LK", "HL"]
assert list(banks["B"]) == ["LL", "MM", "MH", "KM"]
assert list(banks["A"].values()) == [(196,0,0,0),(0,0,0,196),(28,98*b,0,0),(98,0,28,0)]
assert list(banks["B"].values()) == [(196,0,0,0),(0,0,0,196),(0,98,0,28),(0,0,28,98*b)]
assert gcd(2, 7) == gcd(4, 49) == 1

def add(x, y, m):
    return tuple((u+v)%m for u, v in zip(x,y))

def times(a, x, m):
    return tuple(a*u%m for u in x)

def span(cols, m):
    image = {(0,0,0,0)}
    for c in cols:
        order = m//gcd(m, *c)
        line = {times(i,c,m) for i in range(order)}
        assert len(line) == order
        image = {add(x,y,m) for x,y in product(image,line)}
    return image

def read(w, row, m):
    return (w[1]*row[0]+w[2]*row[1])%m

def project(w):
    return w[0],w[3]

weak, strong = (2,7), (4,49)
class_cases, exact_images, cancellations, hidden, slopes = 0, 0, 0, 0, 0
for p, name in product((2,7), names):
    axis=0 if name=="A" else 3
    forced_name, other_name = {
        (2,"A"):("HL","LK"), (2,"B"):("KM","MH"),
        (7,"A"):("LK","HL"), (7,"B"):("MH","KM"),
    }[p,name]
    bank=banks[name]
    kappa=b if name=="A" else 1
    def native_int(s,t):
        u,v=list(bank.values())[2:]
        return tuple(s*x+t*y for x,y in zip(u,v))
    w=native_int(1,-kappa)
    assert w[axis]==q*(2-7*b) and 2*w[1]+7*w[2]==0 and w[axis]%p==0 and w[axis]%(p*p)
    w=native_int(7,-2*kappa)
    paid=bank["LL" if name=="A" else "MM"]
    w=tuple(x-(1-b)*y for x,y in zip(w,paid))
    assert w==(0,49*q*kappa,-4*q*kappa,0)
    fractional_hidden=times(q,w,p**3)
    assert fractional_hidden!=(0,0,0,0) and all(z%(p*p)==0 for z in fractional_hidden)
    assert 4*w[1]+49*w[2]==0
    forced, other = bank[forced_name],bank[other_name]
    m=p**3
    donor_span=span((forced,other),m)
    slips=[w for w in donor_span if w[axis]%(p*p)]
    known=[w for w in slips if not w[1]%(p*p) and not w[2]%(p*p)]
    assert len(known)==p*p*(p-1) and len(slips)==p**3*(p-1)
    ws,ss=0,0
    for alpha,beta in product(range(p*p), repeat=2):
        row=(alpha,beta)
        own,alt=(beta,alpha) if p==2 else (alpha,beta)
        weak_actual=all(read(w,row,m) for w in known)
        strong_actual=all(read(w,row,m) for w in slips)
        assert weak_actual==(own%p!=0 and alt%p==0)
        assert strong_actual==(own%p!=0 and alt%(p*p)==0)
        ws+=weak_actual
        ss+=strong_actual
        class_cases+=1
    assert (ws,ss)==(p*p*(p-1),p*(p-1))

    views=[]
    for h in (1,2,3):
        n=p**h
        raw=span(bank.values(),n)
        assert len(raw)==(1,p*p,p**5)[h-1]
        marks={project(w) for w in raw if not w[1] and not w[2]}
        shadow={project(w) for w in raw if not read(w,strong,n)}
        assert shadow==marks
        views.append(marks)
        exact_images+=1
        if h==3:
            assert {project(w) for w in raw if not read(w,weak,n)} > marks
            slope=2 if (p,name)==(7,"B") else 1
            for w in raw:
                assert not read(w,strong,n)%(p*p)
                assert read(w,strong,n)//(p*p)==slope*(w[axis]//p)%p
                slopes+=1
    assert {tuple(x%(p*p) for x in w) for w in views[2]}=={(0,0)}
    assert len(views[1])==p
    candidates=[t for t in range(p) if not read(add(forced,times(t,other,m),m),weak,m)]
    assert len(candidates)==1 and candidates[0]!=0
    w=add(forced,times(candidates[0],other,m),m)
    assert w[axis]%(p*p) and (w[1]%(p*p) or w[2]%(p*p))
    assert read(forced,weak,m) and not read(w,weak,m)
    cancellations+=1
    w=times(p,other,m)
    assert project(w)==(0,0) and (w[1] or w[2]) and not w[1]%(p*p) and not w[2]%(p*p)
    assert not read(w,strong,m) and not read(w,weak,m)
    hidden+=1
    print(f"{name}, p={p}: weak/strong residue rows {ws}/{ss}; alternate {other_name} coefficient {candidates[0]} cancels {forced_name} for (2,7); strong slope {slope}")
print(f"{class_cases} row residue cases; {exact_images} raw projected images; {slopes} full depth-three slope tests; {cancellations} cancellations and {hidden} invisible raw fibers")
