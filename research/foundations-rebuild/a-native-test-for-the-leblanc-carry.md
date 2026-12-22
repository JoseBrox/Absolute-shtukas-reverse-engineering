# The exact carry coefficient on an original marked receiver

This checks one finite normalization in Le Blanc's [SHTUKA III, version 2, §28.1](https://hexagonmath.org/pdf/2612.03712v2#page=145), equations (28.2)–(28.4), using the PDF with SHA-256 prefix `bdf93601bbb4`. It does not import Proposition 8.1, the tensor cost estimates, or a conclusion about RH. On a supplied chapter-65 curve and one original integer receiver lane, it recovers the exact integer carry and its reduction at the first contact coefficient, using the same array of integer returns.

## 1. The source datum and its original marked lane

The pertinent source step starts with the actual integers \(w,U_1,U_2,U_3\) and their congruence \(w=\sum_i U_i\bmod q^N\), where \(q\) is the digit prime. It retains the integer
\[
             C_{\rm int}=(w-U_1-U_2-U_3)/q^N
\]
before reducing a sharing identity at a different test prime \(p\). In (28.4) it reads this integer from the linear coefficient of the pulled-back framed graph equation, divided by \(q^{N+1}\). The datum is not the class of \(w-\sum_iU_i\) modulo \(q^N\), which is already zero.

Use the actual repaired OR3/K carrier of [the integral overlap calculation](gluing-overlapping-marked-receivers.md), §§1–3, blob 44492ef842b47e5fdaaaeabf69c32f60d2f75934. Denote its primitive free integral return module by \(F_{\rm ret}\). Its projected kernel moves \(a_0\) at receiver 0 by \(7g\), \(f_1\) at receiver 1 by \(126g\), and the independent \(b\)-reading freely. Thus
\[
                      \lambda=f_1-18a_0:F_{\rm ret}\longrightarrow\mathbf Z
\]
is an integral functional of the return. The half-port \(a_0\) is an integral stable-lattice reading, not division in a residue ring. This functional combines two named receivers; it is not a single raw receiver globally. Let \(X_1\) be the actual return of the supported stable \(D_4\) row at receiver 1, with \(f_1=1\) and probes zero, as recorded in [the marked cycle proof](different-receiver-overlaps-and-the-cycle-obstruction.md), §3, blob 1ef45d2bd90def6142dd174dc1e9191a8501db21. The other receiver slots of this witness are zero. In particular \(\lambda(X_1)=1\).

Write the four fixed integer array entries \(w,U_1,U_2,U_3\) on this same primitive lane: the entry \(u\) is \(uX_1\), represented by \(uD_4\) in its supported slot. Apply the integral row \([1,-1,-1,-1]\) to the returns. Its output is \(x=aX_1\), where \(a=w-\sum_iU_i\). On this lane the condition \(q^N\mid a\) is exactly a literal native raw sharing test: require the copy with return \(x\) to share receivers 0 and 1 with a zero-return copy at depth \(q^N\), with all probes zero. Such sharing preserves both readings forming \(\lambda\), so forces \(\lambda(x)=0\bmod q^N\). Conversely, if \(q^N\mid a\), the actual supported row \(aD_4\) at receiver 1 reduces to zero, receiver 0 is already zero, and it matches the literal zero witness. This converse is specific to the stated primitive lane; divisibility of one functional on all of \(F_{\rm ret}\) need not imply raw sharing.

## 2. The exact coefficient with the supplied Witt operations

Apply the covariant coefficient-algebra functor \(\Gamma(\lambda)\) of [CP103-W](../../manuscript/65-witt-frobenius.md#cp103-w-one-integral-object-and-two-modifications), chapter blob e8dd37b8bd0fb376465ddcfb0ebfdaa105bb8188, to the native free return lattice, not to a quotient tag with torsion. Its power-series generator sends \(H_x\) to \(H^{\lambda(x)}\). For a single common specialization choose the original Witt unit \(H(T)=(1-T)^{-1}\), which is defined integrally at every prime. Put \(H_a=H^{\lambda(x)}\), where \(a=\lambda(x)\). Write \(F_a=H_a^{-1}\) in the reciprocal, determinant convention of the source.

At Laurent parameter \(1\), the original marked power operation of chapter 65 is \(B_q(1)H_a=H_a^q\); its marked substitution is \(V_q^*H_a=H_a(T^q)\). Consequently the quotient of these two supplied operations has the framed-graph form on this curve:
\[
          \frac{B_q(1)H_a}{V_q^*H_a}
               =\frac{F_a(T^q)}{F_a(T)^q}.
\]
The substitution has constant term one and no linear term. Since \([T]H_a=a\), it follows over \(\mathbf Z\) that
\[
        [T]\frac{B_q(1)H_a}{V_q^*H_a}=qa .
\]
On the native matched sublattice \(q^N\mid a\), its exact quotient by \(q^{N+1}\) is \(a/q^N=C_{\rm int}\). This recovers (28.4) at the level of the selected coefficient and integer normalization, independently of Artin–Hasse or a cost identity. The division is an integer operation on the matched sublattice before reduction; it is not cancellation in a ring modulo \(q^h\).

The same curve recovers the first residue digit. If \(a=q^N C_{\rm int}\), Frobenius in \(\mathbf F_q[[T]]\) gives
\[
        \overline{F_a}=(1-T^{q^N})^{C_{\rm int}},
       \qquad [T^{q^N}](1-\overline{F_a})=\overline{C_{\rm int}} .
\]
All lower nonconstant coefficients vanish. Negative integers are allowed, since inverses of series with constant term one commute with reduction. Thus the original one coefficient before reduction recovers the entire integer, and the first contact coefficient after reduction gives just its first digit. They come from the same labelled integer array. Reducing the exact linear coefficient modulo \(q^{N+1}\) erases it; reduction modulo \(q^{N+1+r}\) gives the carry modulo \(q^r\). For a finite carry alphabet, the latter determines the integer exactly if reduction modulo \(q^r\) is injective on that alphabet, for example if \(q^r\) exceeds its diameter.

This calculation does not identify our full curve with the source's Artin–Hasse frame. At weight one the dilation modification also has multiplier \(q\) at parameter \(1\), so the coefficient does not, by itself, distinguish the two chapter-65 modifications. The result is a marked implementation of one coefficient using the chosen operations.

## 3. A literal two-prime hostile control

Take \(q=7,N=2\), test prime \(p=2\), and use centered representatives \((U_1,U_2,U_3)=(1,1,0)\). Use \(w=51\) in one original array and \(w=100\) in another. All the named raw integer rows reduce to the same rows at depth \(7^2\), since the change in \(w\) is \(49D_4\). Both arrays meet the literal receiver-\(0,1\) sharing test. The signed differences are \(49X_1,98X_1\); the exact linear coefficients are \(343,686\); the carries are \(1,2\). The reduced graph truncations below \(T^{49}\) also agree. Nevertheless the two integer carries give different residues at the test prime \(2\). Reducing the identity \(w=U_1+U_2+U_3+49C_{\rm int}\) at \(2\) cannot be replaced by omitting the carry.

More generally changing the raw entry \(wX_1\) by \(q^{N+r}X_1\) on this same lane preserves the raw \(q^{N+r}\) observation and the reduced graph below order \(q^{N+r}\), but changes the carry by \(q^r\), nonzero modulo any distinct test prime. This is a failure of recovering the test-prime label from a fixed amount of digit-prime data, not a contradiction to the coefficient that the source kept. The small-prime fixture tests only the finite normalization and makes no assertion about the source's requirement of a sufficiently large digit prime in its priced estimates.

The exact replay tested 584 literal scalar membership residues by the two actual weighted receiver changes \(7g,126g\), 11,096 reduced binomial coefficients (including negative exponents), 1,045 coefficient reductions at successive depths, and 44 distinct-prime hostile controls. These are bounded checks of the stated lane formulas, not a recomputation of the full signed return matrix.

## 4. What is still missing

The bridge uses the supplied chapter-65 Witt functor and a named return functional already available on the fixed carrier. It does not construct an intrinsic placement of the carry at \(D\) in either foundation. The source uses its full central tuple to determine the copy of the exact carry. Its \(H\)-bound charges that copy on the original array; its \(J\)-bound first forgets the exact carry, clips the copy carrying \(y\), and then uses the equality of costs for the two different shared values \(w,w'\) in the common independent context of §28.2. That cost equality is not a local bijection preserving the original share tuple. Our coefficient calculation does not supply that independence, the normalized cost identity or the same marked \(H,J\) estimates. These, as well as a genuinely intrinsic placement of the integer reading before reduction, would be required for any further transfer. No analytic consequence of Proposition 8.1 is asserted.

