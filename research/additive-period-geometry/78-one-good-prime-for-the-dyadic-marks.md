# AP136. One good prime realizes the three dyadic rows separately at modulus 32

Use the weight-four fiber $E_{96/215}$ of CB72, the primal lattice $T=\mathrm{Sym}^4T_2E(1)$, its dual $L=T^*(1)$, and $S=\{2,3,5,7,17,43,\infty\}$. Put $T_{32}=T/32$, $L_{32}=L/32$ and $F_5=H^1(G_{\mathbf Q,S},L_{32})$. Take the fixed integral normalized local marks $\eta,H',Z'$ of CB76 at two and the marked elliptic basis $X,Y$. For a good place $p$ write $H^1_{\rm unr}(\mathbf Q_p,T_{32})$ for the kernel of restriction to inertia.

At the single good prime 13 let $\kappa_{32}(13)\in H^1(\mathbf Q_{13},\mu_{32})$ be the Kummer class of the uniformizer. Define the following two classes modulo the unramified primal subgroup:
$$
 P=4X^4\,\kappa_{32}(13),\qquad
 Q=4(X+Y)^4\,\kappa_{32}(13).
$$
All fourth powers of lifts of a fixed two-torsion vector agree modulo eight by the binomial theorem. Thus the two coefficient vectors above are invariant modulo 32 and define maps from $\mu_{32}$ to $T_{32}$. On inertia the uniformizer Kummer character surjects onto $\mu_{32}$ over the maximal unramified extension, by the Eisenstein polynomial for its 32nd root. The two coefficient vectors generate a copy of $(\mathbf Z/8)^2$, since $X^4$ and $(X+Y)^4$ are independent modulo two. Hence $sP+tQ$ is naturally parametrized by $s,t\in\mathbf Z/8$.

**Exact realizability.** Fix $a,b,c\in\mathbf Z/32$ and $s,t\in\mathbf Z/8$. Prescribe $a\eta+bH'+cZ'$ at two, zero at every other place of $S$, and $sP+tQ$ **modulo the unramified subgroup** at 13. A single class in $H^1(G_{\mathbf Q,S\cup\{13\}},T_{32})$ realizes these data if and only if
$$
 a,b,c\in4(\mathbf Z/32),\qquad
 s\equiv a/4+b/4+c/4\pmod2,
 \qquad t\equiv c/4\pmod2. \tag{1}
$$
In particular $4\eta$ and $4H'$ each use $P$ at 13, and $4Z'$ uses $P+Q$. With zero at every other place of the original set $S$, none of these three individual rows can be realized using classes unramified at 13: its prescribed dyadic pairing is nonzero on $F_5$. Every multiple-of-four linear combination is realizable with the one permitted extra place. Equation (1) specifies the complete answer for the displayed two-generator auxiliary subspace. Larger auxiliary subspaces or a specified unramified component at 13 require separate tests.

**Recovering the two marked digits.** CB83 encodes the five bits $\chi_{d_1},\chi_{d_3},A,B,C$ at a good Frobenius from bit zero to bit four; the last three are its pure fourth-power contractions with $X^4,Y^4,(X+Y)^4$, divided by four and read modulo two. At 13 these bits vanish on the five global torsion generators. The masks on the four ordered norm generators $(1,-1190),(-34,1),(1,-714),(-510,1)$ are $18,5,0,20$. Thus the $A_{13}$ row on these generators is $(0,1,0,1)$, and the $C_{13}$ row is $(1,0,0,1)$. The A184/CB80 dyadic digits $(u,u,v)$ have $u=(0,1,0,1)$ and $v=(1,1,0,0)$ in this basis. Since $I_5=I_4$ by AP133/CB81, this proves
$$
 u=A_{13},\qquad v=A_{13}+C_{13}, \tag{2}
$$
and both bits vary independently. In particular two pure fourth-power observations at one good prime recover the two marked binary digits. The other two independent residual coordinates modulo global torsion need additional observations.

**Global and local duality.** Finite Poitou–Tate at $S'=S\cup\{13\}$ says that the image of the primal localization map is the annihilator of the dual global localization image for the sum of local Tate pairings, with the usual real modification. Passing on the primal side to the quotient by the unramified subgroup at 13 restricts the dual test classes to those unramified there. Indeed the two unramified local subgroups annihilate each other because their cup factors through the residue Galois group of cohomological dimension one. They are exact mutual annihilators: inflation–restriction identifies the primal quotient by its unramified part with $\operatorname{Hom}(I_{13},T_{32})^{\rm Frob}$, which by the tame inertia character is $H^0(\mathrm{Frob},T_{32}(-1))$, the dual of the unramified dual coinvariants $(L_{32})_{\rm Frob}$. Local Tate duality and cardinalities give the assertion. Consequently the global test group for the stated data is exactly $F_5$: an unramified-at-13 dual class for $S'$ descends to $G_{\mathbf Q,S}$ because the coefficient representation is unramified there and its cocycle vanishes on inertia and its conjugates.

For $z\in F_5$, the invariant of its local cup with $P$ is, up to the conventional sign, $4\langle z(\operatorname{Frob}_{13}),X^4\rangle=16A_{13}$ in $\mathbf Z/32$. This is the unramified character–uniformizer formula. The invariant of its cup with $Q$ is $16C_{13}$. Both have order at most two, so the sign has no effect. If $a,b,c$ are multiples of four, (2) makes the sum of all local pairings
$$
 16\big[(a/4+b/4+c/4+s)A_{13}+(c/4+t)C_{13}\big]\pmod{32}.
$$
The independence in (2) gives exactly the two parity conditions.

It remains to check the asserted divisibilities with the auxiliary data fixed. The image of coefficient inclusion $H^1(G_{\mathbf Q,S},L/16)\to F_5$ has zero residual and has all marked values in $(8\mathbf Z/32)^3$, attaining every such triple by the full image at sixteen in AP134/CB80. Its auxiliary evaluations on $P,Q$ are zero by (2). Pairing separately with the three triples having a single entry eight forces $a,b,c$ all divisible by four. This proves both directions of (1). For each of the $8^3$ dyadic coefficient triples satisfying the divisibilities, exactly $4^2$ of the displayed auxiliary classes work; thus (1) describes 8,192 distinct local tuples using local primitivity of the three dyadic marks.

The finite duality and local primitivity used here are also the inputs for the original-set annihilator in [CB80](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/bcc84d5b00e160ac4867dc9da0d136fc77a06eaf/research/grh-comparison/64-canonical-digits-and-supported-relations.md). The good-prime masks and their convention are those of [CB83](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/bcc84d5b00e160ac4867dc9da0d136fc77a06eaf/research/grh-comparison/66-good-prime-integral-detectors.md). All classes and realizability assertions here are at finite coefficient precision.
