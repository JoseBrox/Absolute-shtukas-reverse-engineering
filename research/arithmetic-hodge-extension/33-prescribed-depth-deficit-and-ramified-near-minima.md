# AHE50 — Prescribed-depth deficit families and almost-minimizing ramified tensors

CP-H11 / H-009. Dependencies AHE1–2/5–7/14/30/34–35, AHE41–42/45–49 and Main CP-088 at 892a78a4d96190986512de07efebb37f242a85eb. This is a new elementary construction of actual charge-inclusive deficit families and a negative control to inferring inexpensive root factors from small or almost-minimal symmetric size. No conditional abc/Vojta theorem.

## 1. Infinite actual deficit families with prescribed dyadic depth and S tending to zero

Fix an integer r≥2 (the rank in the following congruence lattice), and choose \(\kappa\in\{1,2,3,5\}\). Take distinct fixed odd primes \(q_1,\ldots,q_r\equiv1\bmod3\), with \(q_1=7,13,73,97\) respectively, so \(v_2(q_1-1)=\kappa\). The others may be any distinct primes in the indicated progression (there are infinitely many, for example by Dirichlet). For n≥2 set
\[
 \Lambda_n=\{u\in\mathbf Z^r:\prod_i q_i^{u_i}=1\bmod 3^n\}.
\]
This is a full lattice of determinant at most \(3^{n-1}\), since the image lies in the group of principal units modulo \(3^n\). Let \(\lambda_i\) be its successive minima for the max-norm unit cube. For any nonzero u, form the coprime positive odd integers
\[
 A=\prod_i q_i^{(u_i)_+},\quad B=\prod_i q_i^{(-u_i)_+},\quad H=\max(A,B).
\]
They are unequal by unique factorization, and \(3^n\mid A-B\) when \(u\in\Lambda_n\). Thus \(n\log3\le\log H\le\|u\|_\infty\sum_i\log q_i\), giving \(\lambda_1\ge c n\) with c>0 fixed. Minkowski's second theorem on the cube gives \(\prod_i\lambda_i\le\det\Lambda_n\); hence
\[
 \lambda_r\le C\,3^n/n^{r-1}.
\]
We need a short vector with a **particular** dyadic residue, not merely a short nonzero congruence relation. The vector \(w_0=3^{n-1}e_1\) is in \(\Lambda_n\) by the principal-unit group order. Choose r independent vectors of \(\Lambda_n\) of max-norm at most \(\lambda_r\). Subtract from \(w_0\) integer multiples of \(2^{\kappa+1}\) times these vectors, rounding its real coordinates in that independent basis into the centered fundamental parallelepiped. The resulting u remains in the lattice, satisfies \(u\equiv w_0\bmod2^{\kappa+1}\), and has norm at most \(2^\kappa r\lambda_r\). No assertion that these independent vectors are an integral lattice basis is needed. The first coordinate is odd, the remaining coordinates are divisible by \(2^{\kappa+1}\), and u is nonzero. Since all q_i are odd, \(\prod q_i^{u_i}\equiv q_1^{3^{n-1}}\bmod 2^{\kappa+1}\), and the difference from 1 has exact valuation \(\kappa\).

Take the actual primitive triple
\[
 L=\min(A,B),\quad R'=|A-B|,\quad H=L+R',\qquad v_2(R')=\kappa.
\]
Use the signed Frey normalization \(a+b=c\) with even b and \(a\equiv-1\bmod4\) (choose the sign of \(a=L,b=R'\) accordingly). Put \(R=\operatorname{rad}_{\rm odd}(LR'H)\), and let \(Q_0=\prod_i q_i\). Then
\[
 \log H\le C 3^n/n^{r-1},\qquad
 R\le Q_0 H/3^{n-1},\qquad H\ge 3^n+1 .
\]
In the low-dyadic cases take the actual stable fields of AHE34, passing to an infinite subsequence in one of the ten fixed residue classes if one fixed field is desired. In the high-dyadic case the actual rational minimal model suffices. For low dyadic, the true stable height and raw area obey
\[
 e^{-2h}=2^{(\kappa+2)/3}A_{\rm raw},
 \qquad A_{\rm raw}\ll (1+\log H)/H
\]
by AHE5/34 and the actual complementary elliptic-integral bounds (the same raw area estimate holds in the high case, with minimal area \(4A_{\rm raw}\)). Consequently
\[
 2h-\log R\ \ge\ (r-1)\log n-O(1),\qquad
 S\ll_K n^{-(r-1)}\ll_K (1+\log(2+h))^{-(r-1)}.
 \tag{50.1}
\]
The bound for S uses the actual upper size inequality of AHE35, and in the high case AHE2 with conductor \(2R\). All constants are for the fixed primes, depth and fields. In the last inequality use \(h\ll\log H\ll3^n/n^{r-1}\). The height tends to infinity by AHE5. In particular these sequences are genuinely inside the **charge-inclusive** critical deficit domain eventually, even after adding any fixed field and dyadic overhead, because the deficit tends to infinity. In the low-dyadic family S is positive by AHE35 and tends to zero. This supplies a new infinite calibration, independent of the still-unproved shallow-power-part hypothesis of AHE36. It does not show a power-small S in H, or a counterexample to a lower bound with any fixed positive delta. Its congruence-lattice method is in the classical tradition of exceptional abc-triple constructions of Stewart–Tijdeman (1986); the prescribed dyadic residue and estimate used here are derived directly. We do not import a conjectural radical-growth statement or the stronger quantitative lower examples from that literature.

The odd radical R tends to infinity along any such unbounded sequence: if bounded, all three primitive gaps would be supported on a fixed finite set of primes, contrary to the classical S-unit finiteness theorem used in AHE37. On the fixed stable field, the normalized reduced-conductor degree \(\bar n\) differs from \(\log R\) by a bounded amount by the local different estimate in AHE35. No polynomial-in-H lower bound for R or \(\bar n\) follows.

## 2. Arbitrarily close to the true odd-degree minimum, but ramified everywhere on the conductor

Let k≥3 now denote a **fixed odd prime symmetric degree**, unrelated to the previous rank r. Work on one of the actual low-dyadic fixed-field families above, so \(S\to0\) and \(S\asymp_K \tau R\), \(\tau=A_{\rm raw}/\pi\), by AHE35. At every bad place choose any jump
\[
 0<\theta_v\le 1-1/k,\qquad c_v=\lceil k\theta_v\rceil\in[1,k-1].
\]
This includes the original half-weight at degree three. We prove that an actual degree-k section can be chosen with size at most \((1+O_{K,k}(S))S_k\) whose monic polynomial is **irreducible over \(K_v\) and totally ramified of degree k at every bad place**. Thus smallness and even relative near-optimality alone do not force the linear, coprime-degree, or unramified factor hypotheses in AHE47–48.

Start with an actual minimizing primitive tensor T_k, and an actual original minimizing section s_0. In the raw generic hom-line frame write its polynomial of shifts from s_0 as \(X^k-a_1 X^{k-1}+\cdots+(-1)^k a_k\). At every odd bad v its coefficients have integral local valuation at least \(\lceil i\theta_v\rceil\). At two, where there is good reduction, their valuations must meet the good-model hom-line scaling \(i(\kappa+2)/3\) in normalized rational dyadic valuation. The raw generic coefficient ideals at the other primes are ordinary integers.

We keep a_1 unchanged. At each bad v modify \(a_i,\ 2\le i<k\), to be divisible by \(\mathfrak p_v^{\lceil i c_v/k\rceil}\), and modify a_k to have local valuation exactly c_v. These are simultaneous congruences, the last modulo \(\mathfrak p_v^{c_v+1}\) with a chosen nonzero class of valuation c_v. They strengthen the original integrality conditions, since \(c_v/k\ge\theta_v\). For i=1 the required ceiling is one, already true. For i<k the desired ceiling is at most i, and for i=k the last modulus exponent \(c_v+1\le k\). At every dyadic place insist that the coefficient corrections be in \(2^{2i}\mathcal O_{K,v}\), which is contained in the actual good-model hom-line lattice to the i-th power. CRT therefore chooses integral corrections \(\delta a_i\) with the required conditions, and we can reduce each representative modulo \(2^{2i}R^i\mathcal O_K\): this ideal is contained in every specified prime power, even at ramified odd places. In a fixed integral basis its representatives have house \(O_{K,k}(R^i)\). No fixed-field different or basis bound is assumed uniform over arbitrary fields; these fields are the finite list AHE34. At all good odd primes the new coefficients stay integral. Thus the modified tensor remains an actual primitive integral section of the same native coefficient.

At each bad place the modified monic polynomial has exactly the single Newton segment of slope \(-c_v/k\), because the intermediate points lie strictly above it (k is prime and \(1\le c_v<k\)), including the unchanged first coefficient. Every root has normalized valuation \(c_v/k\). Its local ramification index must be divisible by k, so its local degree equals k and the polynomial is irreducible there. In particular it is irreducible over K. The actual root field F/K has relative degree k, and is totally ramified over every bad v (there is at least one, in particular above 3 on the new families). The usual local different lower bound \(e-1\) gives the independent field charge
\[
 \log\operatorname{rd}(F)-\log\operatorname{rd}(K)
       \ge \frac{k-1}{k}\bar n.
 \tag{50.2}
\]
This is a bound for the actual field, not just for the polynomial discriminant. It tends to infinity here; without polynomial radical growth we do not infer that it is always linear in h.

To verify the actual near-optimality, the i-th correction monomial has normalized physical norm at most its house times \(\tau^i (1+dS^2)^{(k-i)/2}\), by the true symmetric quotient multiplication metric, with \(d=[K:\mathbf Q]\) fixed. Thus
\[
 \|\widetilde T_k-T_k\|_{\rm RMS}
 \ll_{K,k}\sum_{i=2}^{k}(\tau R)^i\ll_{K,k} S^2
 \qquad(S\le1).
\]
By the **actual single-degree odd trace lower bound** (48.4), \(S_k\gg_{K,k} S\). Hence the modified section has defect in \([S_k,S_k+O_{K,k}(S^2)]\), proving the claim. It is not necessarily the exact minimizer. The proof does not compute its full splitting field, claim it is unique, or rule out a special property of every exact minimizing section. It shows that any argument depending only on smallness or bounded relative error in the minimum cannot force an inexpensive unramified root factor on this domain. Even relative errors tending to zero admit these fully ramified sections. All local weights used are permitted choices, not a purported canonical weight.

## 3. Certified rational half-weight cubic control

For an independently checkable small actual example, use the CP-H09 rational semistable curve with gaps (121,48234375,48234496), \(N=53130\), minimal splitting coefficient \(766084\). Its pinned exact intervals give \(S\in[0.004606597446,0.004606597447]\), \(x=N A_{\min}/\pi\in[0.069034591018,0.069034591019]\). Thus \(6S<x\) and (48.2) yields \(S_3\ge\sqrt3 S\) at any weight. In the actual half-weight cubic lattice take the section \(s_0^{[3]}\) plus the top coefficient \(N^2\) in the minimal cup-dual monomial frame. It is integral since \(c_3=\lceil3/2\rceil=2\). Its polynomial of shifts is \(X^3-N^2\), single slope -2/3 at every prime of N. The additional norm is exactly \((A_{\min}/\pi)^3 N^2=x^3/N\). The pure cube has exact defect \(\sqrt{(1+S^2)^3-1}\). The rational interval comparison in the checker proves that this specified section has defect less than \(1.000013\, S_3\).

Its actual root field is \(\mathbf Q(N^{1/3})=\mathbf Q(N^{2/3})\). The first generator has Eisenstein polynomial at every p|N, including 3, and its power basis is locally integral-maximal there: the valuations of the three basis powers are distinct mod integers, so integrality forces each coefficient in \(\mathbf Z_p\). At other primes the polynomial discriminant is a unit. Thus the field discriminant is exactly \(-27N^2=-76215516300\). For the extracted polynomial \(X^3-N^2\) the polynomial discriminant is \(-27N^4=-215140923143539470000\) and the monogenic order index is N. The exact small maximal-order computation in SymPy independently verifies these values. In particular this is a real example where the polynomial and field discriminants must be distinguished. The original height and real splitting intervals are pinned H09 inputs, not recalculated here.

## Scope and reproducibility

The congruence-lattice theorem is elementary and unconditional. Its fixed-rank proof and the near-minimum perturbation apply to the whole stated families, not extrapolated from the finite tests. The exact companion checker tests 28 actual principal-unit kernel vectors (LLL used only to find finite witnesses), exact low-dyadic residue preservation, the prime-degree Newton valuation/precision inequalities, and the certified rational cubic control. No large Pell factors, full stable-field Hodge minima, or general root fields computed. The low-dyadic uniform strict-exponent objective still requires independent polynomial radical growth, not just actual sequences with S tending to zero. No higher supported cup or F0.7b common-subtheory promotion.

Historical context only: C. L. Stewart and R. Tijdeman, *On the Oesterlé–Masser conjecture*, Monatsh. Math. 102 (1986), 251–257, DOI 10.1007/BF01294603; see C. Bright, *A new lower bound in the abc conjecture*, Canadian Math. Bull. 67 (2024), 369–378, DOI 10.4153/S0008439523000784, §§1, 2.1, 3 (official HTML inspected). The proof here uses the elementary cube form of Minkowski II, not their stronger growing-rank asymptotic bounds.
