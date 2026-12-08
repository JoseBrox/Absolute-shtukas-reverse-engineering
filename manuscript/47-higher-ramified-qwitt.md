# 47 — Actual higher ramified q-Witt stages and their derived graph corrections

**Status:** exact prime-power tower of finite integral graph orders, identified with existing absolute q-Witt ghost images; index, transition and periodic Tor formulas at every level, including nonflatness and an explicit nilpotent recovery example. No identification with a full ramified relative Habiro cohomology theory or absolute trace. Track F0.7. Independent review pending. This extends Chapter 41 using the established q-Witt theory of Wagner, rather than iterating the first graph ad hoc.

## HQ1. Higher graph maps from actual Witt operations

Let $C$ be as in RG1, a product of local integer rings finite free of rank $r$ over $\mathbb Z_p$. Write
$$R_k=\mathbb Z_p[q]/(q^{p^k}-1),\qquad D_i=C[q]/\Phi_{p^i}(q),\quad 0\le i\le k.$$
Here $D_0=C$. Let $W_k=q\text{-}W_{p^k}(C)$ denote Wagner's absolute truncated q-Witt ring, with its $R_k$-algebra structure. The base structure may be obtained by the canonical q-Witt construction on $\mathbb Z_p$; its constant coefficients agree with the completed integer base. Use the ghost maps with component at $D_i$ given by $\mathrm{gh}_{p^{k-i}}$.

We invoke Wagner, *q-Witt vectors and q-Hodge complexes*, arXiv:2410.23078 (October 8, 2025 PDF), §2.13–2.15, §2.23–2.24, and §2.35–2.37: the joint ghost map is injective for $p$-torsion-free coefficients; at a prime-power level there is an exact sequence
$$0\longrightarrow W_{k-1}\xrightarrow{V_p}W_k
 \xrightarrow{\mathrm{gh}_1}D_k\longrightarrow0,$$
and in ghost coordinates $F_p:W_k\to W_{k-1}$ forgets the top component, whereas $V_p$ multiplies the lower coordinates by $p$ and appends zero. The q-Witt base on $\mathbb Z_p$ is $R_k$ (the identity Adams lifts satisfy the usual Frobenius congruence). These are established operations, not results newly proved here. The ordinary Witt restriction is a different operation and does not give the q-Witt transition (Remark 2.14 of the same source).

The new observation is the following precise recursive graph description. Set
$$\theta_k=q^{p^{k-1}}-1,\qquad
E_k=D_k/\theta_kD_k=C/pC[q]/(q^{p^{k-1}}-1),$$
where the notation on the right means $(C/pC)[q]/(q^{p^{k-1}}-1)$. Indeed modulo $\theta_k$ the cyclotomic polynomial $\Phi_{p^k}$ is equal to $p$, proving the equality of quotient ideals. Put $B_k=W_{k-1}/pW_{k-1}$.

**Theorem HQ1.** There is a canonical ring map $\gamma_k:E_k\to B_k$ such that
$$
W_k=\{(a,b)\in W_{k-1}\times D_k:a\bmod p=\gamma_k(b\bmod\theta_k)\}.
$$
The equality is in the indicated ghost coordinates. On coefficient generators $x\in C$ the map $\gamma_k$ is the reduction of $\tau_{p^{k-1}}(x^p)$, where $\tau$ is the q-Witt Teichmüller lift; it fixes the polynomial variable $q$.

**Proof.** Lift $b\in D_k$ to a q-Witt element using surjectivity of the top ghost. Take the image under $F_p$ and reduce modulo $pW_{k-1}$. This is independent of the lift since the kernel is $V_p W_{k-1}$ and $F_pV_p=p$. It is a ring map, and kills $\theta_k$ because $q^{p^{k-1}}=1$ on $W_{k-1}$. The formula on coefficients follows from the ordinary ghost formula for Teichmüller elements and compatibility of the q-Witt Frobenius with them. Every pair in the displayed graph is obtained: after lifting its top component, the difference in the lower component is in $pW_{k-1}$ and can be supplied by $V_p$. Injectivity follows from joint ghost injectivity. ∎

At $k=1$ this is precisely the graph of the absolute residue Frobenius of Chapter 41. At later levels it is not merely the graph of its power on the coefficient residue ring: the Teichmüller lift takes values in the *lower q-Witt order*. This distinction matters even for elementary totally ramified extensions.

In particular $W_k$ is a full free $\mathbb Z_p$-lattice of rank $rp^k$ in $\prod_{i=0}^k D_i$. The graph has index $p^{rp^{k-1}}$ in $W_{k-1}\times D_k$, since the additive difference map to $B_k$ is onto. Induction therefore gives the exact index
$$
\boxed{\operatorname{length}_{\mathbb Z_p}\left((\prod_{i=0}^k D_i)/W_k\right)
=r(1+p+\cdots+p^{k-1}).}
$$
It is the same index exponent as the finite étale case TH2. The actual integral ring, projection images and Tor behavior are different in the ramified case. The Frobenius transition maps are compatible in the tower by their ghost descriptions; they need not be surjective.

## HQ2. Periodic derived specialization in all layers

Let $K_k=\ker\gamma_k$, $Q_k=\operatorname{coker}\gamma_k$ (the latter only as an additive group), and $I_k=F_p(W_k)\subset W_{k-1}$. Both $E_k$ and $B_k$ are $\mathbb F_p$-vector spaces of dimension $rp^{k-1}$, so $\dim K_k=\dim Q_k$.

**Theorem HQ2.** There are exact sequences
$$0\to K_k\to W_k/\theta_kW_k\longrightarrow I_k\to0,$$
$$0\to Q_k\to W_k/\Phi_{p^k} W_k\longrightarrow D_k\to0.$$
The left terms are exactly the $\mathbb Z_p$-torsion. Moreover
$$
\operatorname{Tor}_j^{R_k}(W_k,R_{k-1})\simeq
\begin{cases}Q_k&j\text{ odd},\\K_k&j\text{ even},\end{cases}\qquad j\ge1,
$$
and for the top cyclotomic quotient the two parities are interchanged.

**Proof.** In the graph order, $\theta_k$ acts as zero on the lower component and as the regular element $\theta_k$ on the top component. Its image is $0\times\theta_k D_k$ because top projection is onto; its kernel is $pW_{k-1}\times0$. The polynomial $\Phi_{p^k}$ acts as multiplication by $p$ on the lower component and zero on top, so its image is $p I_k\times0$ and its kernel is the top submodule consisting of lifts of $K_k$. These statements give the two exact sequences; both right modules are torsion-free. As in RG2, the two monic factors of $q^{p^k}-1$ give an exact alternating periodic free resolution for either cyclic quotient of $R_k$. Tensoring and using the kernels/images just computed proves the formulas. All maps are functorial in coefficient algebra automorphisms, so these are Galois-equivariant local corrections. ∎

There is a useful uniform lower bound for ramified coefficients. The top projection of $W_{k-1}$ onto $D_{k-1}$ is surjective, so it remains onto modulo $p$. The composite $\gamma_k:E_k\to D_{k-1}/p$ is the ordinary residue Frobenius on coefficients and the identity on $q$ (this follows on Teichmüller generators from HQ1). In $D_{k-1}/p$ the cyclotomic polynomial reduces to $(q-1)^{\varphi(p^{k-1})}$, including the convention $\varphi(1)=1$. Thus if $f_0=\dim_{\mathbb F_p}F(C/pC)$ for the ordinary residue Frobenius,
$$
\boxed{\dim Q_k=\dim K_k\ge(r-f_0)\varphi(p^{k-1}).}
$$
In particular every stage with a ramified coefficient factor is nonflat over its cyclotomic base: RG3 gives $f_0<r$, and the positive Tor group above is nonzero. The lower bound detects ramification, but is not an Artin/Swan conductor formula. The original periodic Tor groups do not disappear under passage to higher levels.

## HQ3. An explicit nilpotent recovery at the second stage

Take $C=\mathbb Z_p[t]/(t^p-p)$, a totally ramified local field integer ring of rank $p$. The residue class of $t$ in $C/pC$ is killed by Frobenius. At the second graph, however,
$$
\gamma_2(t)=\tau_p(p)\bmod pW_1
=-(q-1)^{p-1}\bmod pW_1\ne0.
$$
To check the identity, the ghost coordinates of $\tau_p(p)$ are $(p^p,p)$; those of $(q-1)^{p-1}$ are $(0,(\zeta_p-1)^{p-1})$. Divide their sum by $p$. The first component has residue zero; the second has residue zero at $\zeta_p=1$ since $(\zeta_p-1)^{p-1}/p\equiv-1\bmod(\zeta_p-1)$. By RG1 their sum lies in $pW_1$. The power $(q-1)^{p-1}$ itself is not in $pW_1$: division gives first component zero and second a unit, violating the first-stage residue Frobenius graph. This also covers $p=2$.

In fact $\gamma_2$ in this example has rank exactly $p$. Its source is generated by $t,q$ over $\mathbb F_p$, and the identity above puts its image in the image of the base $\mathbb F_p[q]/(q-1)^p$. The latter maps injectively into $W_1/pW_1$: in a polynomial in $q-1$ of degree less than $p$ with some unit coefficient, a nonzero constant coefficient cannot be divisible by $p$ in the first component; if the constant vanishes, a least nonzero degree $j<p-1$ cannot be divisible by $p$ in the second component, and for $j=p-1$ the residue graph excludes divisibility as just shown. Hence the image is exactly the base of dimension $p$. The Tor dimension at stage two is $p^2-p$.

This calculation demonstrates that replacing the higher graph by the naive residue Frobenius at every step loses actual nilpotent data. The accompanying exact test computes $\gamma_2$ in the graph basis for $C=\mathbb Z_p[t]/(t^e-p)$, $1\le e\le15$ and $p=2,3,5,7,11$. All 75 rank tests satisfy the general bound, and the special identity and rank for $e=p$ are verified. No comparison with the full continuous inertia cohomology or absolute trace has been established. The Frobenius inverse system here consists of actual truncated q-Witt rings with their known operations; it is not a claim that arbitrary ramified relative Habiro completions have been constructed or are finite projective.
