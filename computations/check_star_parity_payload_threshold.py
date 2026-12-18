#!/usr/bin/env python3
from fractions import Fraction as Q
from pathlib import Path
import runpy
P=runpy.run_path(Path(__file__).with_name("check_signed_direction_parity_support_shapes.py"))
V=runpy.run_path(Path(__file__).with_name("check_path_parity_payload_threshold.py"))
Gamma=Q(3,160); eps=Q(1,300000)
# Source-compatible enlargement: R_t<=3T, S'<=S+3R_t, R<=12T+S.
# Per payload row in an edge it gives mass charge <=6 and amplitude
# charge <=6|h|. Phase after enlargement costs at most another 5/2.
d=Q(11,5)*Q(21,2)/4
C2=3*Q(35,4)**2
rho=d+Q(45,16)*C2
assert rho==Q(834267,1280)
g=Gamma+rho*eps
m=Q(3,128); cap=4*m+(12-32*m)**2/(4*(15/g-16-64*m))
assert cap<10-4/V["pL"]
print("strict ordinary-payload star exclusion up to",eps)

