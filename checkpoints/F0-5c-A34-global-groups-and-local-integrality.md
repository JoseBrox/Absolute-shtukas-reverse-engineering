# A199. The unrestricted modulus-32 group and integral local synchronization

We use the weight-four fiber, the notation of [A197](F0-5c-A34-exact-global-modulus-thirty-two.md), and the compact/discrete duality of AP124.

## A forced loss by modulus 256

AP124 embeds $A=K_1^\vee$ in $B=H^2(G_{\mathbb Q,S},L)$ with finite quotient of exponent sixteen. The newly determined $K_1[16]$ shows that $8A$ is procyclic. Hence $128B\subseteq8A$ is procyclic too. For a finitely generated $\mathbb Z_2$-module the number of generators of $128B$ is its rank plus the number of its cyclic torsion factors of order at least 256. Using the coefficient exact sequence for $I_n$ and $\operatorname{rk}H^1(G,L)=2+\operatorname{rk}B$, we obtain
$$
                 \dim I_8\le8<9=\dim I_5.
$$
Consequently at least one cyclic torsion factor of $B$ has exact order 32, 64, or 128. No factor has exact order sixteen. The forced drop concerns the actual global residual space on this fiber; its first position among the three indicated transitions remains undetermined.

There is a finer size constraint. Besides the CB73/A175 factors of orders $2,4,8$ with multiplicities $20,4,2$, exactly two remaining factors of $B$ have length at least five when a free summand is counted as having infinite length. The shorter one has length $s\in\{5,6,7\}$. If $A$ is finite, write $2^h$ for the order of its unique longest factor, with $h\ge4$. Since $|B/A|=2^{37}$ and $\log_2|A|=h+5$, the longer factor of $B$ has order $2^{h+8-s}$. If $A$ has rank one, the longer factor is free, while the inclusion of the free quotients $A/A_{\rm tors}\to B/B_{\rm tors}$ has index $2^{8-s}$. These identities follow by subtracting $20+2\cdot4+3\cdot2=34$ from the logarithm of the torsion size (and keeping the free index in the rank-one case).

The specified $\beta$ also has an unrestricted global lift to $T/32$. Indeed $2\beta$ is locally a coboundary modulo 32, so $\beta$ at each place agrees modulo sixteen with an integral half-principal cocycle. Each local connecting obstruction therefore vanishes. The global obstruction is in $H^2(G,T/2)$ and is detected by its localizations by CB72. This gives another compatible stage for the unrestricted primal class; it does not assert local fineness at that additional stage.

By A175's abstract coefficient splitting, the complete unrestricted dual group at this precision is
$$
 H^1(G,L/32)\simeq(\mathbb Z/2)^{25}\oplus(\mathbb Z/4)^4
                  \oplus(\mathbb Z/8)^2\oplus(\mathbb Z/32)^4,
     \qquad |H^1(G,L/32)|=2^{59}.
$$
The twenty-five elementary factors include the five integral degree-one torsion classes. The four order-thirty-two factors combine the free degree-one reductions and the highest torsion layer of degree two; their total is fixed by $\dim I_5-5=4$.

## Exactly one residual dimension fails integral localization modulo sixteen

Write \(J_m\subseteq H^1(G,L/2)\) for residuals having a single global representative modulo \(2^m\) which lifts integrally locally everywhere. The same \(J_m\) results if one requires this representative to lift one further step globally. Indeed its next obstruction is in \(H^2(G,L/2)\) and vanishes at every place. The residual module is trivial and the residual strict dual is zero (CB72/A173), so global localization detects this obstruction. For the global connecting map \(\delta_2\), one has at every \(m\ge1\)
\[
                 J_m=\delta_2^{-1}\big(2^{m-1}A[2^m]\big).
\]
Here \(A=\ker(H^2(G,L)\to\bigoplus_v H^2(G_v,L))\). In one direction apply the coefficient boundary to a locally integral representative. Conversely take \(b\in A[2^m]\) with \(2^{m-1}b=\delta_2(c)\). Lift it through the surjection \(F_m\to B[2^m]\). Its residual differs from \(c\) by the reduction of an integral global class, which can be added back. Each local boundary is zero, giving a local integral lift of the same representative. At good primes one can take unramified integral lifts.

By [A183](F0-5c-A34-fine-divisibility.md) and [A197](F0-5c-A34-exact-global-modulus-thirty-two.md), the numbers of factors of \(K_1\) of length at least \(1,2,3,4\), including divisible factors, are \(4,2,2,1\). Hence
\[
             (\dim J_1,\dim J_2,\dim J_3,\dim J_4)=(11,9,9,8).
\]
Indeed \(\dim J_m=5+r+\#\{\text{finite factors of }A\text{ of length}\ge m\}\), where \(A=K_1^\vee\) and its rank is \(r-2\). Thus [A195](F0-5c-A34-synchronized-mod-eight.md) is sharp: all 512 modulus-32 residual classes have a global representative with integral localizations modulo eight, but exactly 256 have one with integral localizations modulo sixteen. In particular \(J_2=J_3=I_4=I_5\), with \(J_4\) a codimension-one subspace, by \(J_3\subseteq I_4\), equality of dimensions and nestedness. The equations do not identify the missing hyperplane by explicit valuations.

The exact result at 32 and [A184](F0-5c-A34-canonical-digits.md) also show that all four marked triples \(4(u,u,v)\) occur there, each on a fiber of exactly 128 residual classes.
