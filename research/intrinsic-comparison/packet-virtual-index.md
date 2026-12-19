# A Tor-corrected index for the external packet tensor

**Proved and independently reviewed on the ordinary CP121-C packet quotients.** For a map with finite-mass rank-zero kernel and cokernel, the signed arithmetic index satisfies a rank-weighted product rule **after** subtracting the Tor index. Tensor alone need not satisfy the rule, even for maps of positive normalized rank. An arbitrary second packet is allowed; its own torsion mass need not be finite.

## Indices and admissible maps

Work with the [external packet tensor](packet-product-size-tensor.md) at the product of the supplied sizes, and the [exact mass](packet-torsion-mass-exactness.md) $M$ of rank-zero objects. Call $f$ admissible if $K=\ker f$ and $C=\operatorname{coker}f$ have normalized rank zero and finite mass. Write
$$
\delta(f)=M(C)-M(K),\qquad w(f)=M(C)+M(K).
$$
Admissible maps preserve normalized rank. For composable admissible $f,g$, the six-defect exact sequence is
$$
0\to\ker f\to\ker(gf)\to\ker g\to
\operatorname{coker} f\to\operatorname{coker}(gf)\to\operatorname{coker}g\to0.
$$
Since finite-mass rank-zero objects are closed under subquotients and extensions, $gf$ is admissible. Additivity gives $\delta(gf)=\delta(g)+\delta(f)$. If $I$ denotes the image of the connecting map $\ker g\to\operatorname{coker}f$, it also gives
$$
w(gf)=w(g)+w(f)-2M(I).
$$

## The effect of one tensor factor

Let $Y$ be any packet and write $T(V)=V\otimes_{\mathbb Z}Y$ and $U(V)=\operatorname{Tor}_1^{\mathbb Z}(V,Y)$ for the descended functors, with output size equal to the product. If $V$ has rank zero and finite mass, the fixed-depth layer identities give
$$
M(T(V))=r(Y)M(V)+M(U(V)),\qquad
M(U(V))\le G_YM(V),
$$
where $G_Y$ is a uniform bound on the stage generator counts of $Y$ divided by its supplied size. Indeed, the normalized torsion layer of $Y$ at any fixed prime and depth is at most $G_Y$. The Tor layer multiplies this count by the corresponding layer of $V$; the tensor layer adds the free-rank contribution of $Y$. Thus $T(V),U(V)$ both have finite mass and rank zero without a finite-mass hypothesis on $Y$.

Now factor $f$ as an epimorphism $e$ followed by a monomorphism $m$. In the Tor–tensor sequence for $e$ with kernel $K$, let $D$ be the image of its connecting map into $T(K)$. Then
$$
\ker U(e)=U(K),\quad \operatorname{coker}U(e)=D,\quad
\ker T(e)=T(K)/D,\quad \operatorname{coker}T(e)=0.
$$
In the sequence for $m$ with cokernel $C$, let $D'$ be the cokernel of the injective map $U(m)$, embedded in $U(C)$. Then
$$
\ker T(m)=U(C)/D',\qquad \operatorname{coker}T(m)=T(C).
$$
These descriptions prove admissibility of all four maps. In the signed index, the masses of $D,D'$ cancel after subtracting the Tor contribution. Using the rank identity above yields
$$
\boxed{\delta(T(f))-\delta(U(f))=r(Y)\delta(f).}
$$

There is also an exact unsigned formula:
$$
w(T(f))+w(U(f))=M(T(K))+M(U(K))+M(T(C))+M(U(C)).
$$
The two terms for the epimorphism sum to $M(T(K))+M(U(K))$, and those for the monomorphism sum to $M(T(C))+M(U(C))$. No cancellation occurs in passing from these two stages to $f$: in the tensor composition the first map is an epimorphism, and in the Tor composition the second is a monomorphism. The connecting image in the composition formula for $w$ is therefore zero in each case.

## The two-map product rule

For admissible $f:X_0\to X_1$ and $g:Y_0\to Y_1$, write $r_X,r_Y$ for the respective common normalized ranks at their endpoints. Factor the maps in each bifunctor by changing one slot at a time. Composition of the index and the one-slot identity give
$$
\delta(f\otimes g)-\delta(\operatorname{Tor}_1(f,g))
=r_Y\delta(f)+r_X\delta(g).
$$
All indices here are at the specified packet sizes, with the two induced maps at product size. The proof also works at each prime before summing, since mass additivity holds prime by prime. These are equalities of absolutely summable prime-index profiles, not cancellations between different primes. This is a finite-place arithmetic law for the ordinary packet quotient, not an absolute-shtuka degree incorporating real metrics, original marks, or Frobenius.

## Why the correction matters

At one stage take $f:\mathbb Z\oplus\mathbb Z/p\to\mathbb Z\oplus\mathbb Z/p^2$, the identity on the free summand and zero on torsion. Take $Y=\mathbb Z\oplus\mathbb Z/p^2$. Both defects of $f$ are nonzero and $\delta(f)=\log p$. The induced tensor index is $2\log p$ and the induced Tor index is $\log p$. Repeating these choices in $n$ copies with sizes $n,n$ gives the same normalized values. Replacing the torsion of $Y_n$ by $(\mathbb Z/p^n)^n$ keeps this example from $n\ge2$ onward while making $M(Y)$ infinite.

The [exact replay](../../computations/check_packet_virtual_index.js) computes 3,294 cyclic prime-power maps by chain lifts and checks the unsigned identity as well as the signed correction. An independent check used actual subgroup inclusions and associated quotient maps. No Lean verification is claimed.

The [marked scalar-map comparison](marked-packet-index-bridge.md) identifies this index with the CP111-D finite charge on the actual coimage injections of independently generated factors. It preserves those arrows and their primitive image lattices, not the real-valued marked height.
