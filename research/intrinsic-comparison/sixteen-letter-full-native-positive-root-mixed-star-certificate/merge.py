from pathlib import Path
import base64, json, zlib
from fractions import Fraction
root = Path(__file__).parent
def read(p):
    return json.loads(zlib.decompress(base64.b64decode((root / p).read_text())))
p = read('color-masses.b64')['pmass']
t = read('tiny-cutoff-four.b64')
r = read('medium-cutoff-four.b64')
s = [x['slab'] for x in t['steps']] + [x[:2] for x in r['slabs']]
assert len(s) == 559 and Fraction(s[0][0]) == 0 and Fraction(s[-1][1]) == 4
assert all(Fraction(b) == Fraction(c) for (_,b),(c,_) in zip(s,s[1:]))
a = t['clipped']['T4']; b = r['w']
assert len(p) == len(a) == len(b) == 1000
w = list(map(min, zip(a,b)))
mass = sum(x*y[0] for x,y in zip(w,p))
assert mass == 1006417390201479471226277
assert mass > 10**24
print('Lower reserve mass:', Fraction(mass,10**24))
