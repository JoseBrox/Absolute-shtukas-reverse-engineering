#!/usr/bin/env python3
"""Exact mixed ordinary-payload / active-overlap path budget."""
from fractions import Fraction as Q
from pathlib import Path
import runpy
A=runpy.run_path(Path(__file__).with_name("check_path_active_overlap_threshold.py"))
P=A["P"]
B0=P["rho"]; B1=A["Z0"]; c=A["bH"]*A["Y0"]
M=A["M"];pL=A["pL"]; L=12-32*M
assert 60*c < (B0-B1)*L*pL
assert (B0,B1)==(Q(1677,800),Q(2,5))
# Along fixed total epsilon, let t be active overlap. Set S=Gamma+B0*epsilon-(B0-B1)*t,
# delta=c*t, d=15-(16+64*M)*S, v=L*p+2*(16+64*M)*delta.
# The ratio (partial loss / partial delta)/(partial loss / partial S)=4*d/v.
# The checked strict inequality above bounds c*4*d/v < B0-B1.
print("mixed path budget: every total epsilon <= 1/6750 strictly obstructed")

