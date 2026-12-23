# Exact controls for kernel switches on original terminal cuts

Run the two independently written Python 3 scripts with the standard library:

```sh
python3 verify.py
python3 verify-opposite.py
```

- `verify.py` checks rational monotone overlap/crossing and arriving-cut cases, the original split recovery and kernel norm, full versus freshly reduced scalar kernels, and exact two-cell total absolute squared-volume variation.
- `verify-opposite.py` checks the **different** all-negative filler: 27 coarse-edge controls with adjacent common lifts and nearby recovery, the original primitive kernel recovery, and 48 exact finite-depth terminal-channel capacities.

These are finite algebra and cutoff-margin controls for distinct proofs, not a simultaneous finite realization of the continuum or an assertion about least norms.
