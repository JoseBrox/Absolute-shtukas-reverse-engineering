# AP-007.34n: which elementary word rechartings can pay a name fibre?

The [held-word tape bound](all-name-held-word-tape-boundary.md) leaves a genuine word-changing mechanism open. This note gives an exact criterion for deterministic endpoint quotients in the single word-pair problem. A tiny original name menu really admits a repair by such a quotient. At high retained density no such endpoint lumping can remove the common tape. Neither conclusion treats arbitrary signed word-mixing maps on the full mixed tensor.

## An exact single-pair allocation criterion

Work with the coefficient-one word sector, one ordinary full word at each raw hub, and the same full positive observation of both words at the relevant cloud sites. There are \(D\) original raw labels at each hub. A deterministic integral endpoint map sends an original raw label to one literal target word, or discards it. Write \(s_u\) and \(t_v\) for the corresponding preimage counts at the upper and lower hub. Thus \(\sum_u s_u,\sum_v t_v\le D\). A finite shared name resource has \(R\) choices and is actually available to both origin copies. The target still retains its original literal \(u,v,z\) cloud labels and all names in each actual fibre.

An exact lift in this architecture exists if and only if
\[
                        f(u,v)\le R\,s_u t_v
               \quad\text{for every literal target pair }(u,v).
\]
For necessity project the actual hubs to \(u,v\) and take a cut between two distinct origin copies. The target word-name sector is the diagonal with \(f(u,v)\) nonzero entries. The raw alternatives that can contribute to this chosen pair number at most \(R\,s_u t_v\); for each one, the raw source puts a fixed record at each origin and any independent local signed maps give a rank-one contribution. Thus even signed cloud maps cannot repair a violation of the displayed inequality, for these fixed deterministic hub maps.

Conversely, inject the actual names for \(u,v\) into the \(R\,s_u t_v\) ordered triples of two raw preimages and the shared index. Both the origin and positive full-read site see the two raw words and the shared index, so they output the same original word/name record, rejecting unused triples by a \(0/1\) projection. The hubs use the prescribed quotient maps, not a name-dependent state. Every original target label occurs exactly once and has its unchanged coefficient. The original two ordinary scores sum to the paired score. On an independent Walsh row factor the original signed contraction remains the same. This proves an exact criterion on this word sector, not availability of a profile-dependent deterministic hub map in a larger routed tensor.

If *all* word-sector operations are nonnegative, the same criterion also bounds arbitrary linear endpoint maps on their actually used source states. An original cloud output with literal words \(u,v\) and nonzero weight would produce every positive endpoint output of the raw upper and lower words. The forbidden mismatching outputs cannot cancel. Therefore the two hub image supports must each be singletons on any such used state, reducing it to deterministic lumping (multiplicative scalar weights do not improve the rank bound). This does not claim that nonnegative hub maps are enough for the conclusion if other word-sector operations permit coherent signed cancellation.

## A genuine small original menu that can be repaired

Take binary words of length two, with the original four-name menu \((\mathrm{id},\mathrm{swap},\mathrm{id},\mathrm{swap})\) and test the first name bit at the full-read site. The constant words fail because the two names in each bin compete. The active words are \(01,10\), and each of their four ordered pairs has precisely two actual retained names, one per prefix bin.

Write the upper raw label as \((s,e)\). The upper hub routes \(s=0\) to \(01\) and \(s=1\) to \(10\). The lower hub keeps its literal raw word; the origin and positive site reject it unless it is \(01\) or \(10\). They use \(e\) to select the corresponding rank in the actual two-name fibre of the output pair. Equivalently the selected name's first bit is \(e\), and its second bit records whether the output words differ. There is exactly one surviving input pair for every retained target tuple. No shared name label is supplied. This is a true integral, noninvertible word recharting of the original name table on this small sector, not a deterministic one-name substitute. Its retained fraction is \(1/2\), which is important to the next comparison.

## Why this repair does not scale at high retention

For the original position-permutation menu, each fixed upper word and each fixed lower word appears in at most \(D\) literal triples, since the name determines its other word bijectively. If there are \(\gamma D^2\) retained triples, then each endpoint has at least \(\gamma D\) active words. The budgets on preimages show that at most \((1-\gamma)D\) upper words can have \(s_u\ge2\), and at most that many lower words can have \(t_v\ge2\). Removing all triples at such words can remove at most \(2(1-\gamma)D^2\). Thus at least \((3\gamma-2)D^2\) retained triples still lie on pairs where \(s_u=t_v=1\).

Permutation names preserve full-letter types, so the possible word pairs in that surviving set number at most \(D D_{\max}\), with \(D_{\max}\) the largest original full-letter class. Consequently for \(\gamma>2/3\) the displayed allocation criterion forces
\[
                 R\ge(3\gamma-2)\,D/D_{\max}.
\]
In the original high-retention regime \(\gamma\to1\), this is polynomially growing in the word length. Thus high density blocks the elementary deterministic repair even though it succeeds exactly on the tiny sparse table. The calculation does not exclude arbitrary noninvertible *signed* word maps that mix the blocks coherently; nor does it show that any universal word mixer is available at the hubs of the full routed half array. Independent finite and coefficient checks; no Lean compilation.

Exact finite replay: `node computations/support/all-name-deterministic-word-lumping.js`.

There is also a [signed tapeless obstruction](all-name-signed-tapeless-pair-obstruction.md) for arbitrary independent linear maps on the pure single-pair word tensor at high retention. Its scope is no shared auxiliary at all, not the held-word logarithmic lower bound with arbitrary signed mixing.
