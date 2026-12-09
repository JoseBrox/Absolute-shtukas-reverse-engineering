# A201. A Hilbert-reciprocity certificate for the 119 obstruction

Use the global norm, the local basis and the notation of [A189](F0-5c-A34-fine-rank-bound.md), with all local square-root and orientation alternatives. The contradiction depends only on the seven-bit squareclass of $w=w_1w_3$. Write $e_d$ for the bit of $d$ in $w$ in the basis $-1,2,3,5,7,17,43$. The three place blocks respectively force
$$
 e_{-1}+e_3+e_7+e_{43}=0,\qquad
 e_{-1}+e_2+e_5+e_{17}=1,\qquad
 e_2+e_3+e_5+e_7+e_{17}+e_{43}=0.
$$
These left sides are the local Hilbert symbols $(15,w)_2,(15,w)_3,(15,w)_5$. The other local symbols on these global $S$-units vanish: 15 is a square at 7, 17 and 43, and is positive at the real place. Hilbert reciprocity gives the same contradiction $0=1$. In the checker's zero-based lexicographic row order the six rows giving this contradiction in every one of the sixteen systems are $0,1,11,12,17,19$ with multipliers $1,1,1,1,1,2$. Their exact augmented sum is $(0,\ldots,0,128)\bmod256$. CB77's separate diagonalization algorithm independently detects the inconsistency. Thus $c\notin8K_1[16]$.


Reproduce with `python3 computations/A34/check_fine_rank_bound.py`.
