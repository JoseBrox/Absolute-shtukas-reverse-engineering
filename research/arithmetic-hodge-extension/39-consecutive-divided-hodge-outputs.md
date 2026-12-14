# AHE56 — Consecutive divided Hodge outputs: exact joint costs and the size-preserving threshold

CP-H13 / H-011 / F0.7b / G-Amp. On the actual pure Hodge coefficient and metric of AHE41–46/48/51/54, and CP086-G. Main CP-091 abbd96f757aee1642c4050acd9508500ab3764ea; T03 requested genuine adelic examples. This is a native multi-output evaluation theorem on the actual pure Hodge symmetric power, not a comparison of the original higher marked gauge. No external general tensor theorem or height premise used.

## 1. Actual consecutive divided outputs without division

Use the actual U,L,W,B,I pair and an actual integral splitting s_0:B→U. Choose an actual nonzero integral a:B→IW. For l=0,...,q-1, where 1<=q<=k+1, take the genuine retraction of V onto W along s_0-l a, and its k-th symmetric row A_l. These rows, their products and metrics are on the actual native coefficient for any chosen local jumps theta_v. Decompose a symmetric tensor in the actual s_0 frame by the number d of B factors, writing its components t_d in \(W_M^{k-d}B^d\), where W_M is the native Hodge line. Its degree-zero component lattice is \(I_{k-d}W^{k-d}B^d\) with exponents c_(i,v)=ceil(i theta_v) at bad places and zero at good places. The actual row evaluates \(A_l(T)=\sum_d l^d a^d t_d\) in \(T_k=I_kW^k\).

Let \({d\brace j}\) be the Stirling numbers of the second kind, defined by the recurrence \({d+1\brace j}=j{d\brace j}+{d\brace j-1}\), with \({0\brace0}=1\). Define the **actual typed** divided output
\[
 \Psi_j(T)=\sum_{d=j}^k {d\brace j}a^{d-j}t_d
 \in Q_j=I_{k-j}W^{k-j}B^j,\quad 0\le j<q.
 \tag{56.1}
\]
These are native tensor operations, using only multiplication by the integral map a and integer constants. There is no division by a or j!. Taking degree zero gives the stated lattices and their original product line metrics. The matrix on the first q monomial components d=0,...,q-1 is upper triangular with diagonal one (in the actual typed native lines); its strictly upper entries are the indicated maps. Back substitution is therefore an integral native split section iota of Psi. For q<=k this split section lands in the primitive quotient kernel. For q=k+1 the full map is an integral isomorphism with t_k retained. These assertions are not a choice of independently optimizable product metrics: the metrics are exactly the actual line products and actual symmetric quotient metric.

By the integer identity \(l^d=\sum_j {d\brace j}(l)_j\), with falling factorial (l)_j=j! binom(l,j), the joint actual evaluation A=(A_0,...,A_(q-1)) factors as
\[
 A=C\Psi,\qquad
 C(E)_l=\sum_{j=0}^l\binom lj j! a^j E_j .
 \tag{56.2}
\]
This is a factorization of the original selected consecutive rows; their target copies of T_k are not the different Q_j lines. It works at residue two and on the true root grading. At infinity both Psi and iota have uniformly bounded operator norms for fixed k,q on any family with bounded physical splitting defect y of s_0 and bounded physical a-coordinate x (AHE43). This follows by the fixed binomial shear to orthogonal Hodge units and the finite polynomial/triangular matrices above. Thus the inexpensive typed split comparison is global, not an independently chosen placewise section.

## 2. Exact finite profiles and adelic costs of recovering independent evaluations

At any place write a(b)=t_v w in integral cup-dual frames, with v(t_v)>=1 at bad places and >=0 at good places. The coarse matrix C is an integral unit lower triangular binomial matrix times the diagonal with entries
\[
 j!t_v^j\pi_v^{c_{k-j,v}-c_{k,v}} .
\]
Each successive entry is divisible by the previous one, since consecutive ceiling differences are 0 or 1. Its exact Smith exponents, also those of the surjective generic A into the independent product, are
\[
 e_{j,v}=v_v(j!)+jv_v(t_v)-(c_{k,v}-c_{k-j,v}),\quad 0\le j<q.
 \tag{56.3}
\]
The largest is the least clearing exponent of any right inverse. All assertions follow from the integral split section of Psi, and do not rely on a determinant-only estimate. In the native root frame with local root order m_v and jump theta_v=j_v/m_v, the normalized root exponents are
\[
 v_v(j!)+j(v_v(t_v)-\theta_v).
\]
For an original-base scalar clearing of the full native comparison the largest exponent must be rounded up; this is \(v_v((q-1)!)+(q-1)v_v(t_v)-\lfloor(q-1)\theta_v\rfloor\). At good places theta_v=0. The differing conventions retain the genuine line twists. No assertion that the coarse symmetric cup is perfect at small primes.

At infinity, after using unit Hodge and quotient frames, C is the same fixed binomial matrix times the diagonal j! x^j, with true product metrics on the different output lines. For 0<|x|<=C_0 its inverse norm is comparable, with fixed k,q,C_0 constants, to \(|x|^{-(q-1)}\). Any generic right inverse J of A satisfies Psi J=C^(-1), and the single global rational inverse iota C^(-1) attains the exact finite bounds and the real order. Thus on the bounded-metric family the optimal positive-log finite-real inverse costs in the three conventions are
\[
\begin{array}{ll}
{\rm coarse}:&(q-1)H_P+\log((q-1)!)-\bar\Delta+O(1),\\
{\rm root}:&(q-1)H_P+\log((q-1)!)-(q-1)\bar\theta+O(1),\\
{\rm base\ clearing}:&(q-1)H_P+\log((q-1)!)
  -\overline{\lfloor(q-1)\theta\rfloor}+O(1),
\end{array}\tag{56.4}
\]
where \(H_P=2h+\log\pi\) is the degree of Hom(B,W), \(\bar\Delta\) is the normalized log-prime sum of \(c_k-c_{k-q+1}\), and bars on other weight functions denote the corresponding sums. The scalar product formula \(\operatorname{mean}\log|x|=d_a-H_P\) is exactly AHE44.1, so the divisor of the actual a cancels between finite and real costs, not by erasing it. Factorial cost is displayed explicitly (constants otherwise fixed in k,q,C_0). The coarse and native bounds retain at least \((q-1)(2h-\bar n)-O(1)\). This is an actual simultaneous map; no independent local optimization is asserted to glue. The finite profiles for the two-row AHE46 used symmetric nodes +1,-1 and consequently a factor two; the present nodes start at 0 and are different actual evaluations.

## 3. Sharp number of consecutive typed outputs for linear defect comparison

Untwist by B^k as usual and let R_(k,q) be the true RMS minimum distance of the actual primitive outputs Psi(T) from Psi(s_perp^[k]), with the actual Q_j product metric. For q<=k the primitive images fill the stated product of integral lattices by the kernel split section. For q=k+1 the last component is the fixed quotient. Work on one of the actual low-dyadic fixed-field families with S tending to zero of AHE50, and let k be fixed. Take s_0 to be the original minimizing section, and take the actual rational neighbor a with raw coefficient 8 M R for a sufficiently large fixed positive integer M (AHE51). Its physical x is positive, comparable to S, and can dominate every archimedean orthogonal shift z=s_perp-s_0 by an arbitrarily large fixed factor, since |z|<=sqrt([K:Q])S.

For q>=k the output j=k-1 is \(t_{k-1}+\binom k2 a\, t_k\). Since t_k is fixed on the primitive torsor, its error from the orthogonal reference is precisely the first symmetric contraction error, with the line metric (no symmetric binomial normalization on this output). Thus
\[
 R_{k,q}\ge k S^{[k]} .
 \tag{56.5}
\]
On odd degree k the nonrational dyadic trace dispersion of AHE48 gives \(k S^{[k]}\gg_K S\); the pure power and bounded output map give the reverse upper bound. For even k no such dispersion is presumed.

For q<=k, evaluate the actual pure power s_0^[k]. Its error in output j relative to the orthogonal pure power is, up to sign, in true units
\[
 \sum_{d=j}^{k-1}{d\brace j}\binom kd z^{k-d}x^{d-j}.
\]
For j=0 this is z^k. For 1<=j<=k-1 the term linear in z has nonzero positive coefficient \(k{k-1\brace j}\) multiplying \(x^{k-1-j}z\). With |z|/x sufficiently small (the fixed choice of M), all the remaining terms together have absolute value at most half the absolute value of this term at each embedding. This includes complex z by the triangle inequality. Hence its RMS is comparable to \(x^{k-1-j} S\), and the j=0 norm is comparable to S^k by Jensen and fixed field degree. The specified actual pure tensor has divided-output error comparable to \(S^{k-q+1}\). For q=k+1 the same first-component calculation gives an upper bound of order S. In particular for fixed odd k,
\[
 \boxed{
 q<k:\ R_{k,q}\ll_{K,k} S^{k-q+1}=o(S_k);
 \qquad q=k,\ k+1:\ R_{k,q}\asymp_{K,k} S_k\asymp_{K,k}S.}
 \tag{56.6}
\]
This is a sharp threshold for a **linear** two-sided defect comparison in this actual consecutive divided-output family. The inequality for q<k is an upper bound for the minimum, not a claimed lower bound for all outputs of that dimension. The estimates use the same physical Hodge metric, the genuine small-size family, and the original fixed-field overhead; no cheap quotient is declared faithful on the orthogonal defect. The threshold is not a prohibition on arbitrary different output-specific contractions (the first coefficient alone is another map). It supplies T/Main with an actual multiple-labelled-output comparison and a quantitative obstruction to compression by these consecutive evaluations, not a new uniform lower bound for S.

The exact checker verifies the integer evaluation identity, native/coarse divisibility and Smith profiles, and the leading coefficient assertions on bounded ranges. The proofs above are all-degree algebraic/metric arguments. No original higher supported phase, Tor/Ext, Frobenius or marked cup is identified with these retractions.
