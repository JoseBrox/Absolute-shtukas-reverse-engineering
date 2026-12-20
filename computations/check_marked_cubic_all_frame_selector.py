"""Exact controls for all-frame optimization and the short-band bound."""
from hashlib import sha1
from pathlib import Path
from runpy import run_path
from fractions import Fraction as Q
from itertools import product
from math import prod

p=Path(__file__).resolve().with_name("check_real_cubic_two_deletion_places.py")
raw=p.read_bytes()
assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()=="86b57a303b4bb8f495ec8933ca4ea77257e05cb3"
G=run_path(str(p))
F=[(8,3),(13,4),(13,4),(13,4),(43,2),(7043,2),(29,2),(766471,2),(78843493,2)]
B=[prod(Q(q)**(k-3) for ((q,k),yes) in zip(F,mask) if yes)
   for mask in product((False,True),repeat=len(F))]
assert max(B)==13**3 and B.count(13**3)==2
mul,add,fix=[G[k] for k in ("mul","add","fixed")]
X=[]
for u in (G["v"],G["s"],G["t"]):
    b=add(u,fix(1))
    c=add(mul(fix(2),u),fix(1))
    X.append((c,mul(fix(2),mul(u,b)),mul(u,c),b))
Y=[G["long"],*G["tail"]]
J=[]
for k in product(range(4),repeat=3):
    A=prod(Y[i][1]**3/prod(X[i][j][0] for j in range(4) if j!=k[i]) for i in range(3))
    J.append((A,k))
    assert all(A*b < G["Hy"][0]**3 for b in B)
assert max(J)[1]==(1,0,0)
for t in range(1,26):
    gamma=Q(8,3) if t==1 else Q(9,20)*Q(7,3)**(t+1)
    for k in range(121,320+1):
        s=Q(k,480)
        assert (1+2*s)**(t+1)/((1+s)*max(1,2*s))<=gamma
assert Q(999,130)**3<454
print("32,768 exact frame/subset controls and short-band constants verified; no released cutoff evaluated.")
