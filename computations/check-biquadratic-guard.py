#!/usr/bin/env python3
"""Independent direct chi_4 and chi_-3 theta guards through height 20.25."""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
from runpy import run_path
from types import FunctionType

CORE = run_path(str(Path(__file__).with_name("check-beta-radius12-guard.py")))
S, PI, IZ, EPS, JETS = (CORE[k] for k in ("S","PI","IZ","EPS","JETS"))
ev, winding = (CORE[k] for k in ("eval_jet","winding"))
exp, rat, add, scale, mul = (CORE[k] for k in ("exp","rat","add","scale","mul"))
T = Q(81,4)
BOXES = {
    4: [(6020,6022),(10243,10245),(12987,12989),(16342,16344),(18291,18293)],
    3: [(8039,8041),(11248,11250),(15704,15706),(18261,18263)],
}


def theta_W(x,q):
    y = mul(scale(PI,Q(1,q)),exp(rat(2*x)))
    base = IZ
    seq = (1,3,5,7,9) if q == 4 else (1,2,4,5,7)
    for j,n in enumerate(seq[:-1]):
        base = add(base,scale(exp(scale(y,-n*n)),(-1)**j*n))
    n = seq[-1]
    return mul(exp(rat(3*x/2)),add(base,(0,scale(exp(scale(y,-n*n)),n)[1])))


def polynomial(q):
    old = CORE["make_polynomial"]
    # Only the theta coefficients change. The original Cauchy bound still
    # holds for |Im z|<=22; add the slightly enlarged cosh truncation bound.
    assert 2*9*108*Q(2*46**192,factorial(192)) < EPS/2
    env = dict(old.__globals__,theta_W=lambda x:theta_W(x,q),EPS=EPS/2)
    return FunctionType(old.__code__,env)()


def contour(p,count_expected):
    center,rad,abs_bound = (CORE[k] for k in ("center","rad","abs_bound"))
    points = [(-Q(1,2),-T),(Q(1,2),-T),(Q(1,2),T),(-Q(1,2),T)]
    vertices = []
    for (x,y),(xx,yy) in zip(points,points[1:]+points[:1]):
        length = abs(xx-x)+abs(yy-y)
        ux,uy = (xx-x)/length,(yy-y)/length
        u=Q(0)
        while u<length:
            js = ev(p,x+ux*u,y+uy*u,JETS)
            q = tuple(map(center,js[0]))
            center_rad = Q(sum(map(rad,js[0])),S)
            lower = Q(max(map(abs,q)),S)
            coeffs = [Q(sum(map(abs_bound,j)),S) for j in js[1:]]
            h=min(Q(1,8),length-u)
            while True:
                jet = sum((c*(h/25)**j for j,c in enumerate(coeffs,1)),Q(0))
                budget = 2*EPS+2*center_rad+jet+3*h**(JETS+1)/(1-h)
                if budget<lower/2:
                    break
                h/=2
                assert h>Q(1,2**20), (x,y,u,budget,lower)
            vertices.append(q)
            u+=h
    for q,r in zip(vertices,vertices[1:]+vertices[:1]):
        assert sum(abs(a-b) for a,b in zip(q,r))<max(map(abs,q))
    count=winding(vertices)
    assert count==count_expected
    return count,len(vertices)


def bracket_sign(p,x):
    j = ev(p,Q(0),x,0)[0]
    assert j[1][0]<=0<=j[1][1]
    lo,hi=j[0]
    if lo>rat(EPS)[1]:
        return 1
    assert hi<-rat(EPS)[1], (x,lo,hi)
    return -1


if __name__=="__main__":
    for conductor in (4,3):
        coeff=polynomial(conductor)
        boxes=BOXES[conductor]
        assert all(bracket_sign(coeff,Q(a,1000))*bracket_sign(coeff,Q(b,1000))==-1 for a,b in boxes)
        assert all(b<c for (_,b),(c,_) in zip(boxes,boxes[1:]))
        count,steps=contour(coeff,2*len(boxes))
        print(f"PASS chi conductor {conductor}: {count} zeros, {steps} exact segments, "
              f"all in simple line brackets {boxes}/1000",flush=True)
    assert T>Q(8040,1000)+12
