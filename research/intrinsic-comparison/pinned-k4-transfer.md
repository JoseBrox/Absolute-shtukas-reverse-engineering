# Exact pinned K4 transfer and its spectator-attachment obstruction

This is a distinct raw language from the **parity-only** one. In addition to positive binary parity half-cuts allow designated coordinate pin spaces with the same coefficient columns. Such a pin is an actual coordinate sublattice on the auxiliary four-bit **residual sheet**; it is not being identified with a calibrated physical Gaussian mark. This permits exact transfer multiplicities and a controlled six-edge extension. All statements below are on fixed actual integral lattices, not on separate prime witnesses.

## Four exact copies of a triangle vacancy group

Use physical triangle $012$ and spectator $3$. For each edge $f$ in the triangle put coefficient sublattice $A_f$ on its positive parity cut. If $i$ is the third triangle vertex (opposite $f$), also put these same columns on the coordinate pin
$$
              \mathbb Z e_{\{i\}}\oplus\mathbb Z e_{\{i,3\}} .
$$
This pin just prescribes one triangle word and is the identity on the spectator. Equivalently in the binary residual sheet it is the intersection of one upper and two lower unary coordinate steps on the triangle, without restricting the spectator. Assume the union of triangle scalar columns spans $K$ integrally, as it does for the connected graphic encoders.

Write $P_i=A_{\{0,1,2\}\setminus\{i\}}$. Let
$$
            G=\operatorname{coker}\left(K\longrightarrow
                                      \bigoplus_{i=0}^2 K/P_i\right)
$$
where the arrow is diagonal. As before, in the two-particle sector of the triangle the absent-site coordinates have these exact pin quotients and the move image is precisely the indicated diagonal. In the **one-particle** sector of the triangle the new pin puts exactly $P_i$ on occupied site $i$; the move from edge $jk$ is again its diagonal coefficient on the two other sites, while its missing third coordinate is already pinned. Thus the one-particle presentation is the very same map, over $\mathbb Z$, including all primes and depths. When there are three triangle particles the pins from its positive cuts span $K$, so the cokernel is zero; when there are none it is free $K$. Multiplying by the spectator therefore gives the exact occupancy cokernels
$$
              K,\quad K\oplus G,\quad G^2,\quad G,\quad 0
$$
in order $0,1,2,3,4$. In particular the entire torsion is **four copies of** $\operatorname{Tor}G$, with no elementary dyadic surplus. This statement includes finite or free vacancy groups.

The arbitrary graphic triangle tuple encoders apply with no change. In particular for the cyclic Mahler-measure prime escape, this doubles the rate in the allowed **pinned** sheet to the lower supremum $m(1+x+y)/4\approx0.0807665$ per $16r$ target normalization. The pure fixed-prime block of length 51 with transfer $1{,}140{,}973$ similarly gives $\log(1{,}140{,}973)/(4\cdot51)\approx0.0683696$ above every fixed depth at this prime, and the 47-relation block at 2 gives $18\log2/(4\cdot47)$. This assertion for the pure mode uses exactly the whole-group formulas just proved. These controls can be kept as fixed residual-coordinate pins while the parity split centers are Gaussian-refined; the cell with all relevant parity cuts high-only has fixed positive mass, so its lower charge is multiplied by that mass. There is no claim that these additional pins are automatic in the unpinned split comparison.

Within this particular graphical pinned triangle protocol the three-color Laplace bound on the vacancy matrix gives a uniform total upper $\log3/12$ (four copies of cost at most $r\log3/3$, divided by $16r$). This nearly brackets the explicit escaping lower, but does not prove that the lower or upper is attained over all admissible arrays.

## Exact effect of adding the three spectator edges

Now suppose the pinned triangle vacancy group $G$ is **finite**. Let $\psi_j:K\to G$ denote coefficient insertion in its $j$th vacancy coordinate; identify the same maps in the corresponding one-particle occupied coordinates. Add positive **parity-only** columns on spectator edges $i3$, with coefficient sublattices $L_i$, keeping all old pins and columns. Assume $L=\sum_i L_i$ is primitive in $K$, as it is for unions of a common TU scalar column list. No other pin is added on the spectator edges.

Define $D_1\subseteq G$, $R_2\subseteq G^2$ and $D_3\subseteq G$ by
$$
\begin{aligned}
 D_1&=\{\ \textstyle\sum_i\psi_i(b_i):\ b_i\in L_i,\ \sum_i b_i=0\ \},\\
 R_2&=\left\langle (\psi_i(b),0),\ (\psi_j(b),\psi_k(b)),\
                     (\psi_k(b),\psi_j(b)):
            b\in L_i,\ \{i,j,k\}=\{0,1,2\}\right\rangle,\\
 D_3&=\textstyle\sum_{i,j}\psi_j(L_i).
\end{aligned}
$$
Then the **entire** torsion after adding these edges is
$$
                        G/D_1\ \oplus\ G^2/R_2\ \oplus\ G/D_3.       \tag{1}
$$
This is again integral, not only after localization. In occupancy one the old free spectator coordinate and its $G$ receive relations $(b,\psi_i(b))$. Project to the free group $K/L$; the kernel in $G$ is exactly quotient by $D_1$. The quotient by this finite kernel is $K/L$, hence free, so the indicated factor is exactly the torsion. In occupancy two, a pin at $i3$ sits in the triangle-singleton/spectator-occupied $G$ as $\psi_i(b)$. The two moves with spectator elsewhere in the triangle connect the occupied singleton at $j$ to the vacancy $k$, and the occupied singleton at $k$ to the vacancy $j$, respectively. These give the displayed pair relations in $G^2$. In occupancy three the move from the fully pinned triangle word to vacancy $i$ kills $\psi_i(b)$; the two pins containing $i3$ kill the other two vacancy insertions. Occupancies zero and four add no torsion. This proves (1) by reading the actual word columns.

It follows that, in this family, attaching edges can **only lose** torsion. Exact preservation of the order of $G^4$ is equivalent to $\psi_j(L_i)=0$ for every $i,j$: sufficiency is immediate from the formula, and if one image is nonzero then $D_3$ already removes a positive factor of the order. The restriction that $G$ is finite matters for this order test; no statement about a quotient of free groups creating torsion is inferred.

There are genuine six-edge instances with no loss and with controlled loss.
* For no loss, introduce two fresh alias records $(x,0,z')$ and $(x',0,z')$ (choose a used nonzero tag $x$ in slot zero, with $x',z'$ fresh). Their unit relations impose $z'=-x,\ x'=x$ and do not change the vacancy presentation. The coefficient root difference $b$ of the two records has zero image in every $\psi_j$. But their slot-zero formal tags differ, so $b$ is **not** in the intersection of the three original triangle root partitions. Use such roots as columns on the three extra edges; one may introduce distinct aliases for the three edges. This makes all six supports active on the same lattice without any additional charge loss, with only constant scalar rank overhead in a periodic family. It does not merely take a common root direction already in every triangle pin space.
* For controlled loss, add one primitive root $b$ on $i3$ with $\psi_i(b)=0$, $\psi_j(b)=g=-\psi_k(b)$, and use only charge-zero roots on the other new edges if desired. Then $D_1=0$, $R_2=\langle(g,-g)\rangle$, $D_3=\langle g\rangle$. Formula (1) becomes $G^2\oplus(G/\langle g\rangle)^2$. In a cyclic $G=\mathbb Z/p^m$, choose $g=p^j$ using a block-start tag in the prime-power transfer, and subtract the zero record from an explicit two-tag record with values $g,-g$ in slots $j,k$. The following unit-alias procedure produces this record from any existing tag $x$ of value $g$ in any slot $h$. If $h=j$, append the pair record $(x,y)$ with a fresh tag $y$ in slot $k$, imposing $y=-x$. If $h\ne j$, choose the third slot $\ell$ different from $h,j$, append the pair $(x,z)$ with fresh $z$ in slot $\ell$, and then append $(x',z)$ with fresh $x'$ in slot $j$. These enforce $z=-x$ and $x'=x$. If $\ell=k$ this second pair is the required record; otherwise append a final pair $(x',y)$ with fresh $y$ in slot $k$. Each pair introduces exactly one tag with a unit coefficient, so the group $G$ is unchanged. The constructed record has zero in the remaining slot and shares a tag with an earlier record, so it leaves the connected scalar-basis proof intact. This changes exactly two copies from depth $m$ to depth $j$, with the other two untouched (use block positions when transfer multiplies by $p^b$ per block, so $j$ is a multiple of $b$). The ratio of depths can thus tend to any prescribed point of $[0,1]$ in the long-block family.

## A split comparison for opposite-word pins on arbitrary K4

There is a separate relation that does not require the pinned triangle base. On arbitrary K4 with scalar edge spaces $A_f$ spanning $K$, put an **additional pin only** at the occupied word $f^c$ for each positive parity edge $f$. Name the occupancy-two words by their *absent* pairs. Let $C_2$ be their cokernel and $C_3$ the ordinary vacancy cokernel. Sending an absent pair $\{i,j\}$ to the sum of vacancy coordinates $i,j$ gives a map $F:C_2\to C_3$. An ordinary pin at absent $f^c$ vanishes because its coefficient lies in both corresponding pins. An extra pin at absent $f$ vanishes because its image is the diagonal move from that edge (the other two vacancy coordinates pin it). A move gives the same diagonal move, with a twice-counted common absent coordinate already pinned because it is outside the edge. Thus $F$ respects the actual relations.

Conversely send vacancy coordinate $i$ to the sum of the three absent pair words containing $i$. For a coefficient on any edge avoiding $i$, two of the terms give its move and the third is its ordinary pin, so the pinned vacancies vanish. A common diagonal coefficient maps to twice the sum of all six words. This vanishes: for a coefficient from edge $f$ the two special words are pinned by the old and new pins, and the remaining four occur in its two moves. Summing over edge coefficients spanning $K$ proves the factorization to $S:C_3\to C_2$. Directly $FS=2\,\mathrm{id}$ in $C_3$: the term on the chosen coordinate occurs three times and the other three coordinates contribute the diagonal relation. Hence after inverting two every vacancy group survives in occupancy two as a direct summand, with exact prime-depth consequence at odd primes. This is not a dyadic split assertion for arbitrary K4. The stronger four-copy result earlier used the triangle geometry and a different two-word pin protocol.

At (2), let (T) be the finite two-primary torsion in (C_3). On (T), the map (S) has kernel in (T[2]), and (F) maps the subgroup (S(T)) of the two-primary torsion in (C_2) onto (2T). The number of cyclic factors at depth at least (h) cannot increase when taking a subgroup or a quotient of a finite abelian two-group. Hence the occupancy-two count at depth (h) is at least the vacancy count at depth (h+1). Summing over depths, at most one vacancy layer per nonzero cyclic factor is lost in this lower comparison; this does not assert a two-primary split.

**Checks.** The [exact integer checks](../../computations/k4_pinned_transfer.py) build the same positive parity generators and coordinate pins, duplicate the spectator factors literally, and test preserved and deliberately killed transfer with all six edges active. These examples do not assert uniform control for a different threshold or comparison language. The exact formulas, not data extrapolation, supply the claims for all block lengths.
