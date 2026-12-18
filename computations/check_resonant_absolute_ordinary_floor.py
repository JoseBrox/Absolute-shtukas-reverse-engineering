#!/usr/bin/env python3
"""Exact absolute ordinary payload floors with active borrowing allowed."""
from fractions import Fraction as Q
mu=Q(234,10000)
trace=Q(1,2)-Q(64,3)*mu
assert trace==Q(8,10000)
active_cap=4*trace/2
assert active_cap==Q(1,625)
rhs=4*(Q(192,10000)+Q(21,10000))-Q(1,16)
assert rhs==Q(227,10000)
for k,ans in ((Q(3),Q(13,6000)),(Q(9,2),Q(13,7000))):
    floor=(rhs-2*active_cap)/(6+k)
    assert floor==ans and floor<Q(1,64)
    print("routing weight",k,"forces ordinary mass at least",floor)

