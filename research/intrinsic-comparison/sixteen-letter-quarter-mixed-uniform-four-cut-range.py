#!/usr/bin/env python3
"""Replay the source-native whole-box reserve and exact external constants.

Pass three byte-exact files from baseline 8797c43:
    native-quarter-certificate/compact.md
    native-quarter-certificate/ratio-data.md
    native-quarter-certificate/ieee-guard.py
Linux, IEEE binary64 NumPy; no files are written.
"""
from fractions import Fraction as Q
from hashlib import sha1
from pathlib import Path
import sys

ids=("80cd33111084232497b9f271d3a65a180699d16f",
     "db02737b0ecb3a72d034cd1cec51678aa297ce12",
     "bdc65d9e5f2badab54419f5e33d333068d812d3f")

def check_scalar():
    from math import factorial
    def atan(k,j): return sum((Q((-1)**i,(2*i+1)*k**(2*i+1)) for i in range(j+1)),Q(0))
    phi_lb,phi_ub=Q(199,500),Q(2,5)
    pil=16*atan(5,3)-4*atan(239,2)
    pih=16*atan(5,2)-4*atan(239,3)
    assert 2*pil*phi_ub**2>1>2*pih*phi_lb**2
    assert Q(636,772)*Q(171,50)>Q(14,5)
    def normal_exp_tail_at_least(x): return sum((x**j/factorial(j) for j in range(31)),Q(0))
    q1,q2=Q(14,5),Q(171,50)
    assert 4*phi_ub**2/(q1*q2*normal_exp_tail_at_least((q1*q1+q2*q2)/2))<Q(4,10**6)
    assert Q(4,3)*phi_ub/(6*normal_exp_tail_at_least(Q(18)))<Q(2,10**9)
    b_min,lam,cap=Q(77,1000),Q(1,500),Q(54,100)
    v=Q(1,2)
    int_exp_upper=v-v**3/6+v**5/40
    nonquarter_tail=(Q(1,2)-phi_ub*int_exp_upper-Q(1,4))/Q(3,4)
    assert (1-lam)*(nonquarter_tail-Q(4,10**6)-Q(2,10**9))>b_min
    assert Q(2)<Q(10,7)**2
    w=Q(7,25)
    k_min=Q(109,1000)
    assert k_min<phi_lb*(w-w**3/6)
    assert 1-(2*phi_lb*(1-Q(1,6)+Q(1,40)-Q(1,336)))**2<cap
    assert b_min*k_min*Q(265,10**6)-(1-b_min)*cap*Q(4,10**6)-Q(2,10**9)==Q(45693,200000000000)
    assert Q(45693,200000000000)>Q(2,10**7)
    return Q(45693,200000000000)

def replay(certificate, ratio, guard):
    scaffold=guard.split("p=sys.argv[1]",1)[0]
    ns={"ratio_src":ratio,"box_lower":[]}
    exec(scaffold,ns)
    tick=chr(96)*3
    src=certificate.split(tick+"python",1)[1].split(chr(10)+tick+chr(10),1)[0]
    old="trs=json.loads(Path(sys.argv[1]).read_text().split('"+tick+"json')[1].split('"+tick+"')[0])"
    new=old.replace("Path(sys.argv[1]).read_text()","ratio_src")
    assert src.count(old)==1
    src=src.replace(old,new)
    hook="  dz=np.where(zero,np.maximum(0.,dz),dz)"
    assert src.count(hook)==1
    src=src.replace(hook,hook+"\n  box_lower.append(dz.copy())")
    ns["np"].sqrt=ns["checked_sqrt"]
    try: exec(compile(src,"native directed profile excerpt","exec"),ns)
    finally: ns["np"].sqrt=ns["original_sqrt"]
    assert ns["check_round"]()==0 and ns["n_sqrt"]>10000
    np=ns["np"]; ts=ns["ts"]; ds=ns["CE"]
    low=np.asarray(ns["box_lower"])
    assert low.shape==(110,259)
    ti,tj=ts.index(Q(-2,5)),ts.index(Q(37,10))
    di,dj=ds.index(Q(1)),ds.index(Q(9,4))
    data=low[ti:tj,di:dj]
    assert data.shape==(82,50)
    i,j=np.unravel_index(data.argmin(),data.shape)
    ans=Q(float(data[i,j])) # exact fraction of the existing directed binary64 lower bound
    assert ans>Q(265,10**6)
    print("Selected closed boxes:",data.size,"sqrt checks:",ns["n_sqrt"])
    print("Directed minimum:",ans,"approx",float(ans),"start of worst box",ts[ti+i],ds[di+j])
    print("Exact four-cut lower reserve from conservative constants:",check_scalar())

if __name__=="__main__":
    assert len(sys.argv)==4, __doc__
    data=[Path(x).read_bytes() for x in sys.argv[1:]]
    for raw,expected in zip(data,ids):
        assert sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==expected
    replay(*(a.decode("utf-8") for a in data))
