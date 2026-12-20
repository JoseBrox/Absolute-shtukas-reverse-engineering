# Reversing quotient flags by finite duality

**AP-007.11f.** A common abelian group of translations for the flags at one end gives an exact formula in the geometry of the **other end alone**. All matrices and all shifts are allowed. The translations need only preserve the individual partitions. No simultaneous basis for the flags or splitting of their successive group quotients is required.

The identity holds at the geometric place and at every prime away from the order of the group. In particular it works for **every** list of recodings of four letters at one end, and for all affine recodings of sixteen letters. The other end is arbitrary. Pullback also gives a sharp all-prime arithmetic system with this generic geometry. At the prime two we distinguish this construction from an identification with the original mixed volumes.

*Attribution:* Persistent's [AP-007.11f proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6933c8638017732c80169ff599139fb19a3ef398/research/foundations-rebuild/reversing-quotient-flags-by-finite-duality.md), independently audited by Euler.

## 1. Statement

Use the signed readings of [AP-007.11a](separating-opposite-readings-of-the-same-word.md), with the geometric and prime choices of [AP-007.11d](two-sided-prime-volumes-and-the-ordered-estimate.md). Work with the right and left words separated, which leaves all values unchanged even for two readings of the same word. Write $X_i$ for the right weighted frames on the first word. Write $Y_i$ for the left scores on an alphabet of size $2^b$.

Identify the latter alphabet once with an abelian group $A$. Assume each partition reported by each $Y_i$ is invariant as a partition under translations by $A$, equivalently its cells are the cosets of a subgroup. Indeed the class of zero is closed under differences. Thus for each column, suppressing its index, the score has a chain
$$
     A=K_0\supset K_1\supset\cdots\supset K_r=0,\qquad
                        y_1\ge\cdots\ge y_r .
$$
At level $y_j$ a new reading of $A/K_j$ is made, with ties grouped. Its weight $y_j$ occurs $\log_2[K_{j-1}:K_j]$ times. Conversely this describes a weighted bit frame by numbering children inside each cell. The full physical path, including the zero-weight inputs, is used.

On the character group $A^*$ write $H_j=K_j^\perp$. Define $Y^\vee$ by the **reversed chain and negated weights**
$$
         A^*=H_r\supset H_{r-1}\supset\cdots\supset H_0=0,
                 \qquad -y_r\ge\cdots\ge-y_1 .
$$
The reading at $-y_j$ is $A^*/H_{j-1}$. Refining a tie has no effect. This definition commutes with positive scaling, direct products of supports and passage to the bidual.

For every rational full-row-rank $B$ and real shifts $\beta$, we have
$$
 \boxed{\quad
     \widehat V_{\rm mixed}(B;X,Y,\beta)
         =\widehat V_{\rm right}(B;X\oplus Y^\vee,\beta).
       \quad}                                                        \tag{1}
$$
This holds for $J$ and for the original $f_p$ at each odd prime. Both sides use exactly the same choices of functionals and word limits. A common change of the alphabet by an affine isomorphism transports the dual flags by the inverse transpose on characters. We make no invariance claim for changing the group law arbitrarily.

For $A=\mathbf F_2^b$, if an output frame is $x\mapsto G_i x+a_i$, its dual frame is $G_i^{-t}$ with all its weights negated. Indeed the annihilator of the first $j$ rows is given by the remaining dual coordinates. Even a nonlinear renaming inside the cells is harmless when the reported partitions stay unchanged. For $b=2$ the affine group has order $4\cdot 6=24$ and is the full permutation group. Also $G^{-t}=J_0GJ_0$ for the interchange $J_0$ of the two bits. Thus one can keep the original frames on four letters and replace $(a_i,b_i)$ by $(-b_i,-a_i)$, up to a common relabeling. When $a_i+b_i$ is constant across the list, even that replacement changes no signed right volume by the common translation rule.

## 2. A single moving tensor on the dual group

We adapt the moving masks of [AP-007.3a §§3–4](copied-registers-inside-wire-geometry.md) and their prime calculation in [AP-007.5a §3](complementary-rows-on-the-physical-labels.md). The point of the construction below is that it uses just **one** character group, common to every column, even if the group extensions inside a column do not split.

Use word length $n$, $G=A^n$, $D=|G|$ and $\varepsilon=\sqrt{2/n}$. In this proof the position of a temperature $u$ is $(-\varepsilon u,0)$, so positive means to the left. The hub is $(0,h)$. Reuse $K_j,H_j$ for their word powers and put
$$
     d_j=[H_j:H_{j-1}],\qquad l_j=\log d_j,\qquad L=\log D=\sum_j l_j .
$$
Write characters additively. Move the entire list by a real $s$, so $t_j=y_j+s$. On any compact range take $M>\max_{i,j}|t_{ij}|$. In each column use the following array with independent $\chi,\psi\in G^*$ and coefficient one on these assignments.
$$
\begin{array}{c|c}
       \text{site}&\text{reading}\\ \hline
       \text{hub}&\chi+\psi\\
       M &\chi\\
       t_j &\chi\bmod H_{j-1}\quad(1\le j\le r)\\
       -M &\psi\\
       0 &\psi
\end{array}
\qquad
 \text{score}=-\varepsilon\left(2ML-\tfrac12\sum_j t_j l_j\right).
                                                                    \tag{2}
$$
The hub alphabet is common across the columns. The sites and scores move affinely, even through all changes of sign. Leg formats can be kept fixed, with duplicate taps allowed at ties.

The single-column excess over $hL$ tends to zero as $h\to\infty$ after the word limit. This holds at **every** local sample, including over two. In fact (2) is a subgroup code, so AP-007.5a §3 gives the geometric cut calculation also at each prime. To check the score, consider a temperature cut $u$ on $(-M,M)$ away from ties. When the side of larger temperatures does not contain the hub the log rank is $L+1_{u<0}L$. For the side of smaller temperatures without the hub it is
$$
                         L+\sum_{j:t_j<u} l_j .
$$
Indeed on the side containing the hub one has a full $\chi$ or $\psi$ as well as their sum. Thus the rank is just the projection size on the other side. The two displayed values use the full symbol at the respective extreme and the additional information there. Average the two log ranks and subtract $L/2$, the corresponding average for the collapsed cloud. Integrating over the temperature interval gives $2ML-\tfrac12\sum_j t_j l_j$. The horizontal Gaussian factor gives $\varepsilon$ as in AP-007.3a §3. The exceptional directions with $|h g_2|\le\varepsilon M |g_1|$ cost $O_M(\varepsilon^2 L/h)=O_{M,b}(1/h)$ by the normal density and the rank bound. This proves the assertion.

Tensor each column with its right reading, for now positive, on a separate support. The matrix volume with these moving labels is finite and convex in $s$ on the chosen range by Gauss convexity and the pivot and identity bounds of AP-007.5a §4. Call it $F_M(s)$. It is important that only the labels change at the hub. The coefficient matrix and its row index remain untouched.

## 3. Identifications on the two tails

We use the following rule of AP-007.3a §1 and AP-007.5a §4. A cloud restriction between normalized single labels of limiting volume zero gives equality in the volume lattice, hence in all matrix lists. A cloud-only shared auxiliary symbol is free when given score minus its width times its log size. At a local place the maps used must be integral there. A **common** invertible integral hub change with integral inverse can be applied before the comparison. In the geometric case invertibility suffices.

Choose a set of representatives of $H_j/H_{j-1}$ inside $H_j$ for each $j$. Every $\chi$ has a unique expansion $\sum_j a_j$ in these representatives, by successively taking cosets in decreasing order of $j$. At $t_j$ the representatives $a_l$ for $l\ge j$ determine $\chi\bmod H_{j-1}$. In both constructions below supply independent $a_j$ shared on $[t_j,M]$, so that these readings are available. At $M$ take their sum.

**All $t_j\ge0$.** Start with the ordinary left reading of $x\in G$ at the hub and zero and of $x\bmod K_j$ at $t_j$. In addition to the $a_j$ supply $\psi$ on $[-M,0]$. At $t_j$ multiply by the character $a_j(x)$, which is readable there. At zero multiply by $\psi(x)$. Erase the cloud symbols of $x$. Apply the common Fourier change at the hub with kernel $D^{-1}\overline{\tau(x)}$, summing over $x$. The result imposes $\tau=\chi+\psi$ with coefficient one, precisely (2). The map at the hub commutes with the cloud operations. The roots of unity and the Fourier matrix with its inverse are integral at every place over an odd prime. The total width charge including the original reading, in units of $\varepsilon$, is
$$
          \tfrac12\sum_j t_j l_j+\sum_j(M-t_j)l_j+ML
                          =2ML-\tfrac12\sum_j t_j l_j .
$$
Thus the volume on this tail is the original positive left reading together with the other right labels, for the geometric and odd prime tables.

**All $t_j\le0$.** Start instead with the ordinary right reading of $\tau\in G^*$ at the hub and zero and of $\tau\bmod H_{j-1}$ at $t_j$. Its right weights are $-t_j$. We give the integral checks producing (2). In addition to the $a_j$ supply

* $u_r=\psi$ shared on $[-M,t_r]$,
* an independent $u_j\in H_j$ on $[t_{j+1},t_j]$ for $1\le j<r$.

Put $u_0=0$. Fix representative functions $s_j$ for $G^*/H_j$, with $s_r=0$ and $s_0(\tau)=\tau$. At $t_j$ check
$$
    u_{j-1}=u_j+a_j+s_j(\tau\bmod H_j)
                              -s_{j-1}(\tau\bmod H_{j-1}).           \tag{3}
$$
All entries are readable at the checking site. Summing these equations gives $\tau=\psi+\chi$. Conversely for any such assignment, (3) determines the intermediate labels uniquely. In fact
$$
        u_j=\psi+\sum_{l>j}a_l-s_j(\tau\bmod H_j)\ \in H_j .
$$
At zero output $\psi=\tau-\sum_j a_j$. All $a_j$ are present there. Erase the other spare readings. This gives (2) with no multiplicity, even for nonsplit subgroup chains. For the charge use
$$
 (M+t_r)L+\sum_{j<r}(t_j-t_{j+1})\log|H_j|
                         =ML+\sum_j t_j l_j .
$$
The extra symbols therefore cost $2ML$ after including the $a_j$. The original reading costs $-\tfrac12\sum_j t_j l_j$. This proves the claimed identification with an ordinary right reading, now at **every** prime.

## 4. Convexity, the raise and the arithmetic conclusion

Fix the positive right labels and shifts. On the two outer tails the values of $F_M$ are independent of $M$ wherever defined, for $J$ and the odd prime tables. They are bounded above uniformly as $s$ tends to either infinity. Indeed a common increase of all the positive weights on either tail is nonincreasing in volume by [AP-007.11a §3](separating-opposite-readings-of-the-same-word.md). For the right tail in the dual alphabet apply that argument on just this separate factor. With all other weights set to zero the common direction gives the same full reading in every column, so the geometric value of that direction is zero. Integral domination and convexity give the same monotonicity locally. Clear denominators if necessary.

Take any $s_-$ on the negative tail and $s_+$ on the positive tail. Bound the value at $s_+$ by its chord between $s_-$ and a point arbitrarily far to the right, choosing a large enough $M$ for each comparison. This gives $F_M(s_+)\le F_M(s_-)$. Taking the other chord arbitrarily far left gives equality. No independence of the intermediate values from $M$ is needed.

Now raise the first family to $X+a$ and use the two tail parameters $s_+=a$, $s_-=-a$ with $a$ large. The ordinary lists just identified use $Y+a$ on the left and $Y^\vee+a$ on the right, respectively. Send $a$ to infinity. The separate-word description of AP-007.11a §3 gives exactly the signed mixed value and the common right raise gives the signed right value. This proves (1).

Consequently all generated generic ranks agree under this substitution, by differentiation after adjoining the identity with a variable shift. At odd primes **every depth** agrees, by [AP-006.14d §§3–4](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md), since the substitution commutes with the dilations and zero inputs there. Thus for integral $B$, any finite set $S$ of odd primes, any $z>0$ and every $a\in\partial_\beta J$, the original tables satisfy
$$
  0\le 2\sum_{p\in S}\log p\,(J-f_p)
          \le\log\det(B\operatorname{diag}(z)B^t)-a\cdot\log z        \tag{4}
$$
by [AP-007.4b](prime-volumes-on-the-full-word-space.md). The same removal of the error holds for the ordered inequality AP-007.11d (5) at these primes.

For an all-prime construction on the indicated family, take the right side of (1) at **every** prime. By (1) this changes at most the table at two, preserves the entire generic geometry and has (4) and the ordered estimate with arbitrary prime sets. This gives all the corresponding integral diagrams by the same reconstruction. The prescription respects padding by independent group factors and products, and leaves the pure right table intact. In particular it works for arbitrary lists on four letters at the left and arbitrary right alphabets of the prescribed binary sizes. It is defined on a fixed group alphabet at the left, with all its quotient flags at once.

On just two left flags the original and transported tables agree even at two. Indeed their pair laws agree by the generic assertion, and [AP-007.11e](scalar-disintegration-from-residue-ranks.md) integrates precisely that law against the right table in either case. In general the normalized Fourier change in §3 has a denominator at two. For a nontrivial binary-sized group, its unnormalized character matrix reduces to rank one at a place above two, since every character value is a root of unity of power-of-two order. This rules out using that matrix as an integral hub isomorphism there, but does not show that the two local tables differ. The proof does not identify those two local tables in general or extend the sharp bound for the original ones to arbitrary recodings of sixteen letters. Paper proof.
