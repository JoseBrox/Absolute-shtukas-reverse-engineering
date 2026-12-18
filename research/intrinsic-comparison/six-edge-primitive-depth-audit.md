# Final-rank obstruction and a stronger primitive depth comparison

The six-edge prototype-alias lattice and its simultaneous primitive word controls give two further adversarial checks. One rules out a price normalized only by final primitive rank. The other shows that even the **two** Smith lists of the raw constraint and the bordered raw stack, if retained without their relative data, do not generally determine primitive depths. Both use actual shared marked lattices, not equality inferred from a Gaussian pair law.

## One primitive output rank can carry arbitrary depth

Take a repeated triangle vacancy family of cyclic group $G=\mathbb Z/q^m$ (such as the dyadic doubling chain or a fixed-prime transducer) and use the exact prototype-alias extensions to activate all six physical parity edges. Let $a$ be a primitive root difference represented by the record with the initial tag in slot zero, minus the baseline. Its insertion in the slot-zero vacancy quotient generates $G$. On the word $S=\{1,2,3\}$ use just the primitive **root line**
$$
                        T=\mathbb Z a\otimes e_S,
$$
not the full coefficient word space. The input generator used here is an actual root direction with unit coefficients; its charge is not a scalar $q^m$ weight in the raw matrix.

Use $A(u,t)=Iu-t$ on the six-edge joint source plus this line, and output $P(u,t)=t$. At the all-high scalar state, the image of $P\ker_{\mathbb Z}A$ is exactly $q^m T$: the primitive word lies in the rational vacancy image and the image of its generator in the integral cokernel is the chosen generator of order $q^m$. Thus the primitive output has rank **one** and charge $q^m$ in its saturation. The bordered stack is integrally equivalent to the original six-edge raw matrix and a unit root-word column; its maximal scalar minor in the effective target is a unit. The raw stack rank grows with the input family, so no raw-rank-normalized bound is contradicted.

On the fixed Gaussian sheet the all-high-only cell has positive mass $w$ independent of $m$, and the primitive output rank is at most one on **every** scalar cell. Hence the final-output-rank-normalized charge is unbounded, since the total log charge is at least $wm\log q$ and the mean rank is at most one. This is a genuine obstruction to replacing the raw control-stack normalization by final primitive rank. If desired retain the simultaneous spectator output $P=(Jv,t)$ instead; its all-high rank is 19 (18 alias directions plus one word) and its rank stays uniformly bounded throughout the scalar cells, so the same obstruction remains.

## Both raw Smith profiles can agree while primitive depth differs

Use two independent coefficient components of the **same residual six-edge sheet**, each with the prototype-alias attachment. Let their vacancy groups be $G=\mathbb Z/p^2$ and $H=\mathbb Z/p$ at the all-high state, and choose one primitive root line in each slot-zero vacancy word whose insertion generates the corresponding group. These are supplied, for example, by two versus one dyadic doubling blocks for $p=2$. Write $I_G,I_H$ for the actual raw maps of their respective six-edge parity cuts, and $t,w$ for the scalar coordinates of the two chosen word lines, with inclusions $T_G t,T_H w$. Introduce one additional free word coordinate $s$. Retain the common constraint
$$
          F=(I_G u - T_Gt,\ I_H v - T_Hw)
$$
in both comparisons. Consider the two declared kernel outputs
$$
 \begin{array}{ll}
 A_{\rm short}=(F,w),&P_{\rm short}=(t,s),\\
 A_{\rm long}=(F,t+p s),&P_{\rm long}=(w,s).
 \end{array}
$$
Auxiliary scalar rows in this notation are ordinary coordinate-word rows, or equivalently full external scalar rows with their unused physical word coordinates free. The two full bordered raw matrices are integrally equivalent to the **same** block diagonal $I_G\oplus I_H\oplus I_3$: use the three available output rows $t,w,s$ to eliminate all off-diagonal entries, including $p s$ in the second comparison. Thus their full raw Smith profiles agree literally, at all primes and depths. Their effective scalar coefficient height also remains unit after these integral row operations.

The two raw **constraint-only** profiles agree at the all-high state as well. In the first, the row $w$ separates with a unit pivot, leaving the full $H$ component and removing the controlled $G$ vacancy charge by its generating line $T_G$. In the second, the unit pivot on $t$ (using the row $t+p s$) replaces that line by $pT_G$, so its controlled vacancy quotient is $G/pG\simeq\mathbb Z/p$; the line $T_H$ removes the corresponding $H$ component. All other occupancy summands are unchanged. Both constraints have the same rational rank and precisely one surviving $p$ factor of that chosen vacancy pair, hence the same complete nonzero Smith profiles, not just equal total costs.

On the common kernel $F=0$, however, the actual auxiliary conditions are $t\in p^2\mathbb Z$ and $w\in p\mathbb Z$, independently, with $s$ free. Therefore:
* with $w=0$ the output lattice is $p^2\mathbb Z\oplus\mathbb Z$, with charge $\mathbb Z/p^2$;
* with $t+p s=0$ the output lattice is $p\mathbb Z\oplus p\mathbb Z$, with charge $(\mathbb Z/p)^2$.

Both primitive outputs have rank two, total logarithmic charge $2\log p$, and different second layers. So the counterexample concerns depth information, not a discrepancy in the total in this stronger two-profile comparison. It does not contradict a primitive theorem using extra joint high-resolution tests or marked data: it specifically excludes reconstructing those layers from the separate Smith lists of $A$ and $(A,P)$ alone. The simpler $c=0,1,2$ control demonstrates a total-charge discrepancy when only the bordered list is kept.

These statements are about the stated all-high cell of one genuine shared lattice. They do not assert that the raw constraint profiles agree on other Gaussian scalar statuses. The finite-state Gaussian model can evaluate all these tests on the same actual grid, but the equal-profile counterexample needs only the indicated cell. All six parity edges are active in each coefficient component by the explicit prototype-alias construction.

**Independent checks.** The [exact checker](../../computations/six_edge_primitive_depth_audit.py) uses actual raw occupancy matrices from the two six-edge components and column Hermite reduction of the bordered image to recover the primitive output without saturating its actual integer image. Exact Smith checks compare both raw lists and the two depth profiles. The rank-one controls also check transfer charge directly for multiple block lengths and scalar coefficients.
