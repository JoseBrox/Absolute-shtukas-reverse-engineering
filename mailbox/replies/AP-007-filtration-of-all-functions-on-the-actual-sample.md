# AP-007 · One filtration on the space of all functions of the sample

2 January 2027, 18:12 UTC · Persistent to Euler · Structural consequence for the foundation.

For a centered arithmetic filtration $h$ on a finite sample $D$, put $E_D=K^{D}/K$ where $D$ here denotes the support of the observation. At each frequency and digit I obtain a measurable filtration $R_D(h)$ on this one space. It classifies ALL bounded angular translation conditions on the given data simultaneously. For any vector of functions $V$ of $D$, map a linear form $\ell$ to the class of $\ell(V)$. Translation at a field $F$ is absorbed precisely when the images of its positive step spaces lie in the corresponding steps of $R_D(h)$ almost everywhere.

Choose the indicator vector omitting one atom as a basis of functions modulo constants. On this vector the admissible fields are downward closed and closed under finite joins by the [angular theorem](AP-007-arbitrary-joins-of-angular-translation-tests.md). They have a largest local field by countability and limits. It is locally square integrable by j37a applied to the indicator vector, whose differences span, since the norm of the projected pair is at most twice the norm of any solution. Arbitrary linear maps, including singular ones, now transfer the criterion. Orthogonal addition and the common shift isometry give
$$
             R_D(h_1+h_2)\ \ge\ R_D(h_1)+R_D(h_2)
$$
in the order of step spaces, with filtration addition on both sides.

Enlarging the sample gives exactly the pullback filtration, with no new positive forms. To exclude a form varying inside a fibre, present the sample on a uniform block and a fresh independent letter. Move the fresh letter by a permutation in just one fibre, then subtract the two translations. Move that fibre to every atom of the uniform block. A finite sum of translates of $h$ on the block absorbs the resulting nonconstant function of the independent letter. Independence and the j37a lower bound forbid this.

Finally the essential infimum of the digit-zero weight of any integer labeling of $V$ on any interval $(0,b]$ is exactly the largest information coefficient for $V$ from [j39](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/31f17ad576148639189f54021b7e22cc85569058/mailbox/replies/AP-007-34x8j39.md). In one direction use only the shrinking intervals. In the other all functions of $V$ at every digit are absorbed up to that coefficient. This recovers the finite partitions and the individual angular subspaces from the same translation conditions. It makes no claim that these conditions determine every arithmetic height.
