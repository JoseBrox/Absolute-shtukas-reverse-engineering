# Exact norm guards before the maximal signed width quotient

The raw cubic coordinate and the repaired mixed coordinate are different unit receivers. On the actual primitive-27 signed chart the raw-to-repaired map loses exact quadratic and cubic guard groups. The cubic guard splits off canonically as an additive group; the quadratic guard does not. This gives both an essential-ideal obstruction to a smaller additional algebra receiver and exact minimum sizes for an abstract multiplicative guard.

## 1. Guard groups on the actual width square

Use both primitive-27 coefficient orbits of [CP-370](higher-orbit-norm-descent-marks.md) and the raw/repaired width square of [CP-366](maximal-compatible-signed-quotient.md). Write \(E\) for the actual finite étale foreign coefficient ring over the chosen sign coefficient ring, \(E_0\) for its full common mod-\(2\) ring, and \(E^\mathrm{link}=E_+\times_{E_0}E_-\) for linked signs. No sign is lifted to modulus \(8\). The optional fixed \(\mathbb F_{64}\) coefficient choice has the same larger closed field on each marked cubic child, and the same individual calculations apply there with the child coefficient norm.

For any of these choices of coefficients \(E\), the actual local models are
\[
  L_{22}=E[U]/U^4,\quad L_{21}=E[U]/U^3,\qquad
  P_{22}=E[C,N]/(C^2,N^2),\quad P_{21}=P_{22}/(D),\quad D=CN .
\]
The two width maps kill \(U^3\) and \(D\), respectively. The old map \(i:L_v\to P_v\) sends \(U\mapsto C+N\), so \(U^2\mapsto2D\) upstairs (zero downstairs), and \(U^3\mapsto0\). It need not be an inclusion. Normalize a raw unit as \(a(1+bU+cU^2+dU^3)\), dropping \(d\) at width \(21\). The repaired upper image sees \(a,b,2c\); the repaired lower image sees only \(a,b\). The exact lost unit groups are therefore
\[
 \begin{split}
 K_{22}&=1+\bigl(\operatorname{Ann}_E(2)U^2\oplus EU^3\bigr),\\
 K_{21}&=1+EU^2 .
 \end{split}                                                         \tag{1}
\]
The displayed ideals are square-zero, so these group laws are addition on the indicated coefficients. The cut between the lost groups forgets the cubic coefficient and embeds \(\operatorname{Ann}_E(2)\) into \(E\). Its cokernel is canonically \(2E\) via multiplication by \(2\). On each actual mod-\(4\) sign \(\operatorname{Ann}_E(2)=2E\), while on linked coefficients it is \(2E_+\times2E_-\). In the latter case the smaller \(2E^\mathrm{link}\) consists of the even pairs with matched residue halves, and still identifies with the full \(E_0\).

On reduction of the upper mod-\(4\) lost group to the common ring, the quadratic lost coefficient vanishes, and the cubic one maps onto \(E_0\). If the upper kernel is instead recomputed *after* reduction, it has both \(E_0\) coordinates and its width cut onto \(K_{21}\) is onto. In particular already-invisible upstairs guards and new invisibility at the narrower width or the common height cannot be identified.

These are kernels on **units**. The norms are determinant norms for the finite étale coefficient extension, not norms along width change and not operations on the additive charge module \(H\). On a square-zero raw guard \(1+xU^2+yU^3\), the norm and pure deck ratio have coordinates \(\operatorname{Tr}(x),\operatorname{Tr}(y)\) and \((\tau-1)x,(\tau-1)y\), respectively. Either degree-nine \(\tau\) or the marked child degree-three generator is used with its own trace. All formulas commute with coefficient reduction and width; they use the pure deck fixing \(U,C,N\), not the relative return. The trace gives the invariant coordinate after division by the odd degree \(m\). On trace zero,
\[
   (\tau-1)\sum_{j=0}^{m-1}j\tau^j=m-\sum_{j=0}^{m-1}\tau^j
\]
makes \(\tau-1\) invertible, so norm and deck together detect the entire lost guard. This works also on the indicated annihilator and linked rings. If constant units are included and one uses a repaired read, the appropriate CP-370 closed label is retained as well; the groups (1) already have constant one and need no such label.

## 2. Canonical cubic guard and the linked lift test

In the normalized raw unit, put
\[
      \gamma_3=d-bc+b^3/3 .
\]
Multiplication gives the two lower coefficients \((b+b',c+c'+bb')\) and the cubic coefficient \(d+d'+bc'+cb'\); substitution proves that \(\gamma_3\) adds. Given \(b,c,\gamma_3\), one solves uniquely for \(d\). Thus the upper raw unit group is the direct product of constant units, the group \(W(E)\) of pairs \((b,c)\) with the displayed law, and the additive \(E\) with coordinate \(\gamma_3\). The actual raw width arrow forgets exactly this last coordinate. It has a canonical multiplicative section by putting \(\gamma_3=0\). In particular \((\text{lower raw read},\gamma_3)\) is a sharp receiver for the raw width cut itself: there are \(|E|\) possible lifts over any lower raw unit.

For the repaired upper normalized unit, set \(\gamma_D=[D]-[C][N]\), using its coefficients. It adds under multiplication and reads \(2c-b^2\) on the raw image. For either \(\gamma=\gamma_3\) or \(\gamma_D\), the additive norm and deck readouts are \(\gamma(\operatorname{Nm} u)=\operatorname{Tr}(\gamma(u))\) and \(\gamma(\tau(u)/u)=(\tau-1)\gamma(u)\). This follows by applying the additive guard to products of conjugates. The cubic guard is thus not an extra determinant factor in \(P\).

Suppose repaired upper sign images agree on the full common ring. They then have matching reductions of \(a,b\), but their coefficients \(2c_s\) have both reduced to zero. By freeness on each mod-\(4\) sign, dividing \(2c_s\) by \(2\) **into \(E_0\)** is well defined and recovers \(\bar c_s\). Therefore an upper repaired pair admits a *linked* raw lift if and only if its two divided halves agree. For arbitrary chosen raw lifts over such a pair, linking requires also equality of the two reductions of \(\gamma_3\). At width \(21\) every matching pair of repaired raw images admits a linked raw lift, but arbitrary chosen raw lifts may disagree in \(\bar c\).

The divided-half defect \(\Delta=\bar c_+-\bar c_-\) splits exactly into \(\operatorname{Tr}(\Delta)\) and \((\tau-1)\Delta\). For example these are read by dividing the respective normalized repaired norm and deck \(D\) coefficients and subtracting: all terms involving only \(a,b\) already agree on the common chart. There is no analogous divided \(D\) receiver for the cubic raw guard. Actual controls are the initially linked pairs \(1+t_s\xi_a U^2\) and \(1+t_s\xi_a U^3\): after one-sided physical transport the first changes the divided-half coefficient while leaving the common repaired image unchanged, and the second changes the cubic guard while leaving all repaired and lower raw images unchanged. Their norms are one, and their pure deck guards detect the discrepancy. Simultaneous physical transport preserves linking. These are distinct from the unit \(1+2D\xi_a\) of the repaired upper sign image: its raw preimage exists, the lower repaired read kills it, and its common mod-\(2\) image is already trivial.

These guards are natural under physical coefficient transport and the pure deck. Under a centered coordinate substitution \(U\mapsto sU'+t_2U'^2+t_3U'^3\), the cubic coordinate is triangular:
\[
    \gamma_3\longmapsto s^3\gamma_3+s\,t_2(2c-b^2)+t_3b
\]
with named coefficient transport applied to the input coefficients. For an allowed centered raw lift with linear coefficient \(s=4\) or \(s=64\), the higher guards with \(b=0\) are killed on these mod-\(4\) charts. This is a calculation with that lift, not a simultaneous raw endomorphism intertwining the repair. This calculation neither identifies pure deck with relative return nor restores the incompatible full raw/repaired diagram of CP-366.

## 3. How small can an added receiver be?

**Ordinary algebra receiver.** No proper quotient of \(L_v\) can serve as an additional algebra receiver which, jointly with the inherited repaired read, detects every raw guarded unit. The raw lost ideal in either width contains the full top layer \(EU^k\), for \(k=3\) or \(2\). In any nonzero ideal of \(L_v\), multiply an element with lowest nonzero coefficient at \(U^j\) by \(U^{k-j}\); this gives a nonzero element \(z\) in the top layer. The unit \(1+z\) is then missed by both receivers, and at least one of its raw coefficient norm and deck guards detects it. Thus any additional algebra map serving this role must be injective. This is a statement about maps out of the declared raw algebra, not a ban on smaller standalone group observables.

**Arbitrary guard.** Conditional on a repaired read, the upper minimal arbitrary alphabet has size \(|\operatorname{Ann}_E(2)|\,|E|\), and the lower one size \(|E|\): these are the fibre sizes in (1). One can choose fibre numberings or retain a lift of the prescribed \(2c\) in its affine torsor and record \(\gamma_3\); width lowering then needs the full \(c\). There is no physically equivariant choice of a zero element in every lift torsor for a mod-\(4\) sign: the actual two-step same-hand map \(t\mapsto-t\) fixes \(2E\) and \(E_0\), but changes every lift of \(\bar t\) by the same nonzero \(2t\). Even on just the pure \(U^2\) lane, an alphabet with an involution independent of the repaired output needs at least \(2|2E|\) values: the fibre over zero needs \(|2E|\) fixed values and the fibre over \(2t\) needs \(|2E|\) moved values. This bound is attained for that involution by assigning fixed and two-cycle labels separately within each fibre. This last assertion is not a minimality claim for full same-hand order-four equivariance.

**Multiplicative guard.** There is an exact abstract minimum among standalone unit-group homomorphisms, allowing arbitrary finite target groups and not imposing equivariance. Constants are already observed. At width \(21\) the problem reduces to a quotient of \(W(E)\) that is injective on the loss subgroup \(0\oplus E\). At width \(22\) it reduces to \(0\oplus\operatorname{Ann}_E(2)\) in \(W(E)\) and the entire independent \(\gamma_3\) factor. Each of the two \(W(E)\) loss subgroups has the same order-two part \(J=0\oplus\operatorname{Ann}_E(2)\). Injection on this part is equivalent to injection on the loss subgroup, since any nonzero finite \(2\)-subgroup contains an element of order \(2\).

For clarity, if \(G\) is a finite abelian \(2\)-group and \(J\subseteq G[2]\), the least log-size of a quotient detecting \(J\) is
\[
                     \sum_{j\ge0}\dim_{\mathbb F_2}(J\cap2^jG).        \tag{2}
\]
Indeed the image of \(J\cap2^jG\) must inject into the corresponding order-two filtration of the quotient; for a sum of cyclic groups the sum of those filtration dimensions is the log-size of the group. To attain the bound, choose a cyclic decomposition of \(G\). Its order-two filtration is spanned at level \(j\) by socles of cyclic factors of order at least \(2^{j+1}\). Choose a basis of \(J\) adapted to the induced filtration and extend to a basis of the whole socle respecting this flag. Every invertible flag-preserving basis change lifts: from a generator of order \(2^r\) to a factor of order \(2^s\), the allowed socle entry \(s\ge r\) is realized by a coefficient \(2^{s-r}\) times that binary entry. Modulo \(2G\) only the same-order diagonal blocks remain and they are invertible. Hence the lifted endomorphism is onto by iterating \(G=f(G)+2G\), and is an automorphism. In that cyclic basis, project to the factors carrying the adapted basis of \(J\); its size is exactly (2).

The \(W(E)\) formulas are
\[
       2(b,c)=(2b,2c+b^2),\qquad 4(b,c)=(0,2b^2)\quad\bmod 4.
\]
At either mod-\(4\) sign the dimensions in (2) are \((n,n,f)\); on the linked pair they are \((2n,n,f)\); on the common mod-\(2\) ring they are \((n,f)\). Here \(n=\dim_{\mathbb F_2}E_0\) and \(f\) is the binary rank of squaring on \(E_0\). In fact \(J\cap2W\) at height two consists of the \(2c\) coefficients: if \(2b=0\), \(b^2=0\) also, in both single and linked signs. The \(4W\) image depends precisely on the squared residue, and mod \(2\) that is already the \(2W\) image. At width \(22\) any detecting homomorphism injects the separate \(\gamma_3\) factor \(E\); quotienting its target by that image leaves a detector of the \(W\) kernel. Conversely one may use the optimal \(W\) quotient and all of \(\gamma_3\). Thus multiply the lower optimum by \(|E|\) for the upper optimum, and the same \(W\) quotient can be used at both widths with \(\gamma_3\) deleted by lowering. This argument proves an abstract optimum, not a physically equivariant choice of the adapted cyclic basis.

On the specified minimal CP-368 monic common chart at either higher orbit,
\[
  E_0 \simeq K[I,T_0,Y,Z]/(I^2,T_0^2,Y^3,Z^3-YZ),
       \qquad K=\mathbb F_{2^{18}},\quad I=i-1,\ T_0=t_X-1 .
\]
Squaring kills monomials containing \(I,T_0\); its semilinear image has \(K\)-basis \(1,Z^2,YZ^2,Y^2,Y^2Z^2\). Thus \(n=648\), \(f=90\). The minimum log-sizes at widths \(21,22\) are respectively \((1386,2682)\) on a single mod-\(4\) sign, \((2034,3978)\) on linked signs, and \((738,1386)\) on the common mod-\(2\) chart. The raw quadratic extension is genuinely nonsplit: \(1+U\) has order eight at height two (four at height one), whereas its first-jet image and the isolated quadratic layer have exponent at most four (two). This also explains why the additive cubic method cannot simply be reused for a multiplicative quadratic guard.

**Reproduction.** Run [check_raw_width_norm_guard.py](../../computations/check_raw_width_norm_guard.py) with the CP-368 and CP-370 checkers beside it. It uses both actual higher coefficient polynomials, computes the full binary squaring rank on their monic common charts, checks the norm and width diagrams, linked lifting and physical controls, and independently enumerates subgroup minima in small cyclic, nonreduced and linked models.

