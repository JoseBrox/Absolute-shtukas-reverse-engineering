# IR73 — Optimal free lattices for the q-Witt order and the full dyadic degree

**Unconditional refinement of [IR71 §5](73-absolute-planes.md).** At a prime unramified in the source field, the total possible gain in the q-Witt plane index on any extension has an exact universal bound in terms of **scalar** Frobenius cofibers. It is attained by a line when the source has sufficiently large residue degree. At two that bound is at most half the different cost, with a precise finite-level factor and equality on all tame targets for this line. Consequently the full normalized degree in IR71 cannot increase under any extension if the source is unramified above two, with no restriction on the level.

## 1. Statement

Let $U$ be the integers of an unramified extension $K_0/\mathbf Q_p$ of degree $f_0$, let $C$ be the integers of any finite extension $K/K_0$ of degree $b$, and put $e=e(K/\mathbf Q_p)$, $f=f(K/\mathbf Q_p)$, so $bf_0=ef$. Write $D=v_C(\mathfrak D_{K/K_0})$ in the discrete valuation. Use

$$
 M_i(C)=q\text{-}W_{p^i}(C),\qquad
 R=M_j(U),\qquad M=M_j(C),\qquad
 q_i=\ell_U\big(M_{i-1}(C)/F M_i(C)\big)\quad(i\ge1).
$$

Here $F$ forgets the highest conductor. We use $q_i$ only for the lengths, with $q$ still the group-ring variable. The rings and the Parseval degree are those of [IR70](72-qwitt-filtered-planes.md) and [IR71](73-absolute-planes.md). All assertions here concern those specific framed lattices. Review is pending.

**Theorem 1.** After a finite unramified extension of the *scalar ring* $U$, the least colength of an injective $R$-module map $M\to R^b$ is exactly

$$
                             \sum_{i=1}^j q_i .                    \tag{1}
$$

After such scalar extension all rings and modules in this assertion are tensored with the new unramified scalar ring, and lengths are taken over that ring. Already without that extension (1) is a lower bound. If $|U/\mathfrak m_U|>2$ no enlargement is necessary. For residue field $\mathbf F_2$ a quadratic unramified scalar extension always suffices and can be necessary. In fact at $j=2$ for $C=\mathbf Z_2[\sqrt[3]{2}]$ over $U=\mathbf Z_2$, the least colength is four before scalar extension and three afterwards.

For every rank-$r$ plane $W$ over $K_0$, with $E_j$ from IR71 (1),

$$
       0\le \frac1{p^j}\left(\frac{E_j(K_0)}{f_0}
                                 -\frac{E_j(K)}{ef}\right)
                    \le \frac r{b p^j}\sum_{i=1}^j q_i.            \tag{2}
$$

For $f_0>j$ there is a line over $K_0$ with equality in the upper bound simultaneously on **every** finite extension.

**Theorem 2.** For $p=2$,

$$
       q_i\le \frac f{f_0}2^{i-1}\frac D2,\qquad
       \frac1{2^j}\left(\frac{E_j(K_0)}{f_0}-\frac{E_j(K)}{ef}\right)
           \le \frac r2(1-2^{-j})\frac D e .                     \tag{3}
$$

The first bound is an equality if $K/K_0$ is tame. The second is then an equality for the line of Theorem 1.

The full global degree is $-h_2(W)-r\delta_F/2-\mathcal E_N(W/F)$ in the normalization of IR71. At odd places the trace bound IR71 (18) already pays for every possible gain by the relative different term with coefficient $r/2$. Apply (3) at each place above two, average over the extensions with the local degree weights and use the different tower law. This proves the claimed monotonicity on all levels when the source is unramified at two. No unramified hypothesis is imposed at any other prime.

## 2. Free frames from the supported ghosts

By the unramified q-Witt comparison,

$$
 R\simeq U[q]/(q^{p^j}-1),\qquad
 S=\prod_{i=0}^j S_i,\qquad S_i=U\otimes_{\mathbf Z_p} O_i,
      \quad O_i=\mathbf Z_p[q]/\Phi_{p^i}(q).
$$

Use $O_0=\mathbf Z_p$. The coefficient $a\in U$ acts on ghost $i$ through $\phi^{j-i}a$, with $\phi$ arithmetic Frobenius. Each $S_i$ is a discrete valuation ring by total ramification of the cyclotomic factor. Set $P_i=C\otimes O_i$ with this twisted scalar action, $P=\bigoplus_i P_i$, $\varphi_i=\varphi(p^i)$ and $c_j=(p^j-1)/(p-1)$. Then

$$
        \ell_U(S/R)=c_j,\qquad \ell_U(P/M)=b c_j.                 \tag{4}
$$

These are the top projection and Verschiebung index calculations of IR70. The corresponding lengths over $\mathbf Z_p$ are divided by $f_0$ here.

Let $A_i=M\cap P_i$, the lattice of functions supported on ghost $i$. To reach this support all higher ghosts must be zero, so the top sequence applies $j-i$ Verschiebungs. At stage $i>0$ the lower vanishing condition is exactly membership in $\ker F$. The index of its top in $P_i$ is the length of $F M_i(C)/p M_{i-1}(C)$ by the top sequence and $FV=p$. Thus

$$
 \begin{split}
 \ell_U(P_i/A_i)&= b(j-i)\varphi_i+b p^{i-1}-q_i\quad(i>0),\\
 \ell_U(P_0/A_0)&=bj .
 \end{split}
$$

Summing by $\sum_{i=0}^j(j-i)\varphi_i=c_j$ gives

$$
       \sum_i\ell_U(P_i/A_i)=2bc_j-\sum_{i=1}^j q_i,\qquad
       \ell_U(M/\bigoplus_i A_i)=bc_j-\sum_{i=1}^j q_i .          \tag{5}
$$

Write $V^\sharp=\operatorname{Hom}_U(V,U)$. The group ring $R$ is self-dual via the coefficient of $q^0$ in a product. Consequently $M^\sharp=\operatorname{Hom}_R(M,R)$ by adjunction, and it can also be viewed as a lattice inside $\bigoplus_i A_i^\sharp$. The projection onto each single $A_i^\sharp$ is surjective, since $A_i\subset M$ has torsion-free quotient over $U$ by projecting to the other ghosts. Each $A_i^\sharp$ is free of rank $b$ over $S_i$.

Choose $b$ members of $M^\sharp$ which project onto a basis of $A_i^\sharp$ for every $i$. For now allow an arbitrary finite unramified scalar extension. Section 5 proves the sharp field-size assertion. Indeed, in a fixed $U$-basis of $M^\sharp$ the determinant condition modulo the maximal ideal of $S_i$ is the nonvanishing of a polynomial of degree $b$ in the scalar parameters. This polynomial is nonzero by the individual surjectivity. Their product has degree at most $b(j+1)$, so admits a nonzero value over a residue field larger than that degree. The twists by unramified Frobenius cause no increase in degree when the coordinate functions are taken over the abstract $U$-algebra $S_i$ with its specified scalar action. Scalar extension is flat and preserves all lengths in the new normalization.

These members give an injection $R^b\to M^\sharp$ whose image $H$ has

$$
        \ell_U\left(\bigoplus_i A_i^\sharp/H\right)=bc_j
$$

by the simultaneous basis property and (4). Every injection has at least this colength in the direct sum, since the maps on the ghost factors can only shrink the respective lattices relative to a basis. By duality the colength of $M^\sharp$ in the same direct sum is the second expression in (5). Subtraction gives $\ell_U(M^\sharp/H)=\sum q_i$. Transposing over $U$ proves (1).

## 3. Application to an arbitrary plane and sharpness

Use an integral chart $\binom{I_r}{A}$ of $W$ over $U$. In the first $r$ coordinates let

$$
        T(C)=\{x\in M^r: A x\in M^{n-r}\},
$$

where the coefficient matrix acts on every ghost in the original frame. Then $\ell_U(M^r/T(C))=E_j(K)/f_0$. Indeed the first coordinates identify the full product of the plane lattices with $P^r$, from which the index $rbc_j$ of $M^r$ is subtracted in the definition of $E_j$. The same statement holds on $U$ with $R$ in place of $M$.

Take the injection of (1). On each rational ghost factor it is linear over $S_i[1/p]$. Thus it commutes with the given entries of $A$ on that ghost, even though the embedding of the abstract scalar $U$ depends on $i$. Its coordinatewise action carries $T(C)$ into $T(U)^b$. This remains valid after the auxiliary unramified scalar extension by flatness of the defining kernel. Consequently

$$
       b\, E_j(K_0)/f_0\le r\sum_{i=1}^j q_i+E_j(K)/f_0.
$$

This is (2), using IR71 for nonnegativity.

For equality take $f_0>j$ and choose $a\in U$ with residue generating the residue field. Put $w=(1,a,\ldots,a^j)^t$ and let $W$ be its span. The matrix with columns $\phi^{-t}w$, $0\le t\le j$, is integrally invertible by the Vandermonde determinant. Lift it by the unramified scalar action of $R$. At ghost $i$ the column with $t=j-i$ is precisely $w$. Applying the inverse therefore sends the line condition to distinct coordinate lines at the different ghosts. This automorphism is integral both on the q-Witt module and the full ghost product, over the source and every extension. The resulting plane lattice is the direct sum of the $A_i$. Hence by (5)

$$
          E_j(K)/f_0=bc_j-\sum_{i=1}^j q_i,
                   \qquad E_j(K_0)/f_0=c_j .
$$

For the second equality Frobenius on the unramified q-Witt order is surjective. This proves simultaneous sharpness.

## 4. A dyadic different bound on the scalar cofibers

Now $p=2$. Use [IR55 Theorem 5](57-qwitt-euler.md#42-all-adjacent-cofibers-including-wild-ramification). With $S_0=C/2$ and $k$ the residue field, write $\Phi(x)=x^2$ on $S_0$ and $\rho(x)=\widetilde x^2/2\bmod2$ on $\ker\Phi$. In this section the symbol $S_0$ denotes this residue algebra. The iteration is

$$
 Y_0=S_0,\qquad Y_{a+1}=\Phi(Y_a)+\rho(Y_a\cap\ker\Phi),\qquad
           H_a=\dim_k\Phi(Y_a).
$$

The cofiber formula reads

$$
           q_i=\frac f{f_0}\sum_{a=0}^{i-1}\varphi_{i-1-a}(e-H_a).
                                                                    \tag{6}
$$

The following observation controls the cumulative loss without needing the limiting subspace of the iteration. Set $l=e-\dim_k Y_1$. Then

$$
         \dim_k Y_{a+1}\ge\dim_k Y_a-l,\qquad H_a\ge H_0-a l .
                                                                    \tag{7}
$$

Indeed the map from $\Phi(S_0)\oplus\ker\Phi$ to $S_0$ taking $(x,y)$ to $x+\rho(y)$ has kernel dimension $l$ and domain dimension $e$. In this assertion the second summand uses the scalar twist making $\rho$ linear. Restrict its domain to $\Phi(Y_a)\oplus(Y_a\cap\ker\Phi)$ of dimension $\dim Y_a$. This proves the first inequality and hence the second.

Take a uniformizer with $\pi^e=2u(\pi)$ over the maximal unramified subring, $u(T)=\sum_{b<e}u_bT^b$, $u_0$ a unit. In $S_0=k[T]/T^e$ the image of $\Phi$ has basis the even powers. The image of $\rho$ on $\ker\Phi$ is spanned by $T^{2a-e}\bar u(T)$ for $\lceil e/2\rceil\le a<e$.

* For odd $e$, these latter leading exponents are precisely the odd ones. Thus $Y_1=S_0$, $l=0$ and $e-H_a=(e-1)/2=D/2$ for all $a$.
* For even $e$, let $s$ be the smallest odd exponent in $\bar u$ minus one, or put $s=e$ if there is none. Modulo even powers the image of $\rho$ is then the span of odd powers of exponent at least $s+1$, by triangularity. Thus $l=s/2$ and $e-H_0=e/2$. If $s<e$, the different exponent is $D=e+s$. Indeed the derivative of the Eisenstein equation is $e\pi^{e-1}-2u'(\pi)$, with the second term of valuation $e+s$ and the first of valuation at least $2e-1$. If $s=e$, both terms have valuation at least $2e-1$, whence $D\ge2e-1$.

The weights in (6) divided by $2^{i-1}$ sum to one and have mean of $a$ equal to $1-2^{1-i}$, by summing the tails $2^{-t}$ for $1\le t<i$. For even $e$ and $s<e$, (7) therefore gives

$$
          \frac{q_i}{(f/f_0)2^{i-1}}\le\frac e2+
                           (1-2^{1-i})\frac s2\le\frac D2 .
$$

For $s=e$ the constants in every $Y_a$ give $e-H_a\le e-1\le D/2$ directly. This proves the first bound of (3) in every case and the asserted tame equality. Summing and applying (2) proves the second.

The free-envelope calculation concerns an unramified source. It does not replace a ramified source by its maximal unramified part when the chosen plane has coefficients outside that subfield. Full scalar-extension monotonicity for arbitrary ramified sources at higher dyadic levels remains a separate question.

**Checks.** The accompanying [standard-library script](../../computations/CP-IR73/check_envelope.py) verifies the dyadic residue iteration for every polynomial $u$ with coefficients zero or one and unit constant term in the range $1\le e\le12$, through fourteen levels. This gives 4,095 models and 57,330 cofiber tests. The weighted estimate matters. At $e=8$ and $u=1+T^3$ one has $D=10$ and the sequence $H_a$ begins $4,3,3,2,2$. Hence the bound $e-H_a\le D/2$ fails term by term, while the actual weighted cofiber inequality (3) holds.

## 5. Two subspaces at each step suffice

We now choose the free lattice over a much smaller residue field, keeping track of the simultaneous basis condition. Write $k=U/pU$, $t=q-1$, $\overline M_i=M_i(C)/pM_i(C)$ and $\operatorname{soc} B=\ker(t:B\to B)$ for any submodule of $\overline M_i$. Put

$$
 A^{(i)}=\ker(F:M_i(C)\to M_{i-1}(C)),\quad
 L_i=\operatorname{soc}\big(A^{(i)}/pA^{(i)}\big),\quad
 J_i=\operatorname{soc}\big(\operatorname{im}(\overline F:\overline M_{i+1}\to\overline M_i)\big).
$$

Take $A^{(0)}=C$. All these residue subspaces sit in the stated modules by saturation of the relevant kernels. The maps $F,V$ can twist the $k$-actions by Frobenius or its inverse. Each image is a $k$-space. Equivalently one can twist the scalars separately at each level to make the successive $V$ maps linear.

Since $A^{(i)}$ is free of rank $b$ over $S_i$, with $S_i/pS_i=k[t]/t^{\varphi_i}$, we have $\dim_k L_i=b$. Its image under $V^{j-i}$ is the socle of $A_i/pA_i$ in $\overline M_j$ with the notation of §2. For $b$ linear forms in $M^\sharp$, the simultaneous basis condition of §2 is equivalent to their joint reduction

$$
                  \lambda:\overline M_j\to k^b
$$

being injective on each $V^{j-i}L_i$. In fact, the dual of $A_i/pA_i$ modulo $t$ is the $k$-dual of its $t$-kernel, so this follows from the basis test over the local ring $S_i$. Every $\lambda$ lifts since $M$ is free over $U$.

We have, for $i\ge1$,

$$
 L_i\cap V\overline M_{i-1}=VJ_{i-1},\qquad
 J_i\cap V\overline M_{i-1}\subseteq VJ_{i-1}.                 \tag{8}
$$

In particular $\dim J_{i-1}\le b$ by the first equality at the next level. For that equality, recall that on $M_i(C)$ one has $VF=\Phi_{p^i}(q)$. For any $x\in M_i(C)$ the element $VFx-px$ is supported at the top and reduces to $VFx$. Conversely, if a top-supported element reduces into $V\overline M_{i-1}$, its top is divisible by $p$. Lift its top divided by $p$ to $x$ and subtract $px$. What remains is $-VFx$. Take socles, using the injection of $V$ modulo $p$.

For the other inclusion, use the image calculation in [IR55 §4.2](57-qwitt-euler.md#42-all-adjacent-cofibers-including-wild-ramification). In that notation the image of $\overline F$ at level $i$ is $G_i(Y_0)$ and its intersection with $V\overline M_{i-1}$ is $VG_{i-1}(Y_1)$. Indeed the top kernel is generated by the multiples of $t^{\varphi_i}$ and the generators from $\ker\Phi$, with respective new arguments $\Phi(Y_0)$ and $\rho(Y_0\cap\ker\Phi)$. Since $Y_1\subseteq Y_0$, the second inclusion follows on taking socles.

Start with an isomorphism $\overline M_0\to k^b$. Given the map at level $i-1$ injective on $L_{i-1},J_{i-1}$ and all earlier transported $L$'s, prescribe it on $V\overline M_{i-1}$, using the scalar twist above. By (8) this is already injective on its intersections with $L_i,J_i$. Enlarge the domain one dimension at a time. Each of the two intersections can grow by at most one dimension. If it grows, the forbidden values on the new vector are a single translate of the image of the former intersection. That image is a proper subspace of $k^b$ because the new intersection has dimension at most $b$. For $|k|>2$ two such affine subspaces cannot cover $k^b$. This gives the induction and proves the improved assertion. The same argument applies after flat unramified scalar extension, since all the inclusions, dimensions and intersections persist by base change. Only the two conditions at the **current** step need to be imposed.

### The obstruction over the smallest field

Take $p=2,\ j=2$ and $\pi^3=2$ over $\mathbf Z_2$. In $\overline M_1$ let

$$
       B=\langle V1,V\pi^2\rangle,\qquad x=V\pi,\qquad y=\tau_1(\pi^2).
$$

Then the three subspaces to be tested in $\overline M_2$ are the images under $V$ of

$$
         VL_0=B+\langle x\rangle,\qquad
         L_1=B+\langle x+y\rangle,\qquad
         J_1=B+\langle y\rangle.                               \tag{9}
$$

Here $x,y$ are independent modulo $B$ by the top projection. In the first-level graph the pair consisting of top $\pi^2$ and bottom zero equals $\tau_1(\pi^2)-V\pi$, proving the second formula together with (8) at $i=1$ and the ordinary square image $\langle 1,\pi^2\rangle$. For the third, $V1=\overline F((q+1)1)$ by the two lower ghosts, $y=\overline F\tau_2(\pi)$ and

$$
           \overline F\tau_2(\pi^2)=\tau_1(\pi^4)=V\pi^2
                         \quad\text{in }\overline M_1.
$$

The last equality follows by subtracting $2\tau_1(\pi)$ on ghosts. Each displayed image lies in the socle, since $t y=-2y+V\pi^4$ before reduction. They span by the bound $\dim J_1\le3$. Now (8) and equality of dimensions imply $L_2=VJ_1$, proving (9).

If $\lambda$ worked on all three spaces, then modulo the two-dimensional image of $VB$ the three nonzero vectors of $\mathbf F_2^2$ would have to map to nonzero elements of a one-dimensional space. This is impossible by linearity. Thus (1) is strict over $\mathbf Z_2$. To attain a defect of exactly one, send a basis of $VB$ to the first two coordinate vectors, $Vx$ to zero and $Vy$ to the last coordinate vector, and extend linearly. This has full rank on $L_2,VL_1$ and corank one on $V^2L_0$. Lift to $M^\sharp$ as above. The matrix at $A_0$ has rank two modulo two. Adding twice an arbitrary lifted linear form to one row can arrange determinant of valuation one there, by a unit cofactor and the surjectivity $M^\sharp\to A_0^\sharp$. The other two bases are unchanged modulo their maximal ideals. In the length computation of §2 this adds precisely one. By (3) the two scalar cofibers have lengths one and two, so the two minima are four and three as claimed.

[Checkpoint and exact tests](../../checkpoints/CP-IR73-free-envelope.md)
