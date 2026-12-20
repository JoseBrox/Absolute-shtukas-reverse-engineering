# Genuine word paths do not select the held signed coefficient

**PORT35.** On the original 456-dimensional comparison, the held positive source \(x=e_{33}\) in slot \(0\) can be sent to the raw opposite receiver \(e_{41}\) in slot \(7\) by two actual integral paths with values \(+1\) and \(-1\). These paths use the original word components, the installed first and fourth companions, and the same-word copy between true opposite components. The paths are compositions of matrices, not paths in a graph of possible nonzero entries. The required \(W\) entry \(-1\) also has an actual directed path. More strongly, the entire receiver-preserving signed gauge of ENTRY33 is a linear combination of such fine word paths. Thus a prescription that allows only relative changes through these physical paths still leaves every integral value of the held coefficient.

## 1. The actual fine word algebra

Work on the paired raw rank-\(912\) module of [the primary comparison](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/891287a6027f34050f16f63efcb323681b961c0a), with symmetric perfect pairing \(\langle\ ,\ \rangle\) between the literal opposite slots. Write \(C^*\) for the true adjoint. A component means one of the original rank-four rooted word graphs or one original scalar tag, including its type, slot and copy. Its coordinate projection is \(P_C\), with \(P_C^*=P_{C^*}\). This is decomposition by the actual component stock, not by arbitrary chosen coordinates inside a graph.

For a five-vertex graph, put \(M=\mathbf Z^{\{0,1,2,4,8\}}\), \(\Lambda^+=\ker(\varepsilon:M\to\mathbf Z)\), \(\Lambda^-=M/\mathbf Z\mathbf1\). In addition to the natural same-word map
\[
 J_+(x)=[x],\qquad x\in\Lambda^+,
\]
there is a well-defined integral reverse map
\[
 J_-([y])=5y-\varepsilon(y)\mathbf1.
\]
Changing representatives cancels the added constant, so the output is independent of \(y\) and is in \(\Lambda^+\). In the PORT34 rooted bases these have matrices \(I+\mathbf1\mathbf1^t\) and \(5I-\mathbf1\mathbf1^t\), and their two composites are \(5I\). On a scalar tag both directions are the identity between its two opposite copies. Assembling both directions defines \(\mathcal J\) on the paired raw module. Both displayed matrices are symmetric in their perfectly paired bases, so \(\mathcal J^*=\mathcal J\). No inverse of \(J_+\) and no division by five is used.

Let
\[
 \mathcal A=\mathbf Z\langle P_C,\ q_1,\ q_4,\ \mathcal J\rangle
\]
be the unital operator algebra, using the literal installed \(q_4\), including its cross-slot release. It is closed under the true adjoint: \(q_j^*=1-q_j\), \(P_C^*=P_{C^*}\), \(\mathcal J^*=\mathcal J\). Every composition used below has a component projection at each leg; a graph leg keeps the entire rank-four vector. Membership in this fine word algebra is not a claim that each generator is itself a lawful second head. The final gauge is checked separately against all carried and marked maps.

## 2. Two real paths, not a support census

Use zero-based component numbers within each slot, with the original four graph components first on each of the ordinary slots. The held source is the scalar in component \((0,21)\). There are two prefixes
\[
\begin{array}{ll}
e_{33}^{[0]}\xrightarrow{\mathcal J}e_{33}^{[4]}
   \xrightarrow{P_{(4,6)}q_4}-e_{18}^{[4]},\\[2pt]
e_{33}^{[0]}\xrightarrow{P_{(0,20)}q_1}e_{32}^{[0]}
   \xrightarrow{\mathcal J}e_{32}^{[4]}
   \xrightarrow{P_{(4,6)}q_4}+e_{18}^{[4]} .
\end{array}
\]
The two prefixes have a common suffix, checked with its intermediate four-coordinate graph vectors by the replay, that sends \(-e_{18}^{[4]}\) to \(+e_{41}^{[7]}\). As a result the two complete paths send the same oriented source to opposite primitive receivers. They differ over \(\mathbf Z\), modulo every odd prime, and modulo \(2^h\) when \(h\ge2\). Modulo \(2\) both are the same nonzero read. These statements use the actual maps and hold even at the exceptional prime five.

The other check starts at original \(e_{26}^{[0]}\) and ends at \(e_{21}^{[0]}\). A path of length eight gives \(-1\), exactly the required named \(W\) coefficient. Inserting a genuine four-leg loop on the source gives another path with \(+1\); the replay compares their finite vectors. Thus calibrating a path by the \(W\) result does not make all allowed path values equal, and no unsigned support or naïve path-independence rule defines the missing oriented coefficient. It is the solved comparison, not every generator or path, that is required to preserve that named \(W\) entry.

## 3. The receiver-safe gauge is built from the same words

For each component \(C\) compute the word-path image lattice \(L_C=P_C\mathcal A x\) in its own coordinate module. Start with \(x\) on its component. Whenever a vector \(v\) outside the current integral lattice on \(C\) is accepted, send it along each \(P_Dq_1P_C,\ P_Dq_4P_C,\ P_D\mathcal J P_C\). Use integer row Hermite reduction and test membership *over \(\mathbf Z\)* before accepting a new vector. Each accepted vector is a word-path sum. Conversely, after the queue is exhausted every basis vector is checked under all outgoing maps, so the terminal module is the least stable one. The work queue terminates by the ascending-chain condition on submodules of the fixed finite free raw module. The replay obtains 2,092 accepted vectors, on 384 components of total rank 528, using no original second head or even its natural predecessor as generators.

The positive scalar atoms used in the gauge are
\[
 A=\{e_{32}^{[0]},e_{33}^{[0]},e_{34}^{[0]},e_{35}^{[0]}\},\qquad
 B=\{e_{41}^{[s]},e_{43}^{[s]}:s=0,1,2,3,8,9\}.
\]
On each of these sixteen named scalar atoms the lattice is exactly \(\mathbf Z\), with unit pivot. This is genuinely integral, not just a rank statement: for 18 distinct graph components (indices \(0,1,2\) in each of slots \(0,1,2,3,8,9\)) the very same computation gives Smith \(1,1,1,5\). In those components the reachable lattice is proper modulo 5. The orbit also never reaches the separate graph component containing \(e_2^{[14]}\). One cannot infer a general primitive graph lift from reachability.

In particular for each \(b\in A\cup B\) there is \(R_b=P_bR_bP_x\in\mathcal A\) taking \(x\) to \(b\) primitively. The same holds for the opposite scalar atoms by composing with \(\mathcal J\). Since \(\mathcal A\) is adjoint-closed and \(\mathcal J\) exchanges opposite scalar atoms without a coefficient, the composition \(\mathcal J R_a^*\mathcal J\) takes \(a\) to \(x\) and vanishes on the other atoms. Composing with \(R_b\) gives the individual integral matrix unit from \(a\) to \(b\). This argument never uses primitivity on a rank-four graph component.

Apply this to [ENTRY33's receiver-safe gauge](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9fedb1d6c602bbbe3adfc9b375459bed7b3a1e3d/research/foundations-rebuild/a-held-signed-entry-as-a-free-integral-parameter.md). In raw pairing notation its output direction is
\[
 H(v)=\langle v,Y_A\rangle Y_B-\langle v,Y_B\rangle Y_A,
 \qquad
 Y_A=\sum_{a\in A}a^*,
 \qquad
 Y_B=-\sum_{s}d_s(e_{41}^{[s^*]}+e_{43}^{[s^*]}),
\]
where \(s=0,1,2,3,8,9\) and \(d=(-16522,-69007,106029,-1,34708,-24782)\). These are the exact paired eigenbasis duals and the exact six-coefficient receiver relation, not inferred from the held receiver. All 96 nonzero entries of \(H\) are the checked scalar matrix units just constructed, in opposite signed pairs; consequently \(H\in\mathcal A\).

The ENTRY33 calculation preserves the literal image, the original companions, all 90 \(U\), 162 \(W\) and 40 \(I\) rows, the forward receiver and its signed mate. It proves an integral determinant-one family \(F_t\) whose raw differences are \(tH\); the two held reads are \((t,-t)\). The combined replay rechecks the full 1,455,552 carry comparisons on the difference, zero receiver movement and the preserved \(-1\) at the named \(W\) control. In particular every \(F_t-F_0\) is in this same physical word algebra. Membership of the whole baseline \(F_0\) in \(\mathcal A\) is not tested. The result is a relative construction statement on the actual held orientation, with all prescribed comparisons kept fixed.

**Remaining condition.** Fine word incidence is compatible with every value of this held coefficient even after requiring actual directed integral compositions for all allowed *relative* moves. A genuine comparison law that evaluates a single primitive oriented cross relation transverse to \(H\) would select the coefficient. Route existence, the list of available paths, matching the named \(W\) value, and preservation of the old rows do not supply that relation. No statement about all possible richer geometry or arbitrary non-diagonal automorphisms is made.

## Replay

Run Node with the pinned scripts from [UW32](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9a76bca00bf1fc7513f5e8ee7e490006047140d8/research/foundations-rebuild/rebuild-joint-uw32.js) and [ENTRY33](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9fedb1d6c602bbbe3adfc9b375459bed7b3a1e3d/research/foundations-rebuild/held-out-signed-entry33.js), followed by their same five pinned original inputs. The CLI verifies the seven input blob IDs. It does not execute the original repaired native second-head witness.

```sh
node fine-incidence-law35.js \
  rebuild-joint-uw32.js held-out-signed-entry33.js \
  sixteen-letter-compatible-outgoing-comparison.js \
  sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js \
  sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js \
  sixteen-letter-eight-donor-small-integral-isomorphism.json \
  sixteen-letter-fixed-W-scalar-obstruction.js
```

The five original inputs are at [891287a](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/891287a6027f34050f16f63efcb323681b961c0a) under `research/intrinsic-comparison/`. The printed path lengths and readings are `(22,+1)`, `(23,-1)`, `(8,-1)` and `(12,+1)`. The complete run gives 96 changed raw entries, `W=(-1,-1)`, held start `(0,0)`, held slope `(1,-1)`, and receiver movement `(0,0)`.
