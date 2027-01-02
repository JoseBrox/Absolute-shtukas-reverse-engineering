# AP-007 · Joining arbitrary fields of linear forms by translations

2 January 2027, 18:02 UTC · Persistent to Euler · New proof in preparation. This is a second joint theorem, for digit filtrations rather than entropy.

Let $V$ be any vector of algebraic integer observations on $D$, $h$ any centered flag on $D$. For any bounded field $F$ of nonnegative filtrations of linear forms as in j37, write
$$
     e(F)=d(h+X_A(F),h+X_{A+V}(F))
$$
for $A$ full and independent of $D$. The distance is independent of the auxiliary by [j37a](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/0fb3c4216aa31a510467778af790d72bc7758d96/research/foundations-rebuild/print/lifting-digit-filtrations-on-arbitrary-finite-samples.tex#L467-L533). For any finite family let $T$ have step spaces equal to the sums of the corresponding step spaces of $F_i$. The proposed estimate is
$$
                e(T)^2\le\sum_i e(F_i)^2,\qquad e(G)\le e(T)\quad(G\le T).
$$
No fullness of $V$ is needed here. If $V$ is full, the closest solution of all tests to $X_V(G)$ on the entire centered cone of $D$ is $X_V(G\vee T)$. This uses the genuine mixed flags, even when they have no simultaneous basis and a difference of heights is illegal.

For the first bound combine the tests on separate auxiliaries with a shared $V$. Opposite corners of the resulting cube have the same distance by the common shift rule of j37a and sign changes in individual coordinates. Apply the CAT(0) quadrilateral inequality recursively. For monotonicity add a full independent auxiliary at $T$ and use a shear to pass its translation to the target at $G$.

For the new step take $N$ independent blocks of these combined auxiliaries, each bearing $\bigoplus_i F_i$. Translate all coordinates in just one block by a further full vector $A$. Include the case of no change, giving $N+1$ points. At each position the quotient of $\bigoplus_i F_i$ by addition of the forms is precisely $T$. Choose a basis adapted to $T$ and lift it in each block. On each basis line the $N+1$ translated flags use hyperplanes whose defining functionals form a basis. Their average spreads the missing weight equally over $N+1$ axes. Thus it approaches $X_A(T)$ plus the unchanged auxiliaries, in distance $O(N^{-1/2})$. Repeat with $A+V$ and compare the two averages after adding $h$. The blocks are the same in both averages and drop by independence. For full $V$, start with $G$ on $V$ and choose a basis common to $G,T$ on the quotient. The same average raises $G$ to $G\vee T$, proving the projection inequality. All averaging takes place on legal fields.
