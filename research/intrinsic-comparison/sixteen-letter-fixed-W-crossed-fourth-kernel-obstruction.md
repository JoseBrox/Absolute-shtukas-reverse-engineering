# Two retained fourth-kernel vectors obstruct an exact signed W comparison

**Result (outstanding, scoped).** The [previous obstruction](sixteen-letter-fixed-W-core-receiver-adjoints.md) froze the whole old \(P_3\) projection. The new one freezes only the literal \(W\) comparison and two primitive memberships in the fourth kernel. It allows arbitrary internal second-head edits and does not freeze the first head. A legal fourth-head change moves one of the pinned vectors and cancels this specific forced form; it is not a full signed completion.

Use the actual four negative core slots \(4,5,6,7\), with true positive mates \(0,1,2,3\) under the symmetric physical pairing. In their zero-based 44-dimensional raw coordinates put
\[
 u=e_0+e_1+e_3+e_5+e_6+e_8+e_9+e_{11}+e_{13}+e_{14},\quad
 c=e_{22},\quad s=e_6,\quad d=u+c.
\]
Write subscripts for placements. Each \(d_i\) is primitive in the actual fourth kernel. Modulo the same literal second image, \(u\) has an \(A_4\) representative, \(u-s\) has an \(A_5\) representative, and \(c\) belongs to \(A_5\). The vectors \(s_i\) are in the literal \(P_3\cap W\).

For a second head \(q_2\) satisfying \(q_2+q_2^*=1\), put \(B(x,y)=\langle q_2x,y\rangle\) on the negative sectors. It is alternating there because the physical negative sectors are isotropic and the ambient pairing is symmetric. The first-argument correction by a negative literal second-image vector is fixed by \(q_2\) and pairs to zero with every negative vector; the second-argument correction pairs to zero with \(q_2x\) by isotropy of the second image. So \(B\) descends modulo those corrections. The \(A_4,A_5\) carries make same-mark pairings vanish. Expanding \(B(d_i,d_j)\) therefore leaves
\[
 B(d_i,d_j)=M_{ij}-M_{ji},\qquad M_{ij}=\langle q_2s_i,c_j\rangle .
\]
The unchanged physical \(W\) map fixes \(M_{45}=-2,\ M_{54}=-1\); the whole four-row table has alternating part \(-J\oplus0_2\). If \(d_4,d_5\) remain in the kernel of a signed complementary fourth head commuting with \(q_2\), their \(B\) pairing must be zero: the fourth kernel is isotropic and contains \(q_2d_4\). It is instead \(-1\). This is a unit obstruction over every prime. Among the original four pinned directions an isotropic remaining slice has rank at most three.

To check that the kernel hypothesis is genuinely stronger than the literal marks, take \(f=e_{22}^*+e_{23}^*\). Add \(H-H^*\) to the current fourth head, where \(H\) sends raw negative slot 4 to \(+f(x)u\) at slot 5 and \(-f(x)u\) at slot 6. The correction lands in the fourth image and kills that image. In row convention it satisfies \(P_4(H-H^*)=0\) and \((H-H^*)P_4=H-H^*\); its square is zero. Thus the new head is idempotent and signed complementary, with exactly the same literal fourth image. The exact replay checks the original carries in both signs, annihilation on the literal \(U,W,I\) cuts, commutation with the first head and the **natural** second head, and compatibility with the earlier receiver shear. It does not commute with the installed second head: the literal old positive source \(e_{37}\) in slot 3 is killed by the correction, but its actual second-head output is sent to \(-(e_{22}+e_{23})\) in slot 0.

The changed fourth kernel contains \(d_4-u_5+u_6,d_5,d_6,d_7\). On this tilted plane the same forced crossed form is zero: \(B(u_i,d_j)=M_{ij}\), and row 6 minus row 5 of \(M\) is \((0,1,0,0)\), exactly canceling the unit plane. This shows one primitive release is necessary and sufficient to remove this particular four-vector obstruction. It does not construct a global signed \(q_2\), or discharge other crossings.

The [exact replay](sixteen-letter-fixed-W-crossed-fourth-kernel-obstruction.js) checks the marked representatives, physical pairings, 2,886 primitive carry tests for each direction type, and the zero tilted form, with no added stock.
