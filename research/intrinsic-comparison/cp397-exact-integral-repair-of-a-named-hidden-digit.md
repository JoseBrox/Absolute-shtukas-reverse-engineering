# CP397: exact cost of repairing an original hidden digit

On the [strict five source-tag holds][strict], keep the same original short pair \(A=(Y_{12},Y_{23})\), the actual tied raw axes, and both named hidden readings \((u,v)=(Y_{01},Y_{30})\) on the \(A\) kernel. The [placed-error test][test] exhibited a raw perturbation invisible at the dyadic cap and at seven but changing \(v\) at depth \(49\). We compute the smallest squared inherited raw norm required to correct that named digit under an integral coefficient guard. This is a fixed-carrier geometric cost, not a placed-tensor error term or a bound on all possible repairs.

## The exact integral problem

For an integer \(q\ge0\), require the correction to have every actual raw coefficient in \(2^q\mathbf Z\), all five strict holds and the two short readings zero, and actual raw hidden residue \((u,v)\equiv(0,7\cdot 2^q)\bmod49\). This removes the error from the negative literal witness in the preceding note. With this guard the minimum squared raw norm is
\[
 118\cdot 4^q .
\]
More generally, for a fixed positive denominator \(D\) prime to 14 and actual coefficients in \((2^q/D)\mathbf Z\), the same required residue over \(\mathbf Z_{(2)}\cap\mathbf Z_{(7)}\) costs exactly \(4^q m(D\bmod7)/D^2\), with
\[
 m(\pm1)=118,\qquad m(\pm2)=258,\qquad m(\pm3)=528 .
\]

Indeed, multiply by \(D/2^q\) so the coefficients are integral. The original held and short equations force the four selected pin values to be zero and the remaining aggregates to be \((k,l,-2l,4l)\). The original hidden output is \((2k+l,k+4l)\). Thus the residue requires \(k\equiv-D\bmod7,\ l\equiv-2k\bmod49\). With \(D=1\) and energy at most 118, the Cauchy bound \( (4k^2+68l^2)/5\le118\) forces \(|k|\le12, |l|\le2\). The congruences force \(k=-1,\ l=2\). The required tag contrast is \(153k+204l=255\), from the exact fifth hold; no free coordinates can decrease the cost because all are observer-invisible and add nonnegative energy. Embed the complementary tied copies literally, so the real squared energy on the independent tag coefficients has weights \(4,4,4,3\) per site.

An optimal witness for the integer phase is given by the five unheld tags at each site in lexical order:
\[
 (-2,1,2,-2,0),\quad (0,0,1,1,0),\quad
 (-1,-1,-1,-1,0),\quad (1,2,1,2,2).
\]
Its unheld sums are \((-1,2,-4,8)\), its contrasts are \(264,0,0,-9\), and its four energy terms are \(52,8,16,42\). Hence its literal hidden output is \((0,7)\). The exact minima for the other two unsigned phases are attained at \((k,l)=(-2,4)\), \((-3,6)\), respectively; negative phases are obtained by negation.

For a reproducible finite certificate, run \(\texttt{node computations/support/cp397-strict-named-digit-repair.js}\). It enumerates the finitely possible aggregate cosets with Cauchy energy at most each displayed upper bound. On a given site it enumerates the first four integers within the exact energy bound and sets the fifth by the prescribed sum. Retaining the least weighted energy by **literal contrast** is valid since the sites interact in the residual equation only through the sum of those contrasts. Min-plus combination over the four sites gives exactly the three prices; for \(D=1\) the winning contrast profile is unique, not necessarily every raw vector. No replacement norm or relaxed lattice is used.

The denominator guard matters: if arbitrary semilocal denominators are allowed without penalty, divide the integer witness by \(98n+1\) for positive integers \(n\). This changes neither the protected residue nor the homogeneous held equations, and retains dyadic depth in the semilocal sense, but the norm tends to zero. The nonzero residue precludes a zero vector, so the infimum is zero and is not attained. An arithmetic height/denominator budget cannot be suppressed when interpreting the integral price.

## Price at arbitrary hidden depth for this named ray

At the transition from \(7^h\) to \(7^{h+1}\) use the analogous target \((0,2^q7^h)\). In the integral numerator coordinates this is \((0,D\,7^h)\); its two congruences force both \(k,l\) to be multiples of \(s=7^{h-1}\), with \((k/s,l/s)\) in the same phase coset as above. Write \(j\in\{1,2,3\}\) for the unsigned residue of \(D\) modulo seven. The optimal aggregates are exactly the appropriate sign of \(s(-j,2j)\) at every depth. One certificate uses the real minimum at a prescribed aggregate,
\[
 G_{\rm real}(k,l)=\frac{4k^2+68l^2}{5}+\frac{(153k+204l)^2}{86190}.
\]
It follows from orthogonal decomposition into the equal tag sums and the actual contrast. Checking the finite level-one aggregate candidates by this formula shows every other aggregate costs more even over the reals than \(m(j)\). A scaled optimal level-one witness costs \(s^2m(j)\), so no other aggregate can win at a higher level. This argument does not assume the optimal integer vector at depth \(h\) is a scaled level-one witness.

On the unit aggregate ray \((-1,2)\) the squared real coefficient is \(\gamma=94563/1690\). The exact higher-depth price has the form
\[
 \frac{4^q}{D^2}\left[j^2\,7^{2h-2}\gamma+\epsilon(j\,7^{h-1})\right],
\]
where \(\epsilon(n)\ge0\) is even and periodic in \(n\) modulo \(1690\). To see this, the rational real least lift on the numerator ray has unheld tag values \(X_i/5+(r_t/w_i)/338\) at aggregate \((-1,2)\); its exact common denominator is \(1690\). Translating by 1690 copies is therefore an actual integral raw translation. The squared excess is precisely the squared distance to the real least lift in the affine coset, by orthogonality, and is unchanged by that translation or simultaneous negation. There is a nonempty integer coset at each \(n\) by scaling a witness. Thus the excess is uniformly bounded in depth at any fixed coefficient normalization, while the leading energy grows exactly quadratically in \(7^{h-1}\).

## A higher cap has two independent digit choices

The actual hidden image over \(R=\mathbf Z_{(2)}\cap\mathbf Z_{(7)}\) is \(u-2v\equiv0\bmod7\) with both marginal images full. At any depth \(h\ge1\) its transition from modulo \(7^{h+1}\) to modulo \(7^h\) has **49** kernel elements, not just seven. These are precisely the changes \((7^h\eta,7^h\theta)\) with \(\eta,\theta\in\mathbf F_7\). Literal integral aggregate witnesses are
\[
 k=7^{h-1}(4\eta-\theta),\qquad l=7^{h-1}(-\eta+2\theta).
\]
They give exactly those two hidden outputs and are realizable on the actual unheld tags with zero pins; adjust the fifth reading by its already proved aggregate-zero unit witness. Scaling by \(2^q\) merely permutes the same protected-depth choices since two is a unit at seven. Thus a decoder that only knows the previous cap and the dyadic divisibility has not fixed either next coordinate, even on this original held kernel. The price above pertains to the marked phase \((0,7\cdot2^q)\) at the first such transition.

[strict]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3280331ea907a87b5ace743e44f0a97090139f40/research/intrinsic-comparison/cp397-common-holds-for-complementary-observers.md
[test]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/284cfa1b24fb7bde9f132972725886ab4b56dd54/research/intrinsic-comparison/cp397-unit-scale-placed-error-and-hidden-depth.md
