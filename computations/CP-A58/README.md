# CP-A58 replay

From repository root, with Python 3 and NumPy, g++:
```sh
export PYTHONPATH="$PWD/computations/CP-A57:${PYTHONPATH:-}"
cd computations/CP-A58
python relations.py 32 64 128
python - <<'PY'
from phase import phases
with open('/tmp/a58-phases.txt','w') as f:
    for g,k in sorted(phases.items()):
        f.write(' '.join(map(str,g+k))+'\n')
PY
g++ -O3 -std=c++17 verify.cpp -o /tmp/a58-verify
/tmp/a58-verify /tmp/a58-phases.txt
python locallead3.py
python weil.py
python realcert.py
python real_obstruction.py
python check_corrections.py
```

All commands' mathematics was executed locally; the phase source is identical to CP-A57 except for the first comment line (same algorithm/data). C++ assertions must remain enabled. The necessary relations at 128 are not a full section proof. The actual exhaustive check is at 64 only. The local script prints the full orientation/offset details as well as the summarized values in output.txt. Realcert uses outward-rounded integer dyadic intervals, no floating-point comparison is used for the sign or root-of-unity decisions. Decimal printed endpoints are for readability only. The inherited actual arithmetic and cohomological inputs and limits of the computation are specified in the proof. 
