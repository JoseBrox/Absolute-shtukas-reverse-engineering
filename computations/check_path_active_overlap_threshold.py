#!/usr/bin/env python3
"""Strict contaminated-packet threshold with fixed nonresonant CP267 amplitudes."""
from fractions import Fraction as Q
from pathlib import Path
import runpy
P=runpy.run_path(Path(__file__).with_name("check_path_parity_payload_threshold.py"))
u,v=Q(11070236,10**8),Q(22344843,10**8)
r=Q(1,10**6)
aL,aH=u-r,u+r
bL,bH=v-r,v+r
assert 0<aL<aH<bL<bH and 2*aH<bL
lo2,hi2=P["logbox"](2);lo3,hi3=P["logbox"](3)
pL,pH=1-Q(3,8)*hi3/lo2,1-Q(3,8)*lo3/hi2
assert Q(4056,10000)<pL<pH<Q(4057,10000)
# j is the four-word bucket for a tested edge. Only edges incident to
# the contaminated physical mover have its nonzero raw amplitude.
Y=P["y"]; Z=P["z"]
G=((0,1),(0,2),(1,3))
Y0=max(sum(max(abs(x) for x in Y[12*k:12*k+12])
            for k,e in enumerate(G) if i in e) for i in range(4))/4
Z0=max(sum(max(abs(x) for x in Z[12*k:12*k+12])
            for k,e in enumerate(G) if i in e) for i in range(4))/4
assert Y0==Q(9,20) and Z0==Q(2,5)
M=Q(3,128);QH=M*bH
# No extra borrowed incidence can invert target orientation; the old
# source gaps and their opposite endpoint gaps both exceed 2p.
assert 2*pL+3*aL-8*QH>2*pH
assert 8*pL-(2*pH+3*bH)>2*pH

eps=Q(9,50000)
S=P["Gamma"]+Z0*eps
delta=bH*Y0*eps
L=12-32*M;B=16+64*M
upper=4*M*pH*pH+L*pH*delta+B*delta*delta+(L*pH+2*B*delta)**2/(4*(15/S-B))
assert 15/S>B
assert 2*pL*(5*pL-2)-upper>Q(2,10**6)
print("active overlap path threshold > 9/50000; gap > 0.000002 at boundary")

