# Finite indices do not survive rank completion

This tests the completion boundary of [ramified base change](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c09c208e6bf0ac1730445adc5c947abb0b79120e/research/foundations-rebuild/print/ramified-base-change-for-the-gaussian-lattices.tex) and [compatible box descent](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/38bfe02a94fcfe847a4ec7c4b6df487ff7e51f29/research/foundations-rebuild/compatible-box-descent-over-number-fields.md) on the **same Gaussian degree model**, not an unrelated family of ordinary lattices. Its finite generated statements remain valid.

## 1. Independent literal caps from one frame

Use one nonconstant Gaussian site \(X\) in the actual field model, and choose increasing thresholds \(t_j\) with Gaussian tail \(2^{-j}\), \(j\ge1\). Let \(P_j\) be its upper cut and \(Q_j\) its lower opposite at the same threshold, with \(P_0\) the top and \(Q_0=0\). The cut of the sum of the two opposite zero-shifted frame vectors is the full zero cut. [The actual same-frame step law](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Model/Gaussian/Model/Steps.lean#L71-L82) and [the zero-cut rule](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Model/Gaussian/Model/Steps.lean#L123-L131) force \(P_{j,n}\vee Q_{j,n}\) to be the full cap at every depth \(n\). Their lengths add to \(n\) (the two Gaussian ranks have no atom at the threshold), so the meet is the floor by modularity and length strictness.

Let \(U_j=P_{j-1}\wedge Q_j\) with rank \(2^{-j}\). Its actual primitive cap equals \(P_{j-1,n}\wedge Q_{j,n}\): monotonicity gives inclusion; the ambient meet length is \(n2^{-j}\) since \(P_{j-1,n}\supseteq P_{j,n}\) and \(P_{j,n}\vee Q_{j,n}\) is full. Strict length proves equality. Thus the successive band caps really split the preceding upper cap, and earlier bands lie in the actual complementary lower cut to \(P_{j-1,n}\). They are independent in every named finite cap within a **single** frame. No blanket exactness of finite reduction on intersections is used.

## 2. A completed graph with two generic isomorphisms

Fix a rational prime \(p\). On the \(j\)th band use the literal integral graph
\[
  \Gamma_j=\{(p^{2^j}x,x):x\in U_j\}.
\]
It is a finite source formula, with graph cap given exactly by the integral split shear. Finite sums \(S_J=\sum_{j\le J}\Gamma_j\) have rank \(1-2^{-J}\). Their graph caps are direct by the second coordinate and band independence. Since their length already equals the primitive cap length of \(S_J\), actual inclusion gives exact equality. In the actual rank completion \(S_J\) tends to a limit \(S\) of rank one. At fixed depth the primitive cap map is \(n\)-Lipschitz and coordinate image is contractive; hence these literal cap images converge, not merely their marginal lengths. Both generic projections of \(S\) are isomorphisms onto the full one-row space: the image contains every finite band, whose ranks tend to one, and the domain has rank one. The second projection at each cap is also an isomorphism by length.

For the first projection at a place \(v\) over \(p\), scalar calibration and purity show exactly
\[
 D_{v,n}(\pi_1,S)=\sum_{j\ge1}2^{-j}\min(n,e_{v/p}2^j).
\]
The actual first image at each fixed \(n\) stabilizes once \(e_{v/p}2^j\ge n\): later band images are the literal floor. At other primes \(p\) is a unit, so there is no deficit. In particular over \(\mathbf Q\), if \(k=\lfloor\log_2 n\rfloor\), then \(D_{p,n}=k+n/2^k\). The uncapped index is infinite, although both generic projections are isomorphisms. One can give both projections full rank already on each finite approximant by using the slope-one graph on the remaining tail \(P_J\); the total local index of that approximant is \(J\). This exact obstruction is already to the **capped** source kernel inequality on *all* completed relations: the fixed map \(\pi_1=[1,0]\) has zero generic kernel and Hadamard budget \(\log2\), so any real-valued height satisfying that inequality there would require \(\eta(S)\ge (\log p)D_{p,n}-\log2\) for each \(n\). That is impossible. The source asserts the price rule on its specified finitely generated relations and is unaffected.

## 3. Exact boundary for this family and no finite-cap substitute

Replace \(2^j\) by arbitrary nonnegative integer exponents \(m_j\); allow any independent bands of masses \(\alpha_j\) as above. For an integral observer \(B\) with two input columns, put \(b_j=B(p^{m_j},1)^{\mathsf T}\). Ignore \(b_j=0\) in the image. At a finite place \(v\) let \(a_{v,j}\) be the minimum valuation of the entries of nonzero \(b_j\). The actual local primitive line is the primitive direction of \(b_j\) on the same band. A DVR row change computes its scalar image, and distinct band images stay independent in all output coordinates. At each cap,
\[
                 D_{v,n}(B,S)=\sum_{b_j\ne0}\alpha_j\min(n,a_{v,j}).
\]
As before, one checks this on literal finite bands, then passes to the limit at fixed \(n\). In the global weighted sum the contribution of any one active \(j\) is bounded by the normalized logarithmic norm of a nonzero entry of \(b_j\), which is at most \(\log H_B+m_j\log p\), where \(H_B=\max(1,\max_{\sigma,i}(|\sigma B_{i1}|+|\sigma B_{i2}|))\). The normalized product formula supplies the bound without principalizing a global image ideal. Consequently **every integral observer has finite total index** on this split graph if and only if \(\sum_j\alpha_jm_j<\infty\), with the converse detected by \(\pi_1\) alone. This is a sharp criterion for this family, not a classification of arbitrary completed relations.

Uncapped index has no rank-distance modulus even on finite generated graphs. Start at the identity graph and change its slope on only \(U_j\) to \(r^M\) for a prime \(r\). The intersection with the old graph contains the entire complementary graph, so rank distance is at most \(2\alpha_j\); both generic projections stay full. The full index increases by \(\alpha_j M\log r\), as large as desired. For **any fixed finite list of named finite caps**, take \(r\) outside their primes and \(M\) a multiple of the corresponding unit orders. Then the old and new graph maps agree at every one of those exact caps, while that excess is still arbitrarily large. This is an equality of the specified finite cap observations, not only agreement of dimensions.

A uniform upper bound on the same observer's full indices of approximants is also an upper bound on the limit index: every capped index is continuous at its fixed depth and the total is their nonnegative supremum over depths and finite place sets. Thus the extended total index is lower semicontinuous. Equality or continuity instead needs control of the tails. In this example the missing tail is precisely the unbounded reveal of the high-slope bands. This distinguishes rank approximation from an approximation in arithmetic price.

No new Lean compilation is claimed. Paired proofs checked the literal cap splittings, the absence of resaturation and the same-witness primitive indices.
