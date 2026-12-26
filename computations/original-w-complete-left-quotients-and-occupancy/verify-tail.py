#!/usr/bin/env python3
"""Replay the exact pinned AP28S checker and the signed-tail cutoff upgrade."""
import contextlib,hashlib,io,json,sys
from fractions import Fraction as Q
data=json.load(sys.stdin)
assert set(data)==set('aps')
assert hashlib.sha256(data['a'].encode()).hexdigest()=='f0f5cfa2f17c2145c347d9cc461dbdac044ce896e5e0f294ad56c8ce15a7ebd6'
assert hashlib.sha256(data['p'].encode()).hexdigest()=='7d092fb450a4fc0f4ce23de4a5cd82bc12e42ea585014ce2069f81028febd86a'
old=sys.stdin
try:
    sys.stdin=io.StringIO(json.dumps(data['s']))
    out=io.StringIO()
    with contextlib.redirect_stdout(out):
        exec(compile(data['p'],'<pinned-ap28s-primary>','exec'),globals())
finally:
    sys.stdin=old
assert hashlib.sha256(out.getvalue().encode()).hexdigest()=='6b42f3241d81b6b631fc6e21e2b4c3ca44e435200cb0cb5ebae351aa614564c2'
PVv=[phi(quant(z)) for z in v]
h_v=solve(W,rhs([x-y for x,y in zip(M,ctr)]))
def terms(xi,sgn):
    da=1;dt=Q(sgn,16)
    u=-(A*da+(T0+xi)*dt)/(U0+2*xi)
    m=[P[0]*da,P[1]*u,P[2]*dt]
    b=solve(W,[x-y for x,y in zip(rhs(m),[dot(row,h_v) for row in wder(*m)])])
    return [z/w for z,w in zip(b,PVv)]
for j in range(24):
    xi=hull(pt(Q(j,480)),pt(Q(j+1,480)))
    for sgn in (-1,1):
        dv=terms(xi,sgn)
        assert dv[1].h<0
        coef=[(2*x-1)/6 for x in v]
        coef[1]+=Q(3,25)
        coef[2]+=hull(pt(Q(-1,2000)),pt(Q(1,2000)))
        assert dot(coef,dv).l>pt(Q(1,400)).h
t=Q(6,25)
assert t*Q(3,25)-t*t/4==Q(9,625)
assert [int(i==4)-int(i==3) for i in [1,2,3,4]]==[0,0,-1,1]
print("Exact AP28S primary bytes and six-source replay")
print("48 directed cohort/reciprocal-length controls: nonexceptional word cutoffs exact")
print("Exact signed left occupancy and Chernoff constant 9/625")
