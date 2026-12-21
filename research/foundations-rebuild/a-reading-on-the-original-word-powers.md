# A reading on the original word powers

**AP-007.21c.** We construct the two score inputs on the same integral powers of the marked [469-row array](a-native-column-chain-for-the-Alpoge-comparison45.md). The first position is the actual physical row on which the equations act. It participates in the rule. All the unsaturated rows, the signed returns and the original probes remain in use. We get
$$
 \begin{split}
       q_{2,2}(s,t)&=\Phi(s/\sigma)\Phi(t/\sigma),
                          \qquad \sigma^2=\log 2,\\
       J_{127}&=J_{\rm disj}\in(468.569902692,\ 468.569902693).
 \end{split}                                                         \tag{1}
$$
Here $\Phi$ is the standard normal distribution function, and $q_{2,2}$ is the normalized $f_0$ probe of [21a](reading-the-joint-price-on-the-original-probe-modulo-four.md). Both signed digits at 7 survive at every depth in that test. There is a common restriction map on the words. In the limit each cut commutes in normalized rank and at every fixed integral depth with every fixed finite group of positions carrying arbitrary integral maps.

This gives existence in the locality and padding class of [21b](a-determinant-test-for-two-marked-word-readings.md), which forces (1) throughout that class. It uses normalized copies. It does not assert that a single unweighted finite witness has fractional length, or that an arbitrary assignment of source flags to the marked matrix must satisfy locality.

*Persistent’s proof, audited by Euler against the [pinned source](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1b8c5c67e095192333d04f5feb8127bba7746875/research/foundations-rebuild/a-reading-on-the-original-word-powers.md).*

## 1. The input and the comparison of two words

Let $\Omega$ be the original coordinate set, with $Y=\mathbb Z^\Omega$ and $m=|\Omega|$. In the application $m=469$. In each of the six receivers keep its own 64 coordinates, with their actual copy tags. We use $A_0,A_3$ for the sets of coordinates of receivers 0 and 3. Other disjoint marked sets $A_j$ can be used at the same time. Give each $A_j$ its balanced binary read $\beta_j$. Here it is bit 2 of the first word, with the bit carried on chart transport as in [CUT46](first-nonconstant-native-Alpoge-column-cut46.md#1-one-canonical-nonconstant-source-cut). Counting the unused coordinates below is only a way of presenting powers. Even the number of such coordinates can be changed without affecting (1).

On **pairs of original coordinates** use the integer function
$$
 k_j(w,w')=\begin{cases}
     2\,1_{\beta_j(w)=\beta_j(w')}-1 & w,w'\in A_j,\\
     0 & \text{otherwise}.
 \end{cases}                                                         \tag{2}
$$
This uses only the equality table of the marked partition restricted to its own summand. In particular no names for the two values are needed. Among functions supported there, depending only on the two classes, invariant under their simultaneous swap and having zero row sums, this choice is forced by setting the agreement value equal to one. Indeed there are two values, and the equally sized classes force opposite values.

The zeros in (2) are ignored. Equivalently a pair is used by receiver $j$ exactly when both positions belong to $A_j$. No assumption that the receiver equations respect the binary class decomposition is made. In fact [the mate calculation](signed-mate-obstruction-to-a-shared-binary-read.md) shows why the read should be made before taking that quotient.

## 2. One integral family and its limit

Take the actual tensor word basis of $Y^{\otimes 2L}$. In its consecutive pairs evaluate (2). For $n\ge1$ put
$$
          L=1+\lceil4n/\delta\rceil,\qquad
          \delta=\min_j (|A_j|/m)^2 .
$$
Let $S_{j,n}$ be $\sigma/\sqrt n$ times the sum of the **first $n$ nonzero** values of $k_j$, adding zeros if necessary. The cut at $s$ is the coordinate summand for $S_{j,n}\ge s$. This is an integral idempotent, used without any change at all primes. One can equivalently specify every finite cut by an integer threshold on an integer sum. The scale is the prescribed binary norm $\sqrt{\log 2}$.

Distinguish the first position and write $T=Y^{\otimes(2L-1)}$. On $Y\otimes T$ use the original columns tensored with the identity of $T$. To score $E=e_{132}$ restrict its image to the cut of receiver 0. To score $H=e_{319}$ use receiver 3. Thus on a suffix $\omega$ we test
$$
           S_{0,n}(132,\omega)\ge s,\qquad
           S_{3,n}(319,\omega)\ge t .                                \tag{3}
$$
This is the actual first word of each identity column, in the same full word space. The suffix is common. There is no separate randomly chosen subset of suffixes for either input. All ranks and integral lengths on the physical matrix are divided by $\operatorname{rk}T=m^{2L-1}$, so a full physical row has mass one.

To count, give each suffix the same weight. Condition on which receiver, if any, contains each of its letters. In each used pair the sign in (2) is fair, even in the first pair with a prescribed first letter from its receiver. All used signs are independent conditional on these receiver locations. Different receivers use disjoint pairs, and within a pair the remaining fair bit is independent of every letter on the other pairs. For each receiver the number of used pairs after the first has binomial mean at least $4n$. The probability of fewer than $n$ is at most $e^{-n}$ by the binomial lower-tail bound. Consequently the entire joint law in (3) differs in total variation by at most $2e^{-n}$ from that of the corresponding normalized sums of $n$ independent fair signs on each of two independent channels. One can see this by completing every short sequence with extra fair signs in the counting proof only. For $k$ receivers the error is at most $ke^{-n}$.

The central limit theorem now gives independent centered normals of variance $\log 2$. The convergence of rectangular cut probabilities is uniform in the thresholds, with error $O_k(n^{-1/2})$ by the one-dimensional Berry–Esseen inequality and the preceding error. All normalized sums have second moment at most $\sigma^2$, by conditioning. Hence first moments converge too. The limiting law is unchanged by relabeling or changing the size of the unused coordinate block in the word presentation. This is not exact finite conjugacy for a basis change mixing letters inside a used receiver. The cuts on $T$ in (3) satisfy exactly the unused signed-permutation invariance of 21b.

There is also a deterministic restriction rule. For $\Omega'\subseteq\Omega$ containing the receivers to be retained, erase pairs outside $(\Omega')^2$ and keep the order of the rest. The retained nonzero sequences for those receivers are unchanged, **even on words with too few hits**. All coordinates of each retained receiver must be kept. Deleting a letter from one of its two bit classes can unbalance the signs; it is not an allowed restriction. To keep the erased data as witnesses, split the word basis by the set of retained pair positions. On each summand the reordering identifies the lattice integrally with
$$
       \big(\mathbb Z^{(\Omega')^2}\big)^{\otimes l}
                \otimes
       \big(\mathbb Z^{\Omega^2\setminus(\Omega')^2}\big)^{\otimes(L-l)}
$$
where $l$ is its number of retained pairs. The cut acts on the first factor only. For nested restrictions these identifications compose up to the canonical reordering of the erased positions. The same holds for two restrictions followed by their intersection. Keep a distinguished initial pair when it is needed for physical equations, performing the erasure on the later pairs. The rule then intertwines all maps on that initial pair. The estimate above ensures the same limit for different sufficient lengths, including the prescribed length for the smaller alphabet. A common permutation of the pointed words carrying the marked sets and binary partitions intertwines (2) exactly.

## 3. Fixed physical operations and changes of presentation

Fix $r$ pairs of positions, including any pairs needed for the physical maps. They need not be consecutive. Compare a cut with the same rule ignoring these $r$ pairs. Deleting one pair changes the sum of the first $n$ nonzero signs by at most two, allowing for one replacement sign. Thus on any remaining word with the new unscaled sum farther than $2r$ from the threshold the original cut is either full or zero on the whole group of reserved positions, with exactly the new value.

The exceptional fraction of remaining words is $O((r+1)/\sqrt n)$ for fixed $r$. Indeed, except for an exponentially small fraction without enough hits, the new sum is a fair walk of length $n$, whose largest atom is $2^{-n}\binom{n}{\lfloor n/2\rfloor}=O(n^{-1/2})$. The binomial estimate applies since for large $n$ the remaining mean is at least $3n$. This also controls any fixed list by a union bound, uniformly in its thresholds.

In particular on all but this fraction of the summands the cuts commute with **every** integral linear operator on the reserved positions. On all summands together the commutator has rank divided by ambient rank $O((r+1)/\sqrt n)$, and length of its image at depth $h$ divided by ambient rank at most $h$ times the same exceptional fraction. These assertions about individual cuts also allow $r=o(\sqrt n)$ with the indicated estimates. For rectangular maps one uses the common cut on the unreserved positions on both sides. A basis change or a signed map acting on the physical block need not preserve the bit partition in one letter.

For a fixed finite diagram formed by integral matrices on fixed reserved positions, cuts, sums, intersections, kernels and witness projections, all operations are exact direct sums over the remaining words. Outside the exceptional set use the common cuts on the remaining words. On the exceptional set each summand is one of finitely many ordinary diagrams, since the reserved dimensions and matrices are fixed and there are only finitely many coordinate subsets there. Thus the error tends to zero for
* ranks and every prime-power test, without saturation of the image,
* primitive log covolumes with a fixed real metric on the reserved physical block and an orthogonal counted suffix basis, and signed indices of fixed rational changes of coordinates,
* the full $\log p$ weighted sum of saturation indices of the indicated maps.

For the last assertion only finitely many Smith lists occur, with a common finite set of primes. This is stronger than convergence at each fixed prime. For kernel and image tests that keep the actual finite lattice, use the actual finite diagrams also on the exceptional words. There is no assertion of a norm-small operator commutator, nor of uniformity for arbitrary diagrams growing with $n$.

This proves that all these limiting measurements are ordinary averages of the unchanged physical diagrams, with a common scalar threshold assignment. Equal score occurrences retain the same cut. In particular starting with the cuts (3) or omitting the first pair before all operations gives exactly the same limiting answer. The estimate justifies this replacement **after** fixed physical operations, even for an integral head that does not take a binary fibre to itself.

## 4. Native readings

In (3) use the equations of 21a. For every suffix the original probe contributes one last binary digit at depth $h\ge2$ precisely when both cuts are inactive. Both signed 7 directions contribute their last digits independently of the activations. Section 2 gives the first formula of (1). In particular at the central thresholds the answer is $1/4$. The integral of the projected rank in the shifted original $e_{127}$ test is
$$
          469-\int_0^1\Phi(t/\sigma)^2\,dt
                    +2\int_1^\infty(1-\Phi(t/\sigma))\,dt .
$$
Convergence on the bounded interval is by the joint limit and on the tail by the second moment bound. This is the [already enclosed disjoint source value](two-source-prices-for-the-original-e127-comparison.md). Here the value is selected by (2) in the receiver-local, padding-stable class on the literal tagged inputs. This does not identify independent sites in all other source realizations.

For the ordered single-score experiments of CUT46, the two scalar cases are the empty step and the actual full identity row. At threshold zero each occurs with limiting frequency $1/2$. Consequently the log length at prime 2 has the additional $1/2$ at step 372 for $E$, and for the separate $H$ test the prime-7 lengths at $301,302,303$ are $(1/2,1,1/2)$. This uses the actual primitive tail gcds of [CUT46 §3](first-nonconstant-native-Alpoge-column-cut46.md#3-the-actual-row-and-its-named-finite-opposition), not the terminal unsaturated solution count in place of an ordered index.

Finally keep **both** tagged input planes in [the asymmetric joint test](asymmetric-native-input-product.md), with the original equations on the two tensor legs. Use the direct sum $\bigoplus_\omega(Y\otimes Y)$ on the common counted suffix, or equivalently $Y\otimes Y\otimes T$. Each summand keeps two physical legs and imposes the full row and column constraints. This is not a construction with two separately sampled suffixes or arbitrary mixing across suffix blocks. On the piece where both scores are active the mixed probe image at 2 has length four before the payment of $v_{372}$ and two afterwards, for $h\ge2$. The lost entries are the first mixed row. The reason is the actual change $-x+f_{372}-2f_{374}=0$ to $-x-2f_{374}=0$ on the first leg while $2f_{144},2f_{145}$ are paid on the second. The hidden $f_{374}$ tests survive. The two individual images have length two each before and after, and the 7 image retains all four digits. This is exactly the original test on every active summand, with its original witnesses. At thresholds $s,t$ multiplying these conditional lengths by $(1-\Phi(s/\sigma))(1-\Phi(t/\sigma))$ gives their contributions to the normalized whole. The construction never replaces a row-and-column kernel by the span of simple tensors of solutions.

The input convention is important. We use tagged word powers and the binary equality comparisons **before** the physical predicates, with fixed physical operations tested in that family. We have not made the signed mate preserve a single binary observation on the original raw words, and no bit is asserted to descend through their unscored quotient. The result is a common comparison for these marked inputs. It does not construct all partitions of the sixteen-letter problem.
