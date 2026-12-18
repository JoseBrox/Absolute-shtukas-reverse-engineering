# Exact rational rank distance to a phase cut

**Status.** Proved for coordinate cuts in a finite rational phase catalogue. This is a boundary for the archimedean phase constructions of CP-134 and CP-136, not an impossibility of mixed integral flags.

Let $V$ be a finite-dimensional $\mathbb Q$-space for which $V_{\overline{\mathbb Q}}$ has a direct sum decomposition into lines $L_i$, $i\in I$, permuted by Galois. For example, for $V=K$ these are the embedding coordinates of a number field $K$; direct sums and ordinary equal-multiplicity copies are allowed. For $S\subset I$ write $W_S=\bigoplus_{i\in S} L_i$. The rank distance of two subspaces is the sum of their dimensions minus twice the dimension of their intersection.

**Theorem.** For each Galois orbit $O\subset I$ put $s_O=|S\cap O|/|O|$. Then
$$
  \min_{U\subset V\ \mathrm{rational}} d(U_{\overline{\mathbb Q}},W_S)
     =\sum_O\min(|S\cap O|,|O\setminus S|).
$$
A minimizer is the rational sum of the orbits with more than half of their lines in the cut. This choice is simultaneously optimal and monotone for all nested cuts. For a single orbit of size $N$ and prescribed rational dimension $r$, the general lower bound is $r+|S|-2r|S|/N$, whether or not $U$ is stable under multiplication in the phase algebra.

**Proof.** Work over a finite Galois splitting field for the lines. Choose one nonzero coordinate functional per line and a subset $B$ of those functionals whose restrictions are a basis of the dual of the scalar extension of $U$. Write $r_O=|B\cap O|$. Each Galois translate $gB$ is again a basis on the scalar extension of $U$, since $U$ is rational and Galois acts on the coordinate functionals by permutation and nonzero scalars. Therefore the projection of $U_{\overline{\mathbb Q}}$ off $S$ has rank at least $|gB\setminus S|$ for every $g$. Average over the finite group to obtain
$$
  \dim(U_{\overline{\mathbb Q}}\cap W_S)
       \leq \sum_O r_O s_O.
$$
Thus the distance is at least $\sum_O [|S\cap O|+r_O(1-2s_O)]$. Each summand is bounded below by the indicated minimum, using $0\le r_O\le |O|$. Every full orbit sum descends to a rational subspace by Galois descent. Taking the sum of majority orbits attains the bound. Choosing not to include a tied orbit makes this choice monotone under enlargement of $S$. The one-orbit bound is the same inequality with $r_O=r$.

**Sixteen-dimensional control.** For $K=\mathbb Q(\zeta_{17})$, the positive real-part cut has embedding indices $j=\pm1,\pm2,\pm3,\pm4$. Its rank distance from any rational subspace is at least eight. Even if one requires a rational space of rank eight, equality holds: the maximal real subfield, after scalar extension, consists of vectors with equal coordinates on each conjugate pair. Its intersection with the cut has dimension four. Under equal multiplicity copies, the normalized lower bound remains $1/2$; passage between full lattices in the same rational phase space cannot change it. The equality is a dimensional diagnostic, not an identification of these embedding indices with the project's physical sixteen letters.

In particular, convergence of the regularized Euclidean phase readings does not give convergence of the corresponding spectral cuts in the project's rational rank metric. Other flag constructions, in which the flag is not constrained to approximate that actual spectral cut in rank distance, are not excluded.
