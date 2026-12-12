# Independent replay of pinned specialist verifiers

All 12 commands exited successfully. The experiment main pin is `a26553bc902baaeecc984869e18ca43cecc0be38` and the specialist replies acknowledge CP-082 at `a8adec04d058dcc97df31891845b288eeced5bef`.

| Source | Local remote branch | Commit |
| --- | --- | --- |
| A45 | `origin/research/F0-5c-kummer-frobenius` | `ad742051d4e3005e7faf8f459f7cb9d446658b93` |
| C39 | `origin/research/F0-5c-C-additive-period-geometry` | `3a87dff68e9fc4bae46e994df17c5521a24142a9` |
| E27 | `origin/research/F0-5c-E-relative-addition-geometry` | `65ef8d73a418d0bf1ed0e43fdadbabb6d37d2030` |
| H06 | `origin/research/F0-7a-H-arithmetic-hodge-extension` | `fe71dd9a85feb4555cd7dfcdb8b4047f8706126f` |

The replay used Python 3.12.14, NumPy 2.3.5, SymPy 1.14.0 and Node v24.22.3. A44 and H06 report Python 3.13.5 for their original runs.

## Reproduction commands

Extract each pinned tree with `git archive` and run the corresponding commands from its root. At the A45 pin also extract `computations/CP-A41/{local_scalar,scalar,small}.py` (blobs respectively `b2debe412bf76bd50d7b9ac8eba8a3e01e1b5e48`, `d747e4fe34714777be7eb32a5d442859546d64ed`, `2dea6bf71877cdb172d9bb5401e4ea9bcd0d659a`). The A43 scripts and those helpers have the same blobs as at A43 `36349a876d18607f906ea2a5fc79bfbfb010cde9`. The A44 script has the same blob as at A44 `bd7a3fe31397eece725adf5ec09abcc1f6fed639`.

```sh
python computations/CP-A43/good_chars.py
python computations/CP-A43/lambda8.py
python computations/CP-A43/artin.py
python computations/CP-A43/artin119.py
python computations/CP-A44/check_prescribed_shadows.py
python computations/CP-A45/check_next_digits.py
node research/additive-period-geometry/check_c39_exceptional_order.js
node research/relative-addition-geometry/check_e27_residue_and_row_transfer.js
node research/relative-addition-geometry/check_e27_steinberg_local.js
node research/relative-addition-geometry/check_e27_marked_artin.js
node research/relative-addition-geometry/check_e27_exceptional_unit_order.js
python computations/CP-H06/check_h06.py
```

## Results and scope

- **A43.** Good-prime trace at 41 was 10, with case 2 excluded by the implemented test. The eighth-root checker replayed all 2,048 marked mod-16 matrices at the pinned good reduction 2857. It returned epsilon `-1` and exactly the two zero-error choices `(zeta8,j)=(1133,3),(1133,7)`. At places `(5,7,17,43)` the Artin singleton values were `(5,6,4,1)` modulo 8 from `(16,8,16,8)` cases for 714, and `(0,64,64,0)` modulo 128 from eight cases per place for 119. Both sums were zero. Outputs agree with the checkpoint and A44's recorded replay.
- **A44.** Full local pattern counts in place order `(3,5,7,17,43,infinity)` were `(2,8,2,8,2,1)`. The rank-21 system recovered `(A,B,R)=(1,25585,2)` with three zero marked evaluation parities. The script checks the prescribed normalization on the pinned arithmetic hypotheses.
- **A45.** The 32,768 vertices gave five reference generator masks `(0,0,8,8,8)` and the reference mod-eight cocycle passed 163,840 edges. The local pattern counts were `(32,32,32,64,32,4)`. The rank-26 system left 512 patterns. The reference squareclasses at 2 in both frame choices were `(1,1,2,2,2)`. The Hilbert functional with mask `0x9d5c01b` gave zero, and the two frame choices gave 512 instances of each possible pair `(b/2,d/2)=(0,0),(0,1)` modulo 2. The odd-character projection gave the coset `(2,15)+I5` and the XOR of the first two norm coordinates as the remaining bit functional. Stdout matched the saved `computations/CP-A45/check_next_digits-output.txt` byte for byte (SHA-256 `3277ba123f373471f2e51501c31aee3b91919b925383c6ee4a932352853e9c65`). The source explicitly checks the e3 component of each row action defect. The replay leaves the new integral boundary pairing, higher lifts and exact scalar open.
- **C39.** The AP192 checker reproduced 10,986 leading-term and 8,134 inverse-depth checks for `p=3,5,7`, `n=1,2,3`. The six calibrated `p=5` examples gave full unsplit Kummer orders 5 and 25 at each depth `(1,5,2)` for the respective precisions. Counts match the checkpoint. The checker addresses the binomial/depth algebra.
- **E27.** The row checker reproduced 391,800 trace/reindex, 54,000 composition, 27,000 inclusion, 47,440 form-coordinate and 360 thick-coefficient cases. The conditional Steinberg checker reproduced 22 sparse pairs across four places, 704 oriented sign evaluations, 704 root-sign-law checks and 882 square-root checks. The marked Artin checker considered 32,768 mod-32 matrices each for cases 2 and 3. Its independent primitive gave 714 singletons `(1,6,4,5)` modulo 8 and 119 singletons `(0,64,64,0)` modulo 128. Both sums were zero. The exceptional-order checker reproduced 4,911 binomial, 3,339 clearing and 4,802 coefficient-product checks. Its ordinary multiplicative order exponents at depths `(1,5,2)` were `(1,4,2)` at 5 and `(2,5,3)` at 25. Counts and cases match the checkpoint. C39 and E27 ship checkpoint summaries for these outputs.
- **H06.** The three polynomial checks had degrees `(11,37,1225)`. The isogeny, Newton polygon and exact affine CM checks passed. There were 24 interior grid lifts through `H=4096`, 17,120 tested equality-branch parameters with zero admissible cases, and Pell return period 32 modulo 64 with `K=1` at indices 32, 64 and 96. Stdout matched the saved `computations/CP-H06/output.txt` byte for byte (SHA-256 `f07da6369b49b898d72a20afeaa697e6aa357791c2b665b15ca4219b62a9035d`). The replay covers the scripted finite examples and symbolic identities.

These runs reproduce the published finite certificates on their stated arithmetic and geometric inputs. The independent implementation of the A45 finite calculation is documented in [IR1](../../research/independent/01-marked-normalization.md).
