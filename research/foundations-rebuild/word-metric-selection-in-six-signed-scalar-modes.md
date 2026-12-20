# A word-metric selection in the six signed scalar modes

**RECOVERY37.** On the original 456-dimensional primary comparison, fix its independently specified Euclidean word metric and the **actual** named forward receiver. Among all integral determinant-one comparisons in the six genuine ENTRY33 scalar modes, there is a unique minimum of squared Hilbert–Schmidt norm. Its held signed pair is \((0,0)\), and its prescribed mixed \(W\) entry remains \(-1\). If the receiver is not fixed, four integral comparisons tie for this minimum, including the independent UW32 unit used as the baseline and a second map with the opposite held pair. If one relaxes the same constraints to real coefficients, the unique minimizer instead has a **nonzero** held reading. The metric rule is supplied by the finite word model, not claimed to be an extremal principle proved by AP-007.

## 1. Independent metric and fixed six-mode family

Use the original primary signed raw stock of [891287a](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/891287a6027f34050f16f63efcb323681b961c0a). In each actual five-vertex graph component use the ordinary counting Euclidean metric on \(\mathbf R^V\), where \(V=\{0,1,2,4,8\}\). Give the positive augmentation space its restricted metric and the true negative quotient by constants its quotient metric. Thus the original rooted bases have Gram \(I+\mathbf1\mathbf1^t\) and its inverse \(I-\tfrac15\mathbf1\mathbf1^t\), respectively. Give each physical scalar copy its unit metric and make components orthogonal. Source \(P=P_3\) and target \(X=X_2\) take the induced positive metrics. These are distinct from the symmetric **signed** pairing between opposite raw slots, written \(\langle\ ,\ \rangle_\pm\). The Euclidean metrics are defined without a second head, its held value, the solver basis or a route choice. Hilbert–Schmidt norm uses an orthonormal source basis, hence is basis independent. A common rescaling of the metrics, or separate positive global scales on source and target, cannot change the argmin; no independence from arbitrary relative scalar-tag weights is claimed.

Let \(F_0\) be the alternate independently constructed UW32 unit; no original repaired second head is read. In the zero-based raw slots let \(x=e_{33}^{[0]}\) and \(y_j=e_{41}^{[s_j]}\) for \(s_j=0,1,2,3,8,9\), \(j=0,\dots,5\). The actual opposite outputs are
\[
 Y_A=e_{32}^{[4]}+e_{33}^{[4]}+e_{34}^{[4]}+e_{35}^{[4]},
 \qquad Y_j=-e_{41}^{[s_j^*]}-e_{43}^{[s_j^*]} .
\]
Write \(\alpha(v)=\langle v,Y_A\rangle_\pm\), \(\beta_j(v)=\langle v,Y_j\rangle_\pm\). With real or integral \(d=(d_0,\dots,d_5)\), set \(Y_d=\sum d_jY_j\), \(\beta_d=\sum d_j\beta_j\), and
\[
 H_d(v)=\alpha(v)Y_d-\beta_d(v)Y_A,\qquad F_d=F_0+H_d|_P .
\]
This is the six-mode affine family; no additional nonhomogeneous mode, degree, stock or comparison chart is considered. The replay verifies each mode on the full raw carrier, with actual first/fourth companions, all compulsory carries, the fixed image, and all 292 named rows. The raw skew condition is immediate from the displayed pairing formula. The old named \(W\) coefficient at target \(e_{21}^{[0]}\) on source \(e_{26}^{[0]}\) stays \(-1\).

## 2. Exact determinant and named receiver

Put \(v_A=F_0^{-1}Y_A\), \(u_j=F_0^{-1}Y_j\), \(u_d=\sum d_ju_j\). The inverse images are computed from the independently solved graph and use the exact ENTRY33 checks:
\[
 v_A\in P\cap A_{12},\quad u_j\in P\cap A_4,\quad r(v_A)=0 ,
\]
where \(r(v)=v^{[0]}_{30}\) is the original receiver. The two rows \(\rho_j=r(u_j)\) and \(\sigma_j=\alpha(u_j)\) are
\[
\begin{aligned}
 \rho&=(8254676581190501,\ 182272116994135,\ -462186103041848,\\
      &\qquad -3403749468665209,\ -25237207085298,\ -8023544427621487),\\
 \sigma&=(-3,0,0,2,0,2).
\end{aligned}
\]
On \(P\), \(F_d=F_0(1+N_d)\), with \(N_d(v)=\alpha(v)u_d-\beta_d(v)v_A\). The form \(\langle F_0v,w\rangle_\pm\) on \(P\) is alternating, so \(\alpha(v_A)=0\), \(\beta_d(u_d)=0\) and \(\beta_d(v_A)=-\alpha(u_d)\). The rank-two determinant formula gives
\[
 \det F_d=(1+\sigma\cdot d)^2,\qquad
 r\circ(1+N_d)-r=(\rho\cdot d)\alpha .
\]
Thus determinant one admits **both** branches \(\sigma\cdot d=0,-2\). The receiver is kept exactly iff \(\rho\cdot d=0\). The target receiver mate stays as its fixed literal axis in \(X\). On the two unit branches the inverse \(1+N_d\) is respectively \(1-N_d\) and \(1+N_d\), since \(N_d^2=(\sigma\cdot d)N_d\). For all source cuts the same argument as ENTRY33 applies: the only nontrivial source mark values of \(\alpha\) come in marks \(3,4\), those of \(\beta_d\) in \(3,12\); their correction vectors are respectively in \(P\cap A_4\) and \(P\cap A_{12}\). These inclusions hold for both the map and its inverse. The signed held readings are
\[
 \big((F_dx)_{7,41},\ (F_dy_3)_{4,33}\big)=(-d_3,d_3).
\]
Here the baseline \((0,0)\) is independently evaluated on the reconstructed \(F_0\), not prescribed to the solve.

## 3. Integral minimum

On \(P\) the seven coordinate axes \(x,y_0,\ldots,y_5\) are pairwise orthogonal units. In these positive scalar slots the original mark \(3\) keeps only \(e_{33}\) from the \(32\)–\(35\) block and only \(e_{41}\) from the \(40\)–\(43\) block. Thus \(\alpha,\beta_j\) are exactly the stated signed scalar coordinate reads on \(P\) and vanish on the orthogonal complement of those seven axes. We have \(H_dx=Y_d,\ H_dy_j=d_jY_A\); the \(Y_j\) are orthogonal with squared norm 2, and \(Y_A\) has squared norm 4. Thus \(\|H_d|_P\|_{\mathrm{HS}}^2=6\|d\|_2^2\). The actual scalar outputs determining the cross term are:
* the pairs \((F_0x)_{s_j^*,(41,43)}\) are \((1,1)\) for \(j=0,5\) and \((0,0)\) otherwise;
* the four entries \((F_0y_j)_{4,(32,33,34,35)}\) are each \(-1\) for \(j=0,5\) and zero otherwise.

Consequently, with \(e=(1,0,0,0,0,1)\), the **energy difference** is
\[
 \|F_d\|_{\mathrm{HS}}^2-\|F_0\|_{\mathrm{HS}}^2
   =6\|d\|_2^2-12(d_0+d_5)
   =6(\|d-e\|_2^2-2).
\]
The same difference holds for the squared distance to the natural \(e_2|_P\): that natural map kills all seven tested source scalar axes. The graph metrics affect neither difference because these mode changes have only scalar-input, scalar-output support.

A comparison no more costly than \(F_0\) has \(d=e+c\) with at most two nonzero coordinates of \(c\), each \(\pm1\), or \(c=0\). Since \(\sigma\cdot e=-1\), a unit branch forces \(\sigma\cdot c=\pm1\). Thus \(c_0=\pm1\); the only possibilities are one other nonzero coordinate, at index 3 or 5, with the same sign as \(c_0\). This gives exactly four equally energetic unit maps:

| \(d\) | \(\sigma\cdot d\) | Receiver change coefficient \(\rho\cdot d\) | Held signed pair |
|---|---:|---:|---:|
| \((0,0,0,-1,0,1)\) | 0 | \(-4619794958956278\) | \((1,-1)\) |
| \((0,0,0,0,0,0)\) | 0 | \(0\) | \((0,0)\) |
| \((2,0,0,0,0,2)\) | \(-2\) | \(462264307138028\) | \((0,0)\) |
| \((2,0,0,1,0,1)\) | \(-2\) | \(5082059266094306\) | \((-1,1)\) |

The first has the opposite held pair to that of the baseline. Only the second preserves the actual receiver. There are no additional integral maps hidden among nonintegral parameter vectors: the named raw outputs of \(F_dx-F_0x\) recover each \(-d_j\) individually. This proves unique discrete minimization over the entire specified family, not only along one previously chosen gauge ray.

## 4. Hostile real comparison and scope

Over \(\mathbf R\), minimize by orthogonally projecting \(e\) onto each of the two affine hyperplanes cut out by \(\rho\cdot d=0,\sigma\cdot d=0\) or \(-2\). The common denominator from the two-row Gram matrix is
\[
 \Delta=\|\rho\|^2\|\sigma\|^2-(\rho\cdot\sigma)^2
        =186416195030713782375785962784703.
\]
The squared distances \(\|d-e\|^2\) at the branch optima have respective numerators
\[
 123245725111421290190926698418256,\qquad
 167270499595854829951010243552376
\]
over \(\Delta\). The zero-phase branch therefore wins strictly, but its held reading is
\[
 -39326604643036886045470182075865/
 62138731676904594125261987594901 \ \approx -0.632884 .
\]
This test retains the same real linear equations, receiver and signed determinant. It is not an integral lift and disproves selection by the *real* relaxation of the supplied extremal rule. In particular neither the positive \(L^2\) metric alone (even over the integers if the receiver is forgotten) nor this continuous extremum identifies the original held entry.

The supplied rule selects the held pair \((0,0)\) on this actual six-mode **integral** family. It does not reconstruct the full native graph, prove optimality over arbitrary permitted corrections, or identify AP-007's measured flags with this finite word Euclidean extremum. Any claim of a canonical AP selection still needs such a geometric comparison law.

## Replay

Run the supplied checker with the pinned [UW32 script](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9a76bca00bf1fc7513f5e8ee7e490006047140d8/research/foundations-rebuild/rebuild-joint-uw32.js), [ENTRY33 script](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9fedb1d6c602bbbe3adfc9b375459bed7b3a1e3d/research/foundations-rebuild/held-out-signed-entry33.js), and their same five exact inputs from the primary [891287a pin](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/891287a6027f34050f16f63efcb323681b961c0a). The CLI verifies their seven Git blob IDs. It never uses the original repaired native second head or an original held-out target.

```sh
node native-signed-value-recovery37.js \
  rebuild-joint-uw32.js held-out-signed-entry33.js \
  sixteen-letter-compatible-outgoing-comparison.js \
  sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js \
  sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js \
  sixteen-letter-eight-donor-small-integral-isomorphism.json \
  sixteen-letter-fixed-W-scalar-obstruction.js
```

The check reports 912 raw rows, 8,733,312 carry pairings across the six modes, 292 named maps, 73 integer points in the complete energy ball, four tying unit candidates, and the two exact real projection certificates.
