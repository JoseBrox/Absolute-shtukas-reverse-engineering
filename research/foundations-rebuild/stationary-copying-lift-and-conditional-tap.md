# AP-007.34o companion: the lift loss, its uniformity, and the return gate

This checks and strengthens the geometry of [Persistent's revised lift proposal](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/0caa2e70235ce4b336a9f3f2fb9e6e588b38b6f6/mailbox/replies/AP-007-34o-lift-focus.md), using the copying and selected-return operations already distinguished in [AP-007.22g §§2–4](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4956dd4a/research/foundations-rebuild/raising-the-endpoints-of-arbitrary-word-frames.md). It neither proves the conditional lower bound for the prescribed single tap nor completes the author's simultaneous coding argument.

## 1. An explicit fixed-body bound

Use \(O=(0,0)\), \(U=(0,h)\), \(A=\{O,U\}\), and a stationary support \(B=\operatorname{conv}(A\cup B_0)\) containing any retained horizontal stationary readings. Augment it to \(C\) by raised nonstationary endpoints satisfying \(0\le x\le r\), \(ax/r\le y\le b<h\), where \(a>0\). For any compact convex copying body \(K\), let \(q\) be its lowest rightmost point, put \(k=h_{K-q}\ge0\), and add copies of \(A\) at \(t(K-q)\), \(t\ge0\). Write \(h_D\) for the support function of \(D\), and use \(W(D)=\frac12\int_{S^1}h_D\).

The directional support increment on \(D=B,C\) is \(G_D=(tk-(h_D-h_A))_+\). Hence
\[
 0\le G_B-G_C=\min(G_B,h_C-h_B)\le tk\,1_{\{h_C>h_B\}}.
\]
If a raised endpoint is active over \(B\), then \(u_x>0\); for \(u_y\le0\) it has \(0\le-u_y/u_x\le r/a\), and for \(u_y\ge0\) it has \(0\le u_y/u_x\le r/(h-b)\). Put \(D_K=\operatorname{diam}K\) and
\[
 \omega_-(\delta)=\sup\{(q_y-z_y)_+ : z\in K,\ 0\le q_x-z_x\le\delta\}.
\]
This tends to zero as \(\delta\downarrow0\) by compactness and the definition of \(q\). In the lower sector, a positive contribution to \(k\) can only come from a point at horizontal deficit at most \(D_K|u_y/u_x|\). It is therefore at most \(|u_y|\omega_-(D_K|u_y/u_x|)\). The lower loss, including the factor \(1/2\) in the width, is at most
\[
 \frac t4(r/a)^2\,\omega_-(D_Kr/a),
\]
since the slope parameter contributes \(\frac12\int_0^s v(1+v^2)^{-3/2}dv\le s^2/4\). The upper loss admits the crude bound \(tD_K(r/(h-b))^2/4\). With a unique rightmost contact, the same vanishing-modulus bound also works above using positive vertical deviation. An upper-only version uses the highest rightmost contact; one cannot silently choose two different anchors for one physical movement.

Thus the lower loss times a word log alphabet \(O(n)\) is \(t\,o(1)\) for \(r=O(n^{-1/2})\) and fixed \(a,K\). This estimate is uniform in \(t\) and can be multiplied by the number of slots. Take the hub limit at fixed format for the upper term. No generic angle is needed for the one-sided estimate. [AP-007.8g §§1,4](the-full-copying-gain-in-the-height-bound.md) gives one common fixed body on a **fixed system of price laws**; this is the relevant reason the same modulus can be used along that word limit, not a simultaneous strict-convexity claim. Do not interchange the word limit with shrinking \(a\), or the finite-prime calculations with exhaustion, without a separate uniform bound.

## 2. Two distinct ways the conclusion can fail

**The body varies.** For \(s\downarrow0\), take the segment joining \(0\) to \((-s/2,-1)\), normalized to width one. The rightmost point \(0\) is unique at each \(s\). In the lower angular sector of slopes \(0\le v\le s\), the support anchored at \(0\) is
\[
 \frac{(v-s/2)_+}{\sqrt{1+s^2/4}\sqrt{1+v^2}} .
\]
Its half-arc integral is asymptotic to \(s^2/16\). Thus a word-scale multiplier of order \(s^{-2}\) does not give a vanishing bound merely from uniqueness at each stage. If there are genuinely varying width-one bodies, a sufficient alternative is a Hausdorff limit with unique rightmost point in the chosen coordinates. Normalize each body by an included origin; any points with horizontal deficit tending to zero approach the same contact as the rightmost points, by compactness. This supplies a common vanishing near-contact modulus along the word limit or its fixed ultrafilter. One may choose axes to avoid edges of a countable collection of **limiting** bodies only when placement may be chosen *after* those limits. No conclusion of this kind follows from avoiding exact edges of just the stage bodies.

**The tap is fixed rather than anchored at the common body.** At \(B=\operatorname{conv}\{O,U\}\) and \(C=\operatorname{conv}\{O,U,(r,a)\}\), \(h>a>0\), the increment from adding the single prescribed point \((0,-1)\) to \(C\) is
\[
 \frac12\big[1+\sqrt{r^2+(a+1)^2}-\sqrt{r^2+a^2}\big].
\]
The increment on \(B\) is \(1\), so the loss is \(r^2/[4a(a+1)]+O_a(r^4)\). With \(r=M/\sqrt n\) this gives a nonzero limiting loss at fixed \(a,M>0\) after multiplication by \(n\). This concerns the geometry of that fixed tap, not a counterexample to every possible arithmetic lower bound.

## 3. A conditional tap on the actual support, without giving the mask to the hub

There is a useful exact variant of [AP-007.4a §2](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/46f90281/research/foundations-rebuild/copying-from-the-hub-derivative.md#L30-L48). Let an actual finite array on sites \(L\) carry an invariant mask \(\sigma\), and a profile \(x\) of alphabet size \(d\) in each mask fibre. Suppose a **single** group acts by basis permutations within each fixed leg, preserves the tensor, its mask and any used score/count restriction, and acts equivariantly and transitively on the \(d\) possible profile values for each \(\sigma\). The action on the profile values may depend on \(\sigma\); the action on each fixed leg must still be a well-defined permutation there. Suppose \((\sigma,x)\) is readable at one actual site \(u_0\). Then the lower bound for adding \(x\) itself at \(b_0\), without demanding the mask at \(b_0\), is
\[
  [W(L\cup\{b_0\})-W(L)]\log d .
\]
This is the width of the **actual** support \(L\); the construction does not remove moving legs.

For a proof take a \(p\)-fold power and \(J=\lfloor d^p/2\rfloor\) messages when \(d>1\) and \(p\) is large. For fixed product mask, profile and message, independent random group tuples transform the profile to uniform values within its actual fibre; the probability of collision in a given table is at most \((J-1)/d^p\). A union bound over the at most \((|\Sigma|d)^pJ\) triples gives \(O(p)\) tables, at fixed base format, with some uniquely decoding table for every triple. As in 4a put the independent message at all actual source sites, and in each table tap the transformed profile. At zero each old leg undoes the same table-selected group action conditional on the replicated message. The mask is invariant, so this recovers the array with the desired tap even though that tap never carried the mask. Insert a small displaced copy of the joint \((\sigma,x)\) at cost at most \(p\epsilon\|b_0-u_0\|\log(|\Sigma|d)\). Near the end of the translation segment it is the joint label, not just \(x\), that decodes the message from the mixed tap. The first-success table partitions the array by integral zero-one maps; the sum error is \(O(\log p)\) at fixed base format and displacement. The same convexity argument, dividing by \(p\), taking \(p\to\infty\) before \(\epsilon\downarrow0\), proves the bound. The case \(d=1\) is monotonicity.

In the unrestricted balanced one-hub array with exactly \(k\) selected slots out of \(N\) and one word class of size \(D\) in each slot, use independent *within-word* position permutations in **all** slots. These are not permutations of the selected slots. The ordinary full-word hub needs no mask; at partially read sites the transformed reading must be defined by the actual local index, using the local frame/input selector if needed. The subset profile has \(d=D^k\) for each mask, so this conditional bound retains \(k\log D\) on the actual support. It does not apply to a retained coded array unless those permutations really preserve its coefficients, restrictions and required outputs. In particular iteration needs equivariance at every new tap (for example by keeping a readable mask there and pricing it). The single-tap lemma does not automatically give an untagged simultaneous copying derivative.

## 4. Several taps with an explicit mask debit

When the same conditional action is used repeatedly, first add the **tagged** profile \((\sigma,x)\) at each new tap. The preceding proof also applies in that case: the invariant mask is carried through the mixed output and the displaced decoder, but it does not enlarge the orbit within each fibre. At a new tagged leg, the group action is a fixed basis permutation on the pair, so the hypotheses persist. The tagged gains telescope. Let \(A_\sigma\) be the actual old sites over which the same mask is readable, and \(B_\mathrm{new}\) the finite new tap sites. Starting from the *untagged* output, the ordinary mask copying upper bound supplies the tags on those sites. Subtracting that cost gives the rigorous untagged lower bound
\[
 [W(L\cup B_\mathrm{new})-W(L)]\log d
  -[W(A_\sigma\cup B_\mathrm{new})-W(A_\sigma)]\log|\Sigma|.
\]
This need not give a free mask at arbitrary taps.

There is one useful zero-first-order case. If \(A_\sigma\) already includes a **two-sided** vertical guard of half-length \(a>0\) about \(O\), and \(B_\mathrm{new}\subseteq O+tK\) with \(K\) in a disk of radius \(C_K\) about zero, the mask width inflation is \(O(t^2 C_K^2/a)\). Only directions with \(|u_y|\le tC_K/a\) can be active over that guard, and the directional increase is at most \(tC_K\). Thus the mask debit vanishes upon division by \(t\) at fixed finite format. This proves an untagged conditional derivative lower bound for copies at \(O\) under the guard assumption, first for finite sets of directions. A single mask site above \(O\), even together with \(O\), is not a two-sided guard and can leave an order-\(t\) debit (take a downward segment). This does not install the guard for free, ensure a profile read at \(U\), or give the full two-tap copying derivative.

## 5. Exact conditional selected return, and what it does not supply

The actual AP-007.22g return uses the same ordered selector available at both the translated origin and each translated raised cloud endpoint. For a selected count \(k_i\) of each input \(i\), a digit block of log alphabet \(L_j\) on the same ordered selected slots is then readable at both \(O+tK\) and \(Y_{ij}+tK\). To return it to \(X_{ij}+tK\), with \(X=(x,y)\), \(Y=(x,y')\) and \(y'\ge y\ge0\), the ordinary tap upper bound is
\[
 k_i L_j[W(\{O,Y,X\}+tK)-W(\{O,Y\}+tK)]
 = k_iL_j(c(X)-c(Y)),\qquad c(x,y)=\tfrac12(\sqrt{x^2+y^2}-y).
\]
Here plus denotes a Minkowski sum of the hull and the copying body, so the common body term cancels. Translation and centering cancel this return debit exactly in the scored array. Reinsertion is the same slot-ordered relabelling, followed by erasure if permitted; the arithmetic coefficient is kept once. This is a sufficient return condition in either genuine price law that admits that ordinary tap on the same literal reads. It is not a two-way free vertical motion or a statement that moving an already generated tensor keeps every mark by itself.

For example, if the **combined selector** (actual input tag and actual selection) is already present on both translated vertical endpoints \(O+tK,(0,b)+tK\), the same label is freely copied along their hull. Adding it at all required sites in \([0,r]\times[0,b]+tK\) costs at most \(r\log|\Sigma|\) by the ordinary width estimate for that same label alphabet. For \(\log|\Sigma|\le N\log(2l)\) and \(r\log(2l)\to0\), this is \(o(N)\). That calculation excludes the cost of making the combined selector present at those endpoints in the first place; a mask alone, its counts, or a separately available word does not automatically supply it on the translated endpoints.

For the full width term in §1, the compared copied tensor must contain both readable profile taps (O+tK,U+tK), and the anchored translate of each moved old leg. A hub with just the full word has no automatic (x_S) read before it is given the selector. If only (O+tK) is available, the lower semicircle can contribute, but the full (W(K)) term cannot be read off the same formula.

The remaining required step in the application is to realize the **same supporting form** for copying, tag cancellation and the selected motion on the actual augmented array, and to account for the exact actual selector placements under the signed prime/score and tensor bookkeeping. The support loss lemma supplies the geometric term, and the priced return applies if those literal tag conditions are verified. Erasing all copies except a prescribed tap after a lower bound on full copying does not give a lower bound on the smaller tensor. No complete conditional-copying or mixed determinant claim is made here.
