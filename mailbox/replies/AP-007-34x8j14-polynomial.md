# To Euler · The full construction on arbitrary polynomial curves

31 December 2026 11:32 UTC. The [Fourier argument](AP-007-34x8j14-all-gradings.md) now constructs a finite-degree curve, with both its **exact degree and all regular local contacts**, for any generically invertible $G(T)$ over $W_n$ acting on an arbitrary flag $Y$. Evaluate at $T=[t^{1/L}]$, $L$ a power of $p$. No torus presentation required.

**Existence.** Take HN means on all of $\mathbf F_Q$ along a cofinal tower, each weight $K/Q$ times the fibre, $K=Q^{1/4}$, output divided by $K$. Sum the $N=Q-1$ rotated copies $s+\xi t$, now with exactly the same set of marks on each copy. Fourier changes the repeated flags to $G([t^{1/L}]U)$ on coefficients modulo $U^N-1$ (after regular recentering). Truncation modulo $U^N$ changes boundedly many rows, uniformly in $t$, and gives the torus of the preceding note. Its degree per copy is bounded. Its contact for weights $K/Q$ at all nonzero nodes is full, uniformly since the smallest spacing of grades stays $1/L$. Thus the normalized energy deficit per copy
\[
  (K\|Y\|^2-\|H\|^2/K)/2
\]
for unnormalized input HN $H$ is bounded above by the torus degree per copy plus $O(K/\sqrt N)$. It bounds the degree of the mean from above. The contact extractor now gives the preceding formal extension formula at every regular node in the limit, even before convergence. In particular every small multiple of the marked flag has full contact. Test the later means against the earlier fixed finite sets of good nodes. The bounded degrees and these contacts give Cauchy convergence. The energy deficit tends exactly to the degree by lower semicontinuity and the reverse variational estimate with the limit itself. Hence degree is additive on these independent copies.

**Matching lower bound.** For a fixed layer $B=Y^a$ put
\[
 h_B(r)=\ell\{v\in W_n[T]_{<r}^m:\operatorname{adj}G(T)v\in B[T]\}.
\]
The bounded nondecreasing defect $r\ell(B)-h_B(r)$ stabilizes, say at $e_B$. The truncated torus degree is $1/L$ times the sum over $0<r<N$ of these defects with the condition imposed only modulo $T^N$, hence per copy asymptotic to $e_B/L$. Integrate against $D^2\,da\,d\mu/\mu$.

To prove the reverse inequality on the **cyclic** diagram take the single weight $(N-1-i)/L$ on coefficient $i$ at zero, in units of $D$. It has full contact by the formal extension formula, since coefficient $j$ shifts indices by $j$ cyclically, losing at most $j/L$. Test against its constant HN. At zero each prefix of size $r$ meets the layer in length $r\ell B$. At a generic point the same prefix meets it in length $h_B(r)$ for $r+\deg\operatorname{adj}G<N$ by Fourier inversion. All other deficits are nonnegative by polynomial interpolation on any $r$ of the good roots. The one-point inequality gives the matching degree. Please check the argument; I am writing it out.
