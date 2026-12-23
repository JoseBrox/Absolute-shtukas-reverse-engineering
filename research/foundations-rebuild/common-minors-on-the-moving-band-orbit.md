# Common minors on the moving-band rectangular orbit

The moving section of [the critical-slope calculation](the-prime-seven-rate-at-a-critical-endpoint-slope.md) admits a comparison using the same signed minors for the real and prime estimates. One must keep the actual column list on each side of the moving boundary: the two lists need not give the same raw image. This note proves the comparison on one explicit strict original orbit, with arbitrary positive prices on padded words and any prescribed grouping of its unchanged coefficient rows.

## 1. The original orbit and its refined pieces

Use standard normal marginals on the two disjoint supports, and choose
\[
 (t_1,t_2,t_3)=(1,2,4),\qquad (V,U)=(1,2),\qquad w=3/4 .
\]
Thus \(d=t_2-t_1=1\), \(V'=V+d/2=3/2\), the strict lower endpoint for \(w\) is \(1/2\), and the right edge cutoff is \(b=1/6\). Use all original scores from [the supporting-profile calculation](joint-support-on-the-moving-band.md), including the uncentered high additions \((d/2,d/2,0,d)\). Keep the right columns \(b_j^-=e_j\), \(b_1^+=(1,2,0)^t,\ b_2^+=(1,1,1)^t,\ b_3^+=(1,0,3)^t\), and the left columns \(C(q_r)=(e_1,e_2,e_1+e_2,e_1+q_re_2)\). The companion parameters in order \(1+,1-,2+,2-,3+,3-\) are \((2,2,7,2,2,2)\).

Split the original right pieces \(P_1,H_{23}\) into the subband \(z<b\) and its complement in each piece. Keep \(H_{12},Q_3\) whole. Here \(z=S_{1,R}+t_1\) on \(P_1\) and \(z=-S_{1,R}-t_2\) on \(H_{23}\), in the respective literal \(S_{1,R},S_{3,R}\) frame. This gives six right pieces. On the first three original bands \(P_1,H_{12},H_{23}\) the active right triples are \(+++,-++,--+\), in that order. On the bottom the triple is \(---\); for minus labels 1 and 2 the actual source is \(R_3=\{S_{3,R}\ge t_3\}\), not \(Q_3=\{S_{2,R}\ge t_3\}\).

On the left use the common ordered target pieces
\[
 P_V,\quad D=P_{V'}\cap R_V,\quad H=P_U\cap R_{V'},\quad Q_U,
\]
where the standard notation is \(P_s=\{S_1\ge-s\}\), \(R_s=\{S_3\ge s\}\), \(Q_s=\{S_2\ge s\}\), now on the left. The first three pieces sum directly to \(P_U\). In the three repaired right pieces, split \(D\) into the actual two-support strip \(B_{\delta(x)}=\{-V-\delta(x)/2<S_{1,L}<-V\}\) and its complement in \(D\). The unscaled advantage is \(\delta=1/4\) on \(H_{12}\) and \(\delta(z)=1/4-(3/2)z\) on the other two repaired pieces.

| Left target piece | High companion pair | Low companion pair |
|---|---|---|
| \(P_V\) | \(1,4\) | \(1,4\) |
| \(D\), including either subpiece | \(1,4\) | \(1,3\) |
| \(H\) | \(1,3\) | \(1,3\) |
| \(Q_U\) | \(2,3\) | \(2,3\) |

All these source leaves are the displayed physical leaves except label 3 in the bottom left row: it remains on the original \(R_U\) graph. In each repaired right piece replace the selected low label 4 on \(P_V\) and the selected low label 3 on \(B_\delta\) by the same incoming original high label 4, as follows:

| Right piece | Incoming original column | Displaced receiver's right label |
|---|---|---|
| \(P_1,\ z<b\) | \((1-,4)\) | \(2+\) |
| \(H_{12}\) | \((1+,4)\) | \(2+\) |
| \(H_{23},\ z<b\) | \((1+,4)\) | \(2-\) |

There are \(27\) sectors: three repaired right pieces with five left pieces, and three other right pieces with four. Each has positive rank. Let \(\theta_\omega\) denote its rank. The unsplit left masses are \(\Phi(1)\), \(\Phi(3/2)-\Phi(1)\), \(\Phi(2)-\Phi(3/2)\), and \(1-\Phi(2)\), respectively. Inside a repaired right piece \(R\) the split-off mass is
\[
 \int_R \big[\Phi(1+\delta(x)/2)-\Phi(1)\big]\,d\nu_R(x),
\]
where \(\nu_R\) is the restricted original one-frame right rank law. This formula uses only the disjoint product rule, not a simultaneous scalar law for incompatible frames. A sector drawn with probability \(\theta_\omega\) and a uniformly chosen one of its six active columns have exactly the selected AP26T original label and score law: the table only refines those selected carriers. In particular the supporting means of the rectangular orbit are \(\alpha_R=w\partial_u\psi\) and \(\alpha_L=\partial_v\psi\) at \((w,1,0)\), with \(\psi(u,v,\beta)=J(B;uX+vY+\beta)/6\), not the means of the unmodified section.

## 2. Primitive diagonal maps and signed matrices

On the right bottom, projection along \(P_3\) identifies the two original primitive complements \(R_3\) and \(Q_3\) at every depth, with spill into \(P_3\). On the left bottom the corresponding assertion identifies \(R_U\) and \(Q_U\) by projection along \(P_U\). These integral identifications follow from the two complementary-splitting identities in each case. On every other physical diagonal, the source and target cuts coincide. In particular every column of a moving replacement acts on the same physical subcut, and the incoming column is the full original signed column. It is not replaced by a rationally purified receiver.

Order physical pieces right first and left second. A right graph spills into earlier right pieces; if the right factor is diagonal, a left graph spills into earlier left pieces. Refining \(D\) into two pieces does not change this ordering, since both precede the bottom left piece. Original coefficient row projections commute with these physical maps. A true word-score cut is always taken **in the original source domain**, before using the physical diagonal. For graph sources, its image is the restriction of the same primitive isomorphism; one does not assign a new score to the graph's receiving coordinate.

For the moving split, start with finite same-frame rectangle refinements on the disjoint supports. Keep rectangles wholly on one side of the moving boundary. Retain the undecided rectangles as earlier target cells but omit their source leaves. The omitted one-slot rank tends to zero by the bounded left Gaussian density. At fixed \(N,h\) this changes the ordinary length bound in a row group of size \(m_T\) by at most \(hm_T N\epsilon\) when the one-slot omitted rank is \(\epsilon\). In fact each certain rectangle has the displayed physical primitive diagonal; the rank of the tensor cells omitted in a given sector is charged at \(hm_T\) per unit rank. First take the rectangle limit at each fixed \(N,h\), so the raw estimate below has the exact weights \(\theta_\omega\) before they are used in Jensen's inequality. This argument makes no claim that an abstract rank-completed sloping cut has a canonical integral projector. It uses no common scalar grid for the three incompatible frames.

An unchanged sector has nonsingular signed matrix by the original right triple and its three nonsingular companion pairs. For the three repaired right pieces the determinant magnitudes on \(P_V\) are \(48,144,144\), and those on \(B_\delta\) are \(24,72,72\), in the displayed order. For example, the coefficient of the designated receiver in the three original incoming right expansions is respectively \(6,2,2\). The ratio of determinant magnitudes is that coefficient multiplied by \(2/q_r\) on \(P_V\) or by \(2\) on \(B_\delta\). This verifies nonsingularity over \(\mathbb Q\); the prime comparison uses the unchanged signed integer matrices in the original row coordinates, not those expansions as integral basis changes.

## 3. Capacity on the entire priced coefficient matrix

Put \(c=\Phi(2)\) and \(s=-\log c>0\). Give sector \(\omega\) the capacity \(\lambda_\omega=\theta_\omega/c\). For any original paired label with left index 1 or 4, its occurrence mass is at most \(c\), since such labels are absent on \(Q_U\). For left index 2 or 3 the mass is at most \(1-\Phi(1)<c\), since those labels are absent on \(P_V\). The moving replacements do not break either restriction. Every sector uses distinct original labels. Therefore the sum of capacities over occurrences of any original label is at most one. Tensor products of these capacities preserve that inequality for each original prefix. The slack is \(s\) per row and slot. The capacities are not asserted to be optimal.

Use the actual exact-count padded orbit and the two padded thresholds of [AP24c, §4](rectangular-cuts-at-one-supporting-direction.md#4-a-single-permutation-orbit-of-input-conditions). For \(N\) slots let \(M=6^N\); denote the tail length by \(L_N\). Fix any partition of the original coefficient rows into groups \(T\) of sizes \(m_T\). For each tensor-sector, take one nonzero block Laplace term of its full nonsingular coefficient matrix. This allocates its distinct original prefixes among the prescribed row groups, with a square nonsingular signed matrix in each group.

Drop allocated prefixes whose counts fail the tolerance \(\eta_N\) of the padded orbit. For each retained prefix choose one exact-count extension tail, independent of sector, row group, prime, and depth. Restrict its actual primitive source leaves by both original prefix thresholds and then tensor with the common AP24c lower-tail event. This is a subimage of the actual padded orbit in every group. The sum of deleted ranks, including frequency deletions, is
\[
 \Xi_N=\sum_T\Xi_{N,T}
   =O\big(M e^{-c_1N\eta_N^2}+M e^{-c_1 L_N}\big)
\]
for a fixed \(c_1>0\). Indeed the rank-weighted one-slot column law is precisely the selected one, so tensor products give the independent product law across slots. Each original score marginal of that mixture has exponential moments near zero, since there are finitely many restrictions of Gaussian score laws to the original leaves. The two score tails and the label-frequency tails can be estimated separately; no independence of the right and left scores inside a moving cell is required. The Laplace allocations partition all sector occurrences, so summing the deletion bound does not introduce the number of row groups.

For each tensor-sector and group complete the frequency-surviving assigned columns by distinct standard coordinate axes to obtain a nonsingular integer square matrix \(K_{\omega,T}\). These axes are only proof columns. Write \(k_{\omega,T}\) for their number and \(k_T=\sum_\omega\theta_\omega k_{\omega,T}\), where from this point \(\theta_\omega\) and \(\lambda_\omega\) denote the tensor-sector weights and capacities. Let \(I_T\) be the actual projected padded raw image. At a prime \(p\) and any ordinary depth \(h\) its ambient deficit satisfies
\[
 hm_T-\operatorname{len}_{p,h}(I_T)
 \le \sum_\omega\theta_\omega v_p(\det K_{\omega,T})+h\Xi_{N,T}.
 \tag{1}
\]
To prove this, the completed diagonal on a primitive piece has length at least \(hm_T-v_p(\det K_{\omega,T})\) per unit rank. Removing proof axes loses at most \(hk_{\omega,T}\) per unit rank. The subsequent original score and tail restrictions lose at most \(h\) times the deleted ranks. In the increasing physical target filtration the intersection with the raw image contains the selected source images with diagonals in that initial segment. The induced graded image thus contains the indicated restricted diagonal images; earlier spill cannot lower their summed lengths. This proves (1), with the rectangle limit of §2 taken first when using finite refinements. The rank-correct defect \(e_{p,h}(I_T)\) is at most the ambient deficit; (1) does not assume monotonicity of rank-correct defect under enlarging an image.

Now put arbitrary positive prices \(z_W\) on all original padded words, and let \(G'_T\) be the full original coefficient Gram on the group. Use the same representative tail previously chosen for each retained prefix. Put \(Z=\sum_\omega\lambda_\omega=c^{-N}\) and price each proof axis at \(\varepsilon/Z\), where \(\varepsilon>0\). With the corresponding diagonal price list \(z_{\omega,T}\) on \(K_{\omega,T}\), incidence gives
\[
 G'_T+\varepsilon I
 \succeq \sum_\omega \lambda_\omega
 K_{\omega,T}\operatorname{diag}(z_{\omega,T})K_{\omega,T}^{t}.
\]
Each actual retained word spends at most its own full price; each coordinate axis spends at most \(\varepsilon\), since it occurs at most once in any completed matrix. This is a comparison on the entire priced matrix. It uses no independent real metric on a selected physical lift and no product-price hypothesis.

Apply logdet concavity at the exact rank weights to the minor Grams multiplied by \(\lambda_\omega/\theta_\omega\). Its scaling term is \(m_TNs\). For any fixed finite prime set \(\mathcal P\), the integer determinants satisfy \(\log|\det K_{\omega,T}|\ge\sum_{p\in\mathcal P}\log p\,v_p(\det K_{\omega,T})\). Using (1) gives
\[
\begin{aligned}
 2\sum_{p\in\mathcal P}\log p\, e_{p,h}(I_T)
  +\sum_W d_{T,W}\log z_W +m_T N s
 \le{}& \log\det(G'_T+\varepsilon I)
       +k_T\log(Z/\varepsilon)\\
     &+2h\Xi_{N,T}\sum_{p\in\mathcal P}\log p ,
\end{aligned}
\tag{2}
\]
where \(d_{T,W}\) is the retained assignment mass. The same proof allows the ambient deficit in place of \(e_{p,h}\). For arbitrary whole-word prices retain this assigned sum, rather than substituting a product profile. The determinant and its prime valuations are from exactly the same signed minor.

With \(h=h_N=\lceil N^{5/4}\rceil\), \(\eta_N\ge 2N^{-1/8}\), \(L_N\ge N^{7/8}\), and \(\varepsilon=e^{-N}\), the two error terms in (2) sum to \(o(NM)\) over the groups. In particular at unit prices a single full-row group gives the AP24c operator-norm comparison on this orbit with strict slack \(s/2\) in the log-norm bound, by the original padded coefficient operator estimate. The per-group inequalities are not an assembly statement identifying the raw image with its separate group projections.

## 4. A literal hostile row and exact replay

On \(H_{23}\) choose the right band \(z\in(1/24,1/12)\). Then \(\delta\in(1/8,3/16)\). In \(D\), the original left bands \(S_{1,L}+V\in(-1/20,-1/40)\) and \(S_{1,L}+V\in(-1/8,-1/10)\) lie strictly on the \(B_\delta\) and \(D\setminus B_\delta\) sides respectively. Their signs follow from \(2(S_{1,L}+V)+\delta\), with margins \(1/40\) and \(1/80\). Both bands are primitive and have positive rank in their literal frames. On the singleton original row \(e_2\otimes e_2\), any nonsingular block Laplace allocation must use the sole nonzero entry. This is the receiving \((2-,3)\) of entry \(1\) on the unswitched band, and the incoming \((1+,4)\) of entry \(4\) on the switched band. The complementary signed cofactor is \(18\) on both, giving full determinants \(18\) and \(72\). At depth two at 2 the singleton raw images have different lengths. The real and prime comparison in (2) pays precisely those two different minors.

The [accompanying Python replay](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/computations/moving-band-rectangular-orbit) uses standard-library integer Bareiss expansion and exact rational endpoint comparisons. It checks all \(27\) literal signed matrices and \(24{,}921\) signed minors, all \(203\) six-row partitions, and \(18{,}198\) nonzero allocated sector/group minors over \(674\) group instances. It also checks exact finite Gram residuals on the original labels at nonfactorized integer prices and the hostile row calculation. The rational finite capacity in that Gram check is a test of the incidence mechanism, not a replacement for the Gaussian weights proved above.

The theorem concerns this original moving carrier and fixed finite collections of primes. It asserts neither equality of raw charts across the switch nor new explicit summed rates at \(2\) or \(3\), and it does not identify a full projected assembly from independently compared groups.
