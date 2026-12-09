# AP133. Exact global dual cohomology at modulus thirty-two

On the actual weight-four fiber $E_{96/215}$, let $F_n=H^1(G,L/2^n)$ and $I_n=\operatorname{im}(F_n\to F_1)$. Strict localization is imposed at $S=\{2,3,5,7,17,43,\infty\}$, with unramified global coefficients and classes away from $S$. Then
$$
 I_5=I_4,\qquad \dim I_5=9,\qquad
 F_5\simeq(\mathbb Z/2)^{25}\oplus(\mathbb Z/4)^4
             \oplus(\mathbb Z/8)^2\oplus(\mathbb Z/32)^4.
$$
In particular $|F_5|=2^{59}$ and $H^2(G,L)_{\rm tors}$ has no cyclic factor of exact order sixteen. Combining the equality with [A184's canonical digit formula](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/503076a7b35f36b67a8150b3237ac936dd0abeca/checkpoints/F0-5c-A34-canonical-digits.md), the **complete** normalized marked image modulo eight from the global modulus-thirty-two group is exactly
$$
  \{\,4(u,u,v):u,v\in\mathbb F_2\,\},\qquad
  u=v_7(d_1)+v_{17}(d_1),\quad v=v_2(d_1d_3)+v_3(d_1d_3)
$$
for residual $e_1\chi_{d_1}+e_3\chi_{d_3}$, with valuation parities understood. Its residual kernel has dimension seven. In particular $(0,0,4)$ occurs already from a global class modulo thirty-two, while retaining the distinction from both prescribed integral zeros.

The strict criterion in the preceding note reduces this assertion to one construction: an element of order sixteen in $S_5(T)$ whose eightfold multiple has residual mask 7. We give six global cocycles, all strict at the real and odd places. At least one of the six is strict at two, regardless of the choice of elliptic frame and square-root sign. This also proves that the sum of the two independent residual directions displayed in the AP130 primal four-torsion table is eight times an element of exact order sixteen in $K(T)$.

[CP-063/CB81](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/bcc84d5b00e160ac4867dc9da0d136fc77a06eaf/research/grh-comparison/61-exact-global-modulus-thirty-two.md) independently proves the same global and strict finite groups, the primal fine sixteen-torsion, the first forced residual drop and the high-exponent relation below. The six-row certificate here checks all admissible dyadic frames and root signs on a common superset of Galois tuples.

## The global order-sixteen cocycle

Write $a=1290,\ b=25585$. Choose $s_b=\sqrt b=215\sqrt{1-\lambda}$, $s_a=\sqrt a=24/\sqrt\lambda$. For the pairs $(d,d')=(b,a),(a,b)$, use respectively
$$
 u_b=(215+s_b)/4,\qquad u_a=215+4s_a .
$$
Their norms are $a,b$, respectively. Define the sign cochain $h_d$ by $g\sqrt{u_d}=(-1)^{h_d(g)}(\sqrt{u_d})^{(-1)^{\chi_d(g)}}(\sqrt{d'})^{\chi_d(g)}$. Then $dh_d=\chi_{d'}\cup\chi_d$. The extreme equivariance defects of AP123 yield the global cocycle
$$
 C=m_0\kappa_{16}(b)+m_4\kappa_{16}(a)
       +8(m_1+m_2)h_b+8(m_2+m_3)h_a
 \quad\text{in }T/16 .
$$
Indeed the two defects at the next binary digit are $\chi_a(m_1+m_2)$ and $\chi_b(m_2+m_3)$. The chosen radicals are unramified outside $S$. Over $\mathbb Q(\zeta_{16})$ the Kummer classes of $a,b$ are independent at full sixteenth-power order, by their valuations at 3 and 7 respectively. Their square roots and the two elliptic radicals are tied as displayed.

For each $(A,B,C_2,D,E)$ in the following table subtract from this cocycle the correction
$$
 2m_0\kappa_8(A)+2m_4\kappa_8(B)+4m_2\kappa_4(C_2)
       +8m_1\chi_D+8m_3\chi_E .
$$
Every correction is itself a global cocycle by the extreme octic and even quartic equivariance in AP123. The resulting residual in the discrete fine group is $m_0\chi_b+m_4\chi_a$, which has mask 7 by the previous table and the invariant boundary $m_2\chi_b+m_4\chi_a$.

| $A$ | $B$ | $C_2$ | $D$ | $E$ |
|---|---|---:|---:|---:|
| $5\cdot7^4\cdot43^5$ | $2\cdot3^7\cdot5^6$ | 375 | 238 | 430 |
| $5\cdot7^4\cdot17^6\cdot43^5$ | $2^5\cdot3^5$ | 1225 | 238 | 430 |
| $-5^5\cdot17^4\cdot43$ | $2^5\cdot3^3\cdot5^2$ | −135 | 3 | 3 |
| $5\cdot7^4\cdot17^2\cdot43^5$ | $2\cdot3^5$ | 1225 | 238 | 430 |
| $-5^5\cdot17^6\cdot43$ | $2\cdot3^5$ | 1225 | 76755 | 430 |
| $5\cdot7^4\cdot17^4\cdot43^5$ | $2^5\cdot3^3\cdot5^2$ | −135 | 430 | 3 |

## Strictness at the odd places and infinity

Include each corrected cocycle into $T/32$ by coefficient multiplication by two. At each odd place the two evaluations must belong simultaneously to the image of the stacked coboundary matrix with blocks
$$
 \operatorname{Sym}^4\begin{pmatrix}1&2\\0&1\end{pmatrix}-1,\qquad
 \operatorname{diag}(p^{5-j}-1)_{j=0}^4 .
$$
Use the actual sixteen-division frames in the preceding note. The octic Kummer and sign values for $b$ are exactly its positive cochain table. For $a$, the pairs $(\kappa_8,h_a)$ on inertia and the original Frobenius are
$$
\begin{array}{c|ccccc}
 p&3&5&7&17&43\\ \hline
 \tau&(1,0)&(1,1)&(0,0)&(0,0)&(1,1)\\
 f&(2,1)&(1,1)&(6,1)&(6,1)&(3,0).
\end{array}
$$
The radical verification constructs the eighth root with fourth power $24/\sqrt{\lambda}$ and uses the prescribed norm root $215\sqrt{1-\lambda}$. For each radicand $d$, its sixteenth Kummer value on inertia is $v_p(d)$. At 17 the sixteenth Frobenius value is the residue logarithm of the unit part in base 5, whose square is the previously chosen eighth root of unity 8 modulo 17. At the other primes the octic value may be used as its sixteenth lift. Indeed changing the local sixteenth root by $\zeta_{16}^{2j}$ leaves the square root and the sign cochain fixed, and the resulting change $2j(p-1)$ realizes the ambiguity by eight. The cochain change is a genuine coboundary on the extreme column because its equivariance defect is a multiple of eight. Each lower correction is individually cyclotomic at its indicated precision.

The normalized Frobenius shift is known modulo eight. Increasing it by eight in a mod-sixteen cochain changes its Frobenius value by eight times the residual inertia vector: $U^8=1\bmod16$, and the residual inertia vector here is exactly the Tate bottom $b_{\rm Tate}^4$ at each odd bad prime. For $w=w_0b_{\rm Tate}^4+2z$, the sum of eight iterates of its second summand is zero modulo sixteen by $U=1+2N$ and $\sum_{i=0}^7 i=28$. After inclusion into modulus 32 the ambiguity is thus $16b_{\rm Tate}^4$ on Frobenius only. This is a genuine local coboundary since $v_2(p^5-1)\le4$ for all five odd primes and inertia fixes the bottom. The elliptic frame need only be known modulo four for either extreme modulo sixteen, by the fourth-power expansion. The script constructs and substitutes a vector solving each of the 30 odd systems modulo 32.

At infinity both norm radicals may be taken positive real, so the base cochain vanishes. The quadratic radicands in the corrections are positive. Negative correction radicands occur only on the extreme octic and even quartic rows, whose positive real eigenspace projectors vanish modulo eight or four, respectively, as proved in the fine eight-torsion note. Multiplication by the respective coefficient-inclusion factors makes each an integral real coboundary in $T/32$.

## Uniform dyadic certificate

Take an actual local analytic Tate basis and a square root $t^2=q$ of valuation one, using the convergent $j$-series above. Choose the top system of compatible $q$-roots from the selected $t$-roots. Put $g=\chi(\sigma)\bmod32$, $x=\kappa_{16}(2)(\sigma)$, $y=\kappa_{16}(5)(\sigma)$. If $d=(-1)^\epsilon2^v5^w$ modulo $2^k$-th powers, choose the Kummer representative
$$
   k_{2^k}(d)=\epsilon(g-1)/2+vx+wy\pmod{2^k}.
$$
The odd unit modulo $2^{k+2}$ determines $\epsilon,w\bmod2^k$. The actual elliptic matrix in the analytic basis is, up to its harmless quadratic twist,
$$
 M=\begin{pmatrix}g&2k_{16}(t)\\0&1\end{pmatrix}\pmod{32}.
$$
These root choices can be made simultaneously. In particular use $\kappa_{16}(b)=2\kappa_8(s_b)$ and take the global square root $s_a$ as dictated by the chosen representative of $\kappa_{16}(a)$; the corresponding elliptic label $\sqrt\lambda=24/s_a$ is among the frames tested below. Both signs of the rational dyadic $s_b$ are included.

The two norm-sign cochains become ordinary **explicit characters** at two. Since $b$ is a dyadic square, $h_b=\chi_{215+s_b}$. For $h_a$, the two conjugate radicals may be taken as $\sqrt{u_a}$ and $s_b/\sqrt{u_a}$. Their sum has square $430+2s_b$. Every local Galois element acts on that sum by the common sign in the defining norm equation, so $h_a=\chi_{430+2s_b}$. Thus every entry is computable from $g,x,y$.

The marked toric mod-two line is $B$ by CB77. Every possible elliptic change from the marked global basis to the analytic basis is covered modulo four by the 32 matrices with second column $(1,0)\bmod2$ and lower-left entry one modulo two. For the leading extreme columns, a change by a multiple of four does not affect a fourth power modulo sixteen. For the sign terms only the mod-two frame matters, and the lower corrections require no finer frame. Consequently it suffices to check these 32 changes and both signs of $s_b$, whether or not each combination actually occurs.

For each of those 64 cases the verifier finds at least one of the six global rows and one integral local vector $v\bmod32$ satisfying
$$
 2C_{\rm corrected}(\sigma)=
        (g\operatorname{Sym}^4M-1)v\pmod{32}
$$
for **all** 2,048 tuples with $g$ odd modulo 32, $x,y\bmod16$, and $x\bmod2$ equal to the sign of the action of $g$ on $\sqrt2$. This last relation is necessary for every local Galois element by $\sqrt2=\zeta_8+\zeta_8^{-1}$. The code first proposes a vector from three tuples and then directly substitutes the fixed vector on the entire superset. It makes no presentation or surjectivity assumption about the dyadic Galois group. Hence the actual dyadic case admits a globally defined row strict at every place in $S$.

The resulting element has exact order sixteen, since its eightfold multiple in $K(T)[2]$ is the nonzero mask 7. The previous length formula now forces $\dim I_5=9$. The invariant-factor counts for $F_5$ follow from the coefficient sequence and its finite cyclic lifting sections in CB73. The exact marked plane follows by applying A184 on the entire now-established $I_5=I_4$. The [full-precision calculation](76-full-marked-image-at-thirty-two.md) determines the three marked coordinates modulo 32.

The remaining tests through 128 now involve a single strict height at each stage. The spaces $A(n,k)$ are increasing with $n$, and $A(n,k)\subseteq A(n-1,k-1)$ since reduction of a strict representative gives a strict representative of its double. At $S_6$ the dimensions for $k=1,2,3,4$ are $4,2,1,1$; the last follows from the present witness and $A(5,3)$. Thus $I_6$ has dimension nine exactly if there is strict order 32 in $S_6$ with residual mask 7. Otherwise $I_6=I_7$ have dimension eight by CB77. If $\dim I_6=9$, then at $S_7$ the dimensions for $k=1,\ldots,5$ are $4,2,2,1,1$, by the same inclusions and monotonicity. Hence in that case $\dim I_7=9$ exactly if there is strict order 64 in $S_7$ on mask 7.

**Reproduction.** Run **check_c27_strict_sixteen.py** beside **check_c27_fine_eight.py** and the C26 input scripts; NumPy suffices in addition to the stated source dependencies. The optional switch **--radicals** rebuilds the five new sign pairs using the certified local field and strict division-frame arithmetic of AP123. See [CB76, marked evaluation map](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f9d3f3bba1fc0000b550c33fa067bb01a4386497/research/grh-comparison/55-actual-marked-evaluation-at-two.md), [CB77, finite Poitou–Tate criterion, toric line and dyadic Kummer convention](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f9d3f3bba1fc0000b550c33fa067bb01a4386497/research/grh-comparison/56-division-field-and-primal-lifting.md), and [AP123–124, extreme equivariance](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6b7cba9a155a42a00b8c985e0654f043d2689d92/research/additive-period-geometry/68-primal-lifting-and-the-fine-boundary.md).

## The remaining fine direction and the first forced residual drop

[A189](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/41aadce8ce756abe9dd20f2d4feed34e3eed5f28/checkpoints/F0-5c-A34-fine-rank-bound.md) excludes $m_0\chi_{119}$ from $8K(T)[16]$. The order-sixteen witness above has eightfold multiple $m_2\chi_{714}$ modulo the invariant boundaries. AP130 shows that both residuals are independent and span $4K(T)[8]$. Since $8K(T)[16]\subseteq4K(T)[8]$, its exact image is the line $\langle m_2\chi_{714}\rangle$. Thus
$$
 K(T)[16]\simeq(\mathbf Z/2)^2\oplus\mathbf Z/8\oplus\mathbf Z/16 .
$$
The last summand records truncation at sixteen. The full group has two factors of order two, one of exact order eight, and one cyclic factor of order at least sixteen or a single divisible factor. [A187](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/41aadce8ce756abe9dd20f2d4feed34e3eed5f28/checkpoints/F0-5c-A34-dual-fine-four.md) independently computes the dual fine four-torsion and restricts its possible infinitely divisible residual to one explicit line.

Let $r$ be the global integral dual rank. A189 gives $r=2$ or $3$, and [A192](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/41aadce8ce756abe9dd20f2d4feed34e3eed5f28/checkpoints/F0-5c-A34-residual-bound-256.md) proves $7\le\dim I_8\le8$. The equality $\dim I_5=9$ therefore forces at least one cyclic factor of $H^2(G,L)_{\rm tors}$ of order 32, 64 or 128. There are exactly $4-r$ factors of order at least 32, by subtracting the stable dimension $5+r$ from nine. If $r=3$ the unique such factor belongs to that three-element range. If $\dim I_8=7$, there are two factors in the range and at least one has order 128, since $\dim I_7\ge8$. In the remaining case $r=2$, $\dim I_8=8$, there is one factor in the range and one of order at least 256. These conclusions concern global degree-two torsion; the fine sixteen-torsion computed above concerns the discrete primal localization kernel.

More precisely put $s_n=\log_2|S_n(T)|$ and let $2^{e_i}$ denote the $4-r$ global degree-two elementary divisors of order at least 32. The residual-drop formula gives
$$
 \dim I_n=5+r+\#\{i:e_i\ge n\}\quad(n\ge5).
$$
Finite Poitou–Tate gives $s_n-s_{n-1}=\dim I_n-7$, with $s_4=5$. The strict groups embed increasingly into $K(T)$, and exhaust it by clearing denominators of the finitely many local coboundaries at the seven places. The AP130 padding-four column gives $K(T)[8]\subseteq S_7(T)$. Consequently for each $n\ge7$,
$$
 S_n(T)\simeq(\mathbf Z/2)^2\oplus\mathbf Z/8\oplus\mathbf Z/2^{s_n-5}.
$$
Indeed $S_n(T)[8]=K(T)[8]$, and only one of its two factors of order at least eight can exceed eight, by the already computed sixteen-torsion. If $r=2$, the primal fine group is finite by CB63's relation $u=r-2$. Summing the increments gives $s_\infty=5+(e_1-4)+(e_2-4)$, so the order of its single long factor is precisely $2^{e_1+e_2-8}$. If $r=3$ there is one $e\in\{5,6,7\}$ and the same sum gives $s_n=n+e-3$ for all $n\ge7$. Its longest strict factor then has order $2^{n+e-8}$ at every such precision. These formulas leave the global exponents as genuine arithmetic unknowns.

[A195](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fb7ca3b719baede09e08bc605c9b3703dfc8c5fe/checkpoints/F0-5c-A34-synchronized-mod-eight.md) identifies the boundary $\delta_2(I_4)=4 B_{\rm fine}[8]$ inside $B_L=H^2(G,L)$, where $B_{\rm fine}$ is its localization kernel at $S$. For every $n$ the coefficient sequence gives $\delta_2(I_n)=2^{n-1}B_L[2^n]$: one inclusion follows by naturality under reduction, and for the other lift any $2^n$-torsion element through the surjective coefficient boundary. In particular
$$
       4B_{\rm fine}[8]=16 B_L[32].
$$
This identifies the full order-two part divisible by sixteen in the ambient global group with the order-two part divisible by four in its fine kernel.
