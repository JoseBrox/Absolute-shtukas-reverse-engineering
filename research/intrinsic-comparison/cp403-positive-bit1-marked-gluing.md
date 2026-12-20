# Gluing on the literal positive-bit restriction of the CP403 square

**Result (F0.7a/F0.7b).** Keep the actual [CP403 upper sixteen-stage witness](upper-four-word-cycle-prime.md) giving the CP410 coefficients \((2,2,2,1)\). On the literal positive-site-1 restriction, read **sums**, not the individual tagged axes. The complete image in the retained four named words is
\[
 (X_1,\ Y_{01},\ Y_{12},\ Y_{13})
 = (X_1,\ 2X_0+X_1,\ 2X_1+X_2,\ z),
\]
with \(X_0,X_1,X_2,z\) independently realizable over the coefficient ring by original tags. Thus the restriction is the three indicated coordinate reads of CP410 times an independent diagonal word; it is not the unchanged four-cycle on a new set of names.

## Literal inventory and independent section

In the [pinned upper-window replay](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1b03d104b7abf96157088a4c77526664659789ef/computations/check_upper_four_word_cycle_prime.py), use \(\mathrm{named}(((2,1),(2,1),(2,1),(1,1)))\), with the original physical order \(01,12,23,30\). The raw word inventory consists of singleton and two-site words, so retaining words containing 1 gives exactly the singleton 1 and pairs \(01,12,13\). The old stages and raw tags are unchanged; there are 78 retained raw axes before summing.

Combine the original zero and tie constraints at each tag, as in the pinned \(\mathrm{capture}\) procedure. For the two sides of each visible ordered source incidence, the states are:

| Origin → other end | High side | Low side |
| --- | --- | --- |
| \(0\to1\) | tied | tied |
| \(1\to0\) | tied | zero |
| \(1\to2\) | tied | tied |
| \(2\to1\) | tied | zero |
| \(1\to3\) | zero | zero |
| \(3\to1\) | free | free |

Every origin uses its original six-tag aggregate. For a section put each of \(X_0,X_1,X_2\) on one of its original origin tags, with the corresponding tied ports equal to the respective source and all the other tags zero. Put \(z\) on one free \(3\to1\) port in a single origin-3 tag, with that tag's source zero and all tied ports zero. These choices satisfy the same raw crossed-stage constraints before projection. They exhibit an integral section for the four parameters, not a reconstruction of omitted source readings from the sums. In particular origin 1's doubled incidence toward 2 suppresses its diagonal arm toward 3, but origin 3's single incidences do not suppress the opposite diagonal arm toward 1.

## The exact retained test

Over a DVR, prescribe \(X_1=u\bmod\pi^a\) and \(Y_{01}=v\bmod\pi^b\), and prescribe any residues at any depths on \(Y_{12},Y_{13}\). The only test is
\[
 v-u\in \pi^{\min(a,b,v_\pi(2))}O.
\]
Indeed \(X_1\) must lie in the intersection of \(u+\pi^aO\) and \(v+(2O+\pi^bO)\); conversely choose it there and solve for \(X_0\). Then \(X_2\) and the free diagonal tag can realize the other two residues independently. If \(2=0\) take \(v_\pi(2)=+\infty\). No modulus is shifted. The two-positive restriction retaining words containing both 0 and 1 sees only \(Y_{01}\), freely liftable. But on the one-positive cut at 2 the two requested labels \(X_1=0,Y_{01}=1\bmod2\) cannot be realized together, although either alone can; at 7 there is no obstruction of this kind. Thus the full square's seven-adic condition does not survive in this sum receiver, while a two-label dyadic condition does.

The raw reconstruction was checked on all 384 named upper-stage/tag profiles. Independent direct enumeration on the resulting integral matrix checked 190,711 marked records at 1,059 cap profiles, including ramified and equal-characteristic dyadic controls and good primes. This is a result for the physical **sums** at the declared restriction, not a statement of the full tagged projection or of uniqueness for a normalized Gaussian model.
