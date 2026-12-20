# Recovering an isogeny index from finite-depth data

This independently checked consequence of the [measured arithmetic category](adelic-subquotients.md) distinguishes reading the actual reduced kernel and cokernel from merely reading the reduction of the morphism. Work in the generated domain, where both weighted length sums are finite. For an isogeny \(u:E\to F\), let \(K=\ker u\), \(D=\operatorname{im}u\), \(C=\operatorname{coker}u\), all the actual objects, not primitive replacements. The \(K,C\) length sums are finite. All depths here are nonnegative integers (so multiplicative reduction by a single integer modulus is a genuine operation). The local arguments apply prime by prime, and the finite monitored prime sets use the actual AP-004.1 reduction objects. No reconstruction from local data alone is claimed.

## 1. If the reduced actual kernel and cokernel are read

For \(X=K,C\), put \(a_{p,n}(X)=\ell_p(X_p/p^nX_p)\) and \(t_{p,n}(X)=\ell_p(p^nX_p)\). Additivity on
\(0\to p^nX_p\to X_p\to X_p/p^nX_p\to0\)
gives the exact signed identity
\[
  i_p(u)-\{a_{p,n}(C)-a_{p,n}(K)\}=t_{p,n}(C)-t_{p,n}(K).
\]
Each positive tail decreases to zero on the fixed finite-length quotient. In a presentation \(X_p=L/J\), \(a_{p,n}(X)=\ell_p(L:J+p^nL)\); use \(p^nL\subseteq p^nO^m\) and source truncation to recover full \(\ell_p(L:J)\). No comparison of infinite differences is used.

For a finite set \(P\) of monitored primes with depths \(n_p\), take \(N=\prod_{p\in P}p^{n_p}\). The actual finite-depth data \(C/NC,K/NK\) package precisely these local reductions: factors at other primes act as units. With \(\operatorname{mass}(X)=\sum_p\log p\,\ell_p(X_p)\), the exact all-prime estimator and error are
\[
 I_N=\operatorname{mass}(C/NC)-\operatorname{mass}(K/NK),\qquad
 i(u)-I_N=\operatorname{mass}(NC)-\operatorname{mass}(NK).
\]
Each mass on the right includes the **full omitted-prime** lengths and the positive retained-prime depth tails. If these two masses are bounded by \(B_C,B_K\), the sharp signed interval for the true index is
\([I_N-B_K,I_N+B_C]\). The error bound for \(I_N\) is \(\max(B_K,B_C)\), not their sum. The interval midpoint is the minimax estimate given only the data and the two independent tail budgets; radius \((B_K+B_C)/2\). For a specific family the exact error depends on the signed difference of the tails (they might cancel); separate uniform positive-tail smallness is sufficient and cannot in general be discarded without a relation forcing such cancellation.

## 2. If only finite reductions of the morphism are read

The kernel of \(u_n:E_p/p^nE_p\to F_p/p^nF_p\) is not \(K_p/p^nK_p\). Even \(\times p\) on a free row has equal kernel and cokernel lengths after **every** finite reduction, though its true index is \(+1\). Its actual cokernel does reduce correctly:
\(\operatorname{coker}u_n=C_p/p^nC_p\).

Here is a two-depth estimator with a sharp error. Omit prime subscripts temporarily and let \(n\ge1,b\ge0\). Read
\[
 c_n=\ell(\operatorname{coker}u_n),\qquad
 k_{n,b}=\ell\bigl(\operatorname{im}(\ker u_{n+b}\longrightarrow E/p^nE)\bigr).
\]
These are tests of the finite morphism diagram with its natural transition map. The lifted source kernel at level \(n+b\) is \(u^{-1}(p^{n+b}F)\), so in \(E/p^nE\) its image contains \((K+p^n E)/p^nE\). Their quotient is exactly the image of \(D\cap p^{n+b}F\) in \(D/p^nD\). Put
\[
 \eta_{n,b}=\ell\bigl(\operatorname{im}(D\cap p^{n+b}F\to D/p^nD)\bigr).
\]
It is nonnegative, and \(\eta_{n,b}\le\ell(p^b C)\): multiplication by \(p^n\) maps \(p^b F/(D\cap p^b F)\) onto \(p^{n+b}F/p^n(D\cap p^b F)\); the displayed image is a subquotient of that quotient because \(p^n(D\cap p^b F)\subseteq p^nD\cap p^{n+b}F\). This only uses actual module maps and additive lengths; the scalar need not be injective on the quotients. Hence the exact identity is
\[
 i_p(u)-(c_n-k_{n,b})
   =\ell(p^nC)-\ell(K\cap p^nE)+\eta_{n,b}.
\]
It implies the signed interval
\[
 -\ell(K\cap p^nE)\ \le\ i_p(u)-(c_n-k_{n,b})\
       \le\ \ell(p^n C)+\ell(p^b C).
\]
The lower term is the **induced input-depth tail of the actual kernel**, not its own power tail. Holding a fixed isogeny, it decreases to zero: if \(K=H/J\) inside \(E=L/J\), then
\(\ell(K/(K\cap p^nE))=\ell(H:J+p^nL)\ge\ell(H:J+p^nO^m)\uparrow\ell(H:J)\)
by strict source truncation and finiteness. Uniformity for varying maps requires a uniform induced tail or an independent way to control it.

With monitored prime set \(P\) sum these local identities with \(\log p\), and add full omitted-prime \(C\) and \(K\) lengths on the respective sides. Equivalently use actual finite maps \(u\bmod N\) and \(u\bmod NB\), where \(B=\prod_{p\in P}p^{b_p}\). A bounded target torsion exponent converts an intrinsic kernel-tail bound to an induced one: if every element of \(F_p\) killed by some power of \(p\) is killed by \(p^a\), then
\(K_p\cap p^{n+a}E_p\subseteq p^nK_p\).
For \(p^{n+a}x\in K_p\), the target element \(u(x)\) is torsion and \(p^a x\in K_p\). If \(F_p\) is torsion-free this holds with \(a=0\) and the two filtrations agree. If \(K_p\) is known separately to be elementwise \(p\)-power torsion and the torsion of \(E_p\) is killed by \(p^a\), then \(K_p\cap p^aE_p=0\): if \(p^a x\in K_p\), then \(x\) is torsion as well. This optional source-side variant is not used in any of the stated reconstruction formulas. If \(C_p\) is killed by \(p^b\), then \(\eta_{n,b}=0\) exactly. Exact recovery follows when these positive measured tails vanish.

## 3. Sharp actual controls and indispensability of the hypotheses

For any genuine upper elementary cut \(S\) of rank \(\epsilon\), the actual finite weighted modification \(T_m(S)\) has full generic numerator and denominator \(S\), modified denominator \(p^m\Lambda_p S\) at one prime \(p\), and primitive denominator elsewhere. Take its quotient inside \(\widetilde S\). It has generic rank zero, all other local parts zero, and actual local length \(m\epsilon\) at \(p\). Purity and source shifts give \(\ell_p(T_m/p^nT_m)=\min(m,n)\epsilon\). In fact for all \(d\le n\le m\) the reductions are the same \(\Lambda_p S/p^d\Lambda_p S\), not merely equally long, and have the same transition maps. These are objects of the generated domain with cost \(m\epsilon\log p\), not an ambient hypothetical counterexample.

- **Depth tails:** compare \(T_n(S)\) with \(T_m(S)\), \(m>n\), on a kernel or cokernel leg of a map that is zero on its torsion inputs. All observed depths \(\le n\) agree and the true index changes by exactly \(\pm(m-n)\epsilon\log p\). For any prescribed \(B_K,B_C\ge0\), choose independent such cuts for kernel and cokernel with \(\epsilon_X=B_X/((m_X-n)\log p)\le1\), making \(m_X\) large if necessary. Starting from the same visible \(T_n\)'s, extend only the kernel in one isogeny and only the cokernel in the other. The actual reduced \(K,C\) data and zero maps agree, and the two endpoints \(-B_K,+B_C\) both occur. Add \(\mathrm{id}_W\) if a nonzero generic rank is desired. In particular with \(\epsilon=1/n,m=2n\) the ambiguity stays \(\log p\) at increasing monitored depths.
- **Prime tails:** put a finite \(T_1(S)\) at any omitted prime \(q\). All monitored data match zero, but the full index changes by \(\pm\epsilon\log q\). Choosing \(q\) sufficiently large and \(\epsilon=B/\log q\) realizes any finite positive tail size \(B\), despite depth tails being identically zero past depth one.
- **Morphism-only negative endpoint even with killed kernel/cokernel:** compare \(T_{n+1}(M)\twoheadrightarrow T_n(M)\) with the identity of \(T_n(M)\). Their actual reduced source, target, transitions and maps at every depth \(\le n\) are identical, but the true indices are \(-1\) and \(0\) at \(p\). In the first, the kernel is killed by \(p\), the cokernel is zero, and \(K\subset p^n E\) is completely hidden in the visible-kernel filtration. Thus bounded or even vanishing intrinsic tails beyond \(1\) do **not** make morphism-only finite data determine the index. This example attains the negative bound above for any chosen lookahead \(b\), since \(C=0\). Even the complete observed towers through \(n+b\) can be kept identical by using \(T_{n+b+1}\twoheadrightarrow T_{n+b}\) and the identity of \(T_{n+b}\); again the index gap is one and the true kernel is killed by \(p\).
- **Morphism-only positive endpoint:** on one free row take \(u=\times p^{n+b}\). The observed cokernel at depth \(n\) has length \(n\); the whole level-\(n+b\) map vanishes, and its projected kernel also has length \(n\). The observed signed value is zero while \(i_p=n+b\). Here \(K=0\), \(\ell(p^n C)=b\), \(\ell(p^b C)=n\), and \(\eta_{n,b}=n\), so the upper error is attained; for \(b=n\), the factor two on a single cokernel tail is sharp.

Replay [exact finite replay](isogeny-index-finite-depth-check.py): 2,750 direct finite cyclic group checks of the morphism-only identity, plus its two sharp endpoints. These are ordinary bounded controls in support of the abstract argument, not a reconstruction of another AP result.