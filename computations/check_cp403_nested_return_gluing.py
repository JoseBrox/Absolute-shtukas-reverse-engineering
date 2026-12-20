"""Verify actual CP403 port extraction and finite independent-depth controls."""
from hashlib import sha1
from itertools import product
from pathlib import Path

here = Path(__file__).resolve().parent
pins = {
    "check_upper_four_word_cycle_prime.py": "1b5878beac77fea02fd511ed1c10b4a790c7297f",
    "check_multi_grade_selective_window.py": "4bb4399077ba7ce2fb785cee675fd13afeb17bc4",
    "check_tag_mixed_global_grade_record.py": "57c5ced87415a39b68c9b7525841767efc02f5b7",
}
for name, digest in pins.items():
    raw = (here / name).read_bytes()
    assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest() == digest, name
p = here / "check_upper_four_word_cycle_prime.py"
s = p.read_text()
g = {"__file__": str(p)}
# Use the source model and actual marked-port extraction, not its unrelated tests.
exec(s[:s.index("\nd0={s:")]+s[s.index("\npi=(0,2,1,3)"):s.index("\nF=named(((2,1),(2,1),(2,1),(1,1)))")], g)
F = g["named"](((2,1),(2,1),(2,1),(1,1)))
tau, capture = g["carry"], g["capture"]
T = tuple(map(tau,F))
assert tuple(map(tau,T)) == F
for flags in (F,T):
    for tag in g["tags"]:
        assert all(active for active,_,_ in [g["grade"](tag,f) for f in flags])
assert capture(F,((1,2),(2,3),(0,2))) == (((0,2,1,0),(0,0,2,1),(0,0,0,0)),())
assert capture(T,((1,2),)) == (((0,1,2,0),),())

total = 0
for p,h in ((2,1),(2,2),(2,3),(2,4),(3,1),(3,2),(5,1),(7,1)):
    for a,b,c in product(range(h+1),repeat=3):
        A,B,C = p**a,p**b,p**c
        reached = {(z%A,(2*x+z)%B,(x+2*z)%C) for x,z in product(range(p**h),repeat=2)}
        m = p**min(a+int(p==3),b,c+int(p==2))
        controls = list(product(range(A),range(B),range(C)))
        assert reached == {(u,v,w) for u,v,w in controls if (2*w-v-3*u)%m == 0}
        total += len(controls)
for h in range(2,20):
    error = 2*2**(h-2)
    assert error % 2**(h-1)==0 and error % 2**h!=0
print(f"Actual CP403 nested marks verified; {total} unramified independent-depth residue records checked.")
