# The faithful action on the marked probe is an internal action

Use the actual [CHAIN45](a-native-column-chain-for-the-Alpoge-comparison45.md) compiled presentation, at $p=2$ or $7$ and an integer depth $h\ge1$. Pad the scalar unit to the original occupied supports $s$. Write $U_h(s)$ for the window and $T_h(s)=P_{h-1}(s)/P_h(s)$ for its top one-unit layer. The equation matrix is the actual $M=v^\top$. With $m=12$ at 2 or $m=2$ at 7, let $(P_i,Z_i)$ denote the original signed detector pairs, with $\epsilon_i=-1$ at 2 and $+1$ at 7. The actual rows give the three identities
\[
 pP_i\ \text{is a column equation},\qquad MZ_i=p\epsilon_i e_{j_i},\qquad
 P_iZ_j=\epsilon_i\delta_{ij}.
\]

## Actual signed split maps and their depth transition

Write $K_h=\ker M$ in the $h$-window. The maps
\[
   P:K_h\longrightarrow T_h(s)^m,\qquad
   I(u)=\sum_j\epsilon_j Z_j u_j
\]
are defined by the indicated literal integer equations. The observation lands in $T_h$ since the actual equation implies $pP_i=0$ on $K_h$, and the $p$-kernel in the window is precisely the top layer. The column identity makes $I$ land in $K_h$, and the signed identities give $PI=1$. On the full compiled receiver these are inverses: the tracked primitive frame has factors $1,2,7$, all unit-factor coordinates vanish in $K_h$, and the remaining coordinates are exactly the original $P_i$. Therefore $x-IPx$ vanishes on the whole primitive frame.

For the local unsaturated 113-row receiver the two named dyadic observations split by the actual identities $2P_i\in\operatorname{row}_{\mathbf Z}L$, $LZ_i=0\bmod2$, and $P_iZ_j=-\delta_{ij}$. This establishes a split summand, not that the whole local raw kernel is these observations. The actual primitive local vector $-e_{40}+e_{42}+e_{43}+e_{44}+e_{45}$ is in the local stable kernel and is not in the top divisible strip.

The exact integer shift of [AP19a](the-valued-field-of-scalar-graphs.md#3-division-with-a-precise-loss-of-accuracy) identifies the padded $U_1(s)$ with $T_h(s)$ by multiplication by $p^{h-1}$. Insertion into the selected probe is $u\mapsto \epsilon_i p^{h-1}Z_i u$. Retraction reads $P_i$ and uses the unique class $u$ modulo $p$ solving $p^{h-1}u=P_i(x)\pmod {p^h}$. Conjugate the full first-window scalar graph action through these exact isomorphisms. Padding is isometric, so a nonzero scalar graph stays nonzero and the resulting action on each **internal** named probe is faithful. This is not multiplication on the top layer by an extra output-shifted scalar. A graph at higher depth that exists there restricts to the transported action of its reduction, but arbitrary first-window graphs need not lift.

Direct reduction to $k<h$ kills the top detector. The divided transition is the different finite equation operation $p^{h-k}y=x\bmod p^h$, followed by reading $y$ modulo $p^k$. For the top layer there is a solution, unique modulo $p^k$; it maps $p^{h-1}u$ to $p^{k-1}u$, retaining the same named coefficient. It commutes with the transported scalar action. This operation is not claimed on the local free stable summand, which need not have the required divisibility.

## Why this does not realize the original literal p-point probe faithfully

In an honest ordinary totally ramified extension with residue $\mathbf F_p$ and $p$ a unit times $\pi^e$, $e>1$, the selected internal line is $A=O/p$ under this shift. The old primitive marked output becomes the actual element $1\in A$ in this concrete model. Its old $p$-point subset is $\mathbf F_p\cdot1$. Any subgroup defined by the allowed linear equations and witness projections, even using auxiliary or other detector coordinates, remains invariant under the actual coefficient graphs. Hence any projected subgroup containing that concrete primitive element must contain its whole $A$-orbit. It cannot be just the old $p$-point subset.

Within this honest rank-one line the only internal $p$-element subobject is the socle $\pi^{e-1}A$, corresponding to $P_{h-1/e}/P_h$, and it omits the original primitive mark. The only internal $p$-element quotient is $A/\pi A$, or the finer output cutoff $P_{h-1}/P_{h-1+1/e}$. This retains the residue of the original mark but kills the nonzero multiplier $\pi$. The residue quotient has no scalar-linear section for any $e>1$: any lift of residue 1 is a unit and is not annihilated by $\pi$. On any $p$-element additive group even a unital $A$-action has to factor through the residue field and thus cannot be faithful. In the unramified $e=1$ model with this residue field the line is already the whole $p$-point probe.

As a separate, nonlinear condition on a characteristic-$p$ local scalar ring, $z^p=z$ picks out the embedded $\mathbf F_p$: in the factorization $\prod_{a\in\mathbf F_p}(z-a)=0$, precisely one factor can fail to be a unit and it must be zero. This condition is not a scalar-invariant receiver relation defined by linear equations and witnesses. It does not repair faithfulness on the smaller output. No abstract unit is identified with a pointed finite set, and no full AP component is identified from this native packet.

## Exact checks

[The pinned checker](check-internal-faithful-probe-action.js) replays the original native CHAIN45 receipt, verifies both local row-span certificates and the free-vector control, then verifies 876 signed actual probe basis splits and 2,190 divided transitions with 2,190 direct-erasure controls. It also checks ramified finite coefficient examples and the literal residue-section obstruction. The proof covers arbitrary $e$ and integer $h$; the finite replay does not infer a full scalar-field identification.
