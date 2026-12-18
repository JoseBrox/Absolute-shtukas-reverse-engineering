# Sharp graph-generated observations of the actual folded triangular detector

The inputs are the actual pure order-72 group of [CP-283](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/221b09390099cfa4269ffd1fcbd28b963f0b08da/research/intrinsic-comparison/full-six-disjoint-folded-rechart.md), the actual six old CP-216 plus matchings and folded read lattices in [CP-286](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a541dc9), the [supported triangular detector, CP-284](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f202a067c10ffc437a587a5b611682aa6578f98a/research/intrinsic-comparison/supported-triangular-parity-and-branch-budget.md), and the actual connected signed four-orbit source of the folded 72 mixed Beal graph experiment. We keep the 2-versus-3 **changed graph** calculation distinct from transported source arithmetic. No full-shtuka, all-mark equivariance, or new Beal pivot at 3 is being claimed.

## 1. Two actual changed graph rows are an optimal all-six completion

Use actual old word labels $0,\ldots,15$ with binary site masks $(i,j,k,l)=(8,4,2,1)$, and matching pairs $A=(i,j)$, $B=(k,l)$. Within either pair write the physical basis $(c,b,a,d)=(00,01,10,11)$. An old plus-color $R_f$ for $f$ of Hamming weight two has rows $r_w=e_w^\vee+e_{w\mathbin{\oplus}f}^\vee$, one per matched pair. Put $R=\bigoplus_f R_f$. Its exact integral row lattice $M$ consists of rows with even sum on each old total-parity lane, hence $V^\vee/M=(\mathbb Z/2)^2$. For example a spanning tree reduces the unit edges and an odd cycle gives 2 in each component.

Let $S_A$ fix $c,b,d$ and send $a\mapsto-a-b$ in the first pair, a true order-two element of the actual 72 group $G$. Take the actual old cross color $f=j+k=6$. The two additional readings
\[
            P=\begin{pmatrix}r_0S_A\\r_1S_A\end{pmatrix}
\]
are specific rows of the genuinely changed external matching $R_fS_A$. In fact
\[
          r_0S_A=r_0-e_{10}^\vee,\qquad
          r_1S_A=r_1-e_{11}^\vee .
\]
The endpoints $0,6$ and $1,7$ have their middle endpoint in the first-pair $b$ row. Its folded coefficient is $b^\vee-a^\vee$ and the other endpoint is extreme. Thus modulo $M$ these two actual graph-generated readings are the even and odd coordinate pins (no added arbitrary synthetic observation is necessary). The read $(R,P)$ is split injective integrally with all 16 Smith entries 1, including at 2 and 3. The old parity constants are precisely the mod-2 kernel of $R$. The fold sends two independent classes outside that kernel (test the same two original cross rows on it), so two port rows are necessary for full folded transport of arbitrary inputs with the six old rows retained. With an integral left inverse $J$, the exact transport on redundant observations is $D_g=1-(R,P)J+(R,P)gJ$; this yields the genuine group law and does not presume that either raw port value stays stationary.

The *isolated* original triangular cut requires no new port: it is supported on the actual double-middle coordinate block, invariant as a block under the pure group. A cross color pairs every such coordinate with a distinct double-extreme coordinate, zero on this supported input. Therefore the original graph row restriction already has an integral left inverse there, even after any actual folded $B$-section or projection supported in this block. In particular the original weighted folded-section detector's $1/28$ base-depth gap (the checked $d=7,K=4$ example) is carried literally with unchanged normalization and unchanged named inherited source. The full observer above additionally handles the **ambient** folded read and any actual old/folded projections; it cannot force a nonadapted inherited source to split. Its two ports are not an additional torsion charge on the detector.

For clarity on the connected signed Beal source, on its **four** orbit coordinates let $B_0$ be the actual inclusion with columns
\[
     e_t-e_{t\oplus(i+j)}-e_{t\oplus(i+k)}
          +e_{t\oplus(j+k)},\qquad 0\le t\le3.
\]
The first two marked old observations kill this input exactly. On the four $r_t$ with first endpoint $0,1,2,3$, $R_fB_0$ gives $2\lambda_t$ and $R_fS_AB_0$ gives $3\lambda_t$. The other four rows give $-2\lambda_t$ in some order, versus zero. Thus the *named bare* final graph matrices retain their distinct Smith $2^4$ and $3^4$; their joint observation recovers the orbit integral by $3\lambda-2\lambda$. The full old $RB_0$ has exactly $1^2,2^2$: the old last rows generate $2\mathbb Z^4$, while the old $i+l$ graph reads $\lambda_t-\lambda_{t\oplus3}$ in the actual first-extreme rows. The mod-2 kernel is exactly the two parity constants, each inside the orbit subspace (the orbits at $t=0,3$ and $t=1,2$). The same two rows $P$ therefore complete $RB_0$ minimally there and do not change the earlier zero conditions. All claims at 3 here are exact graph-image saturation for the displayed integral source, not a third local input to the analytic Beal comparison. Simultaneous conjugation of **all** source marks and reads preserves their original Smith profiles, instead of changing 2 to 3.

## 2. A sharp obstruction with only two whole graph blocks, and the same two repairing rows

For the original 72 group, reduce row spaces modulo 3. In each middle dual plane the covector $m=a^\vee+b^\vee$ is invariant: it evaluates to 1 on each of $a,b,-a-b$ in characteristic 3. The extreme sum $e=c^\vee+d^\vee$ is fixed integrally. Hence the two covectors
\[
       e_Ae_B+m_Am_B,\qquad e_Am_B+m_Ae_B
\]
are fixed by $G$ over $\mathbb F_3$. They are independent and lie in the row space of **every** old physical plus matching, being the sums over the edges of one or the other physical parity. Each whole block has row rank eight, including after any $G$ change. Thus any **two** such whole blocks, even with different old colors and different pure transforms, have rank at most 14 modulo 3. This is an obstruction to a primitive full-lane observer (and to evading all prime-3 costs by two bare pure-group blocks), not an obstruction to observing the supported block of §1.

The bound is sharp in its strong integral form. Write $\sigma$ for pair exchange, and take the two complete blocks
\[
            A_2=\binom{R_{j+k}}{R_{j+k}\sigma(1\otimes S_B)},
\]
where $S_B$ is the same local matrix on the second factor. Use the old first matching to quotient its rows by identifying $e_{w\oplus6}^\vee=-e_w^\vee$. In its representative order $0,1,2,3,8,9,10,11$, the remaining matrix is separated by parity. Its even and odd blocks in the induced order are
\[
 \begin{pmatrix}1&0&1&-1\\1&-1&0&-1\\1&0&-1&0\\0&1&0&-1\end{pmatrix},
 \qquad
 \begin{pmatrix}0&-1&1&-1\\1&-1&1&0\\0&-1&0&1\\-1&0&1&0\end{pmatrix}.
\]
Each determinant is $-3$, so their Smith profiles are each $(1,1,1,3)$. Before the two additional readings this is $1^{14},3^2$ on the full lane, with price $\log 3/8$ per full 16-word rank and no loss at 2. Adding the **same two** actual changed rows $P$ from §1 adds the fourth coordinate reader (up to sign) in each reduced block. In the first block append this reader to rows 1, 2, 4, and in the second to rows 1, 3, 4, with minor determinants $\pm1$ (or use the checker). Thus the observation becomes primitive; two additional individual graph rows are necessary by the rank bound modulo 3. Equivalently a third whole changed matching suffices, and three whole blocks are optimal within the pure group if nothing smaller than whole blocks may be added. This gives one compatible pair of real marked extra rows that is sharp at 2 for full old $R$ and at 3 for this compressed observer, not an identification of the two starting observers.

## 3. A sharp separate graph-generated port tradeoff

This is a stricter optional typing: require the additional port row lattice $Q$ to be separately stable under $G$, and generated by **single actual old or $G$-transformed plus rows**, not arbitrary coordinate reads or their chosen linear combinations. Its values may still be mixed with old reads in other output equations. By parity each generating row is even or odd, so $Q$ is their direct sum, and it must distinguish both old constants modulo 2. Write $W^*=\langle b^\vee,a^\vee\rangle$ for the middle dual plane and $E^*=\langle c^\vee,d^\vee\rangle$ for the trivial extreme plane. The odd portion has rational dimension at least four: a nonzero row has a standard factor on a pair and a trivial factor on the other; varying just the first or second local groups separates their nonisomorphic rational components, and pair exchange forces both two-dimensional standard components. This rational dimension argument uses no integral averaging to construct ports.

For the even part a graph-generated detecting row is either an internal middle-to-middle plus row or a cross row. An internal two-extreme row lies in the trivial extreme sector and sums to zero mod 2 there, under every pure transform. A detecting internal row lies instead in the $W_A^*\otimes W_B^*$ type, of dimension four. Its actual orbit generates precisely
\[
         Q_{\rm int}=(\Lambda_A\otimes W_B^*)+
                              (W_A^*\otimes\Lambda_B)
\]
where $\Lambda$ is the orbit span of $(1,1)$ in the middle dual: it is generated by $(1,1),(-2,1),(1,-2)$, and has index three. One internal row orbit contains the first summand by independent actions, and pair exchange supplies the other. Its standalone quotient in the full middle tensor is $(W_A^*/\Lambda_A)\otimes(W_B^*/\Lambda_B)=\mathbb Z/3$. Cross even rows have both nonzero middle tensor and a nonzero trivial extreme-tensor component, hence require at least dimension five. This proves that the least separate graph-generated port rank is **eight**; at eight its even portion has unavoidable standalone triadic saturation factor 3. This triadic factor belongs to the port row locus itself, not the completed $(R,Q)$, which is already primitive at odd primes.

Attainment: take the even internal row orbit in $Q_{\rm int}$ and the odd orbit of an old cross row pairing $c_A\otimes v_B$ with $u_A\otimes c_B$, with $u_A,v_B$ the indicated middle coordinate words of that cross color. The odd orbit spans the primitive rank-four module $W_A^*\otimes c_B^\vee+c_A^\vee\otimes W_B^*$. In fact a middle coordinate functional has orbit
\[
  \mathcal U=\{(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)\};
\]
differences among these already span the whole dual middle plane, and the two local group actions vary the two halves independently. Both chosen modules detect their parity constant (invert the index 3 mod 2 in the even, and use different coordinate orbit values in the odd). If the standalone graph-generated port module must itself be primitive, rank **nine** is necessary and sufficient: replace the even orbit by that of the old cross row at $c_Ac_B$ plus its middle-middle mate. This orbit has fixed extreme term $c_A^\vee c_B^\vee$ and its independently varied middle tensor terms generate the entire tensor by subtracting two orbit rows; it therefore spans the primitive direct-sum module of rank five. Together with the same odd module this is primitive of rank nine. In these constructions each module can also be given a basis **of actual transformed graph rows**, not just an abstract free basis: the checker gives explicit determinant-3/determinant-1 witnesses from the displayed orbits. These rank/data costs are distinct from the cost of two mixed graph-generated outputs in §1 or the five separately transforming but unrestricted coordinate-linear ports.

## 4. Why the two-whole-block obstruction stops at the pure 72 group

The actual signed CP-283 transition used on the two-fold chart overlap also fixes both extremes, but has middle action $T_A=-S_A$ (it sends $b\mapsto-b$, $a\mapsto a+b$). If both actual operations are allowed on the pure overlap, their composite gives the central middle sign $Z_A=-I$ on the first middle and identity on the extremes. This is **not** an element of the original 72 group in that position. Let $C_A$ be the genuine order-three cycle of the three middle rays, so $C_A^2+C_A+1=0$ on the plane. Use the actual transition word $g_A=Z_A C_A$. Now $g_A-1=C_A^2$ is unimodular on the middle and zero on the extremes. For any old cross color each of its eight graph rows joins one first-pair middle word to one first-pair extreme word, with the $B$ labels bijectively matched. Subtracting the old block from its $g_A$-changed block gives all middle reads by a unit block matrix; the old block then gives all the extreme reads. Thus $(R_{\rm cross},R_{\rm cross}g_A)$ already has $1^{16}$ at every prime with just two whole blocks and no free pins. Two are minimal by rank. This does not mean there is an all-224 symmetry, or that an older read can be replaced while preserving its named source arithmetic. It is an exact scope escape for the observer when both genuine signed transitions and the pure operation are admitted as reads on their common pure ambient chart.
