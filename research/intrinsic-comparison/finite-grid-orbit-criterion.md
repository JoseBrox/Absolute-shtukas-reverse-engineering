# An integral orbit certificate, and a three-color boundary at thirds

These are extensions of [the three-versus-four one-cut threshold](finite-grid-witness-lower-bound.md). They concern whether one *finite* packet can serve an entire rational-grid language, rather than the finite-list theorem. No statement about archimedean costs is made.

## A single Smith test sufficient for a universal integral packet

Give $E=\mathbf Z^d$ finitely many candidate flags $F_c$ on the prescribed grids, each with a unimodular adapted basis. Let $\mathfrak p_c\subseteq\operatorname{End}(E)$ be the endomorphisms preserving every step of $F_c$: in an adapted basis these are the block upper triangular matrices. The quotients are free. Form the integer map
$$
 \Theta:\operatorname{End}(E)\longrightarrow\bigoplus_c\operatorname{End}(E)/\mathfrak p_c,
 \qquad X\longmapsto (X\bmod\mathfrak p_c)_c.
$$
**Certificate.** If the cokernel is zero (including the integral Smith divisors, not just full rational rank), then $F$ itself realizes all rational ranks and all prime/depth image lengths of the entire native raw language on these grids, and hence the specified CP120-U primitive language. Finite tensor products of individually certified packets do so for the corresponding product language. This is a sufficient condition; failure of this test alone is not a negative theorem.

At multiplicity $n$ use $F\otimes\mathbf Z^n$. Its stabilizer endomorphism modules and their quotients are the original ones tensored with $M_n(\mathbf Z)$ by the adapted block form. Its map is therefore $\Theta\otimes1$, still onto. Choose adapted frames $f_c$ of this amplified tuple. Over any field consider parameter matrices $G$ invertible and independent $P_c$ invertible block upper triangular in the column coordinates of their respective frames. The morphism
$$
 (G,(P_c)_c)\longmapsto (Gf_cP_c)_c
$$
into the product of general linear matrix spaces has surjective differential at the identities. Indeed the free $P_c$-directions fill precisely the within-flag directions and $\Theta$ fills their joint quotient. In smooth local coordinates an appropriate maximal Jacobian minor is nonzero there; consequently the morphism is dominant. Equivalently, on the pointed formal neighborhoods a suitable equal-dimensional set of input coordinates has an invertible linear change and hence admits a formal inverse by solving one degree at a time. This argument works in every characteristic. In particular substitution in the generic integral frame variables cannot kill modulo $p$ any polynomial of nonzero reduction.

For each $p$ take the Gauss valuation on the independent coefficients of the orbit parameters. Any nonzero minor of a test matrix has the same $p$-content valuation as before substitution, by applying the preceding nonvanishing assertion to the minor divided by its $p$-content. Rational nonvanishing is preserved as well. In these parameter DVRs the generic $G,P_c$ are invertible, so the resulting flags are common conjugates of the fixed amplified flags; the $P_c$ preserve all named down-sets in the raw language. Each generic rank or length is thus exactly $n$ times the corresponding value on $F$. For products, parameterize axes independently and multiply the repetition counts. All actual specializations are bounded by these generic rank and content readings, and the proposed packet itself attains them; [CP121-U](product-universality.md) supplies the native interpretation. Finite raw tests recover each fixed primitive calculation as in [the joint witness theorem](finite-grid-joint-witness.md), so no new flag tuple is needed for it. For example, two opposite flags of arbitrary grid lengths pass the criterion: in a common coordinate basis, their two quotients require two disjoint sets of matrix-entry positions, including any grouping of consecutive steps.

## Three colors with two cuts each can already encode one arbitrary operator

Give three colors steps $P_i\subseteq H_i$ of masses $1/3,2/3$ respectively, in packet dimension $3n$. Require the raw sum map $P_1\oplus P_2\oplus P_3\to E$ and each $P_j\oplus H_i\to E$ for $j\ne i$ to be injective. For a tuple attaining them, $E=P_1\oplus P_2\oplus P_3$ and $H_i\cap(P_j\oplus P_k)$ is the graph of an isomorphism $P_j\to P_k$: it has dimension $n$ since $P_i\subseteq H_i$, and intersects neither coordinate subspace. Denote the three isomorphisms in cyclic order by $A:P_1\to P_2$, $B:P_2\to P_3$, $C:P_3\to P_1$. Put $T=CBA$.

To test the orbit of $x_r\in P_1$ through a full cycle, introduce $y_r\in P_2,z_r\in P_3$ and an auxiliary copy of each required $H_i$. Impose by raw scalar equations
$$
 x_r+y_r\in H_3,\qquad y_r+z_r\in H_1,\qquad z_r+x_{r+1}\in H_2
$$
(the displayed sums equal the respective new auxiliary variables). Then $x_{r+1}=Tx_r$, and all auxiliaries are uniquely specified. Chain these tests and impose $\sum a_rx_r=0$ to present $\ker f(T)$ for any given $f(t)=\sum a_rt^r$. Conversely arbitrary invertible $A,B,C$ give valid marked chains by adjoining $P_i$ to the corresponding graph in the other two summands. In particular choose $A=B=I,C=tI$ for a rational $t\ne0$ not a root of $f$. Thus the native raw kernel is zero for each nonzero integer $f$, but the characteristic polynomial of any one finite rational $T$, after clearing denominators, gives a nonzero kernel on that finite tuple. No single finite rational packet realizes the whole three-color thirds-grid language.

Taking $f$ modulo $p$ to be the product of all monic irreducibles of degrees at most $N$ gives, as in the half-grid note, a single block direct sum of controls and recurrence whose native residue-field rank requires $n\ge N+1$ and is attained at $n=N+1$. Choose $A=B=I$ and $C$ multiplication by a field generator of degree $N+1$; lift the graphs to integral saturated chains using graph shears. This illustrates why single-cut positive conclusions, even with three given colors, cannot be extended to arbitrary refinements without a new argument.
