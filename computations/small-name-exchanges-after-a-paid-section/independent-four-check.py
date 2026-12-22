#!/usr/bin/env python3
"""Audit the exported certificate sets, not their allocation enumeration."""
from collections import Counter
from pathlib import Path
import json
import runpy
import sys


def main(repo, certificates):
    helpers = runpy.run_path(str(Path(__file__).with_name('independent-two-three-check.py')))
    base = helpers['load_original_mask'](repo)
    exchange, raw_offer = helpers['exchange'], helpers['raw_offer']
    check_form, rank_and_forms = helpers['check_form'], helpers['rank_and_forms']
    data = json.loads(Path(certificates).read_text(encoding='utf-8'))
    seen = set(); counts = Counter()
    for rec in data:
        out, new = tuple(rec['out']), tuple(rec['in'])
        assert len(out) == 4 and (out, new) not in seen
        seen.add((out, new))
        names = exchange(base, out, new)
        p, s = rec['p'], rec['sheet']
        assert p in (2,7) and s in (1,3)
        check_form(names, p, s, dict(rec['form']))
        counts[p] += 1
    assert counts == {2:1, 7:94}
    print('Independent sparse annihilator checks:', sorted(counts.items()))
    for which in (2, 7):
        e = next(rec for rec in data if rec['p'] == which)
        names = exchange(base, e['out'], e['in'])
        print('Example', e['out'], '->', e['in'])
        for p in (2,7):
            rr = [rank_and_forms([raw_offer(w, s) for w in names], p) for s in (1,3)]
            print(' p=', p, 'ranks', [r[0] for r in rr], 'null forms', [r[1] for r in rr])
            if which == 2:
                assert [r[0] for r in rr] == ([64, 63] if p == 2 else [64, 64])


if __name__ == '__main__':
    if len(sys.argv) != 3:
        raise SystemExit('usage: independent-four-check.py REPOSITORY_ROOT CERTIFICATES_JSON')
    main(*sys.argv[1:])
