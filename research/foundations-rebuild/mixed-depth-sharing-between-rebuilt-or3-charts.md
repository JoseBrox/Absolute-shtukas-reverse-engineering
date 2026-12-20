# Literal OR3 receiver sharing between rebuilt charts at several depths

This uses the actual pole-fixed MOVE33/CYCLE35 relative comparison, with the old 85-reader/core boundary fixed and the **short K32 weights**. It does not substitute the packed repair matrix for the newly built comparisons. The public MOVE33 source is [ea504ff88be197241f0ff6deef9b06f35fbe53ea](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ea504ff88be197241f0ff6deef9b06f35fbe53ea/research/foundations-rebuild/a-moved-labelled-overlap-of-the-or3-k-receiver-charts.md), note blob e5bb02828a574c6a207e423ce9ea4a1526c49b40 and replay blob adb1755089e80e1f6b94dc9f41bd9ce1a3a39871. [CYCLE35 replay](rebuild-labelled-three-chart-cycle35.js), \(\mathrm{SHA256}=\) 60c5b3d4e2208733bd09cee0f7dc9a852e490df9e882751656bdaf8bfd9287c8 independently rebuilds all three endpoints. Both use the native reference c0f393b98f966e9a48aa042d21852684ad008264, checker blob 984bad3db25c0fa9158bcd861f72a9f73ff74a09. The separate primary 891287a carrier, and a pole-moving chart, are not inputs.

The three OR3 frames are \(F_0=(8,9,2,4)\), \(F_1=(8,10,1,4)\), \(F_2=(8,9,4,2)\). The actual relative word arrow between endpoints sends each local words' physical form in the source frame to that of the same word in the target frame. On two raw horizontal words it is the product permutation, preserving evaluation with the true opposite signed mate. Sharing below means equality of these **literal positive raw reader vectors** under that word map, not equality of chosen numerical return bases.

## 1. Independent endpoint calibration

At each endpoint, build the natural OR3 and K structures again from the physical labels. At OR3 take the opposite unsaturated closure of \(A_3^-q_2^-+U^-+W^-\) under \(1,q_1^-,q_4^-,q_1^-q_4^-\), and form the literal raw reader equations. The separately calculated Smith lists are \(1^{46},2,2\). The raw finite reader consists of its primitive free integral kernel, of rank 16, plus at \(p=2\) the two normalized top-bit testers \(2^{h-1}z_i\). Independently derive each \(z_i\) and its probe \(v_i\) from the physical words; their pairing is \(-I_2\), and each detector annihilates the actual old and newly installed return ports. The free readers annihilate both probes.

Assemble the actual 181 signed return in each chart using its newly solved \(A,B\) blocks and fresh local \(f_3,\phi\). Keep the old 85 block, the coefficients of the landings to \(t_3=e_1+e_5+e_9+e_{13}\), and the K32 weight table fixed. No endpoint form is defined as a conjugate of another. Each rebuilt form has primitive rank 16. A reader supported on an OR3 receiver sees only the actual old \(f_3\) and its new active K reads; on the free stable lattice \(\phi=0,\ A_{95}=-2f_3,\ B=2f_3\) in each endpoint. At receiver 0 the additional free marks \(a,b\) are the halves of its stable \(A_{83},A_{91}\) values, with zero readings on the two native testers. This is a linear reading on the specified lattice, **not division by two in the residue ring**. The map \((f_3,a,b)\) is primitive.

Compute each rebuilt form's integer kernel independently and project to the fresh mark axes \((f_0,a,b,f_1,\ldots,f_5)\). All three give exactly
\[
  \langle e_b,\; 7(e_a+2\sum_{j=0}^5y_je_{f_j})\rangle,
                   \qquad y=(2,9,-37,17,-7,83).
\]
In each calculation all projected kernel vectors have \(7\mid a,\ f_j=2y_ja\), and the residual coordinate matrix \((a/7,b)\) has Smith factors \(1,1\). This verifies both directions on the **short rebuilt forms**, rather than assuming the kernel of the old packed repair. Finally check the physical word map on both independently rebuilt probes, detectors and integer port covectors. It sends a named free mark to that same mark; it does not preserve a stale raw address for the mark.

## 2. Heterogeneous raw pullback

Fix a prime \(p\). The source and target charts have reader depths \(h\) and \(k\). For each chosen shared receiver \(j\) use its own common clock \(1\le\ell_j\le m:=\min(h,k)\). The requirement is
\[
            \text{physical word map}(r_{A,j})
                     =r_{B,j}\pmod{p^{\ell_j}},
\]
with each copy's other receivers independent. Give each copy its own specified return and twelve native probe values at its depth, with no added raw constraints on the witnesses. Start with any independent witnessed representatives.

* At \(j=0\), the two values \(f_0-4a\) must agree modulo \(p^{\ell_0}\). Let \(w_0=7\) and \(\delta_0=a_B-a_A\). The \(b\)'s can be aligned separately.
* For \(j>0\), let \(w_j=14y_j\) and \(\delta_j=f_{B,j}-f_{A,j}\). For **each** selected receiver (including receiver \(0\)), put \(s_j=\min(\ell_j,v_p(w_j))\). Require \(\delta_j\in p^{s_j}R_{\ell_j}\). When \(\ell_j>s_j\), form the unit-normalized residue \(\xi_j=(w_j/p^{s_j})^{-1}(\delta_j/p^{s_j})\) modulo \(p^{\ell_j-s_j}\). All such residues must agree pairwise at their **shorter** effective clocks. A receiver of effective length zero has only the displayed divisibility condition, not a gauge equation.
* The literal two probes must agree **after reduction to the receiver's common clock**. At \(p=2\), if both copies have this as their own clock, this is equality of their two bits. If exactly one copy has this as its own clock, only its two bits are forced to be zero. If both copies are deeper, neither probe is constrained by this overlap. The probe values are identically zero at odd \(p\).

These are necessary and sufficient. The allowable mark adjustments in the independently computed kernels are \(b\mapsto b+s\) and \((a,f_j)\mapsto(a+7t,f_j+14y_jt)\) on each side. Their difference parameter is arbitrary modulo \(p^m\). After aligning \(b\), the displayed tests are exactly the solvability of a single difference parameter at all the indicated effective clocks: a solution can be chosen from a residue at the largest effective clock. Realize it by genuine kernel elements. At a shared receiver the residual raw difference at depth \(\ell_j\) is now free stable, since its probes agree under the actual transport, and its marked values vanish. The kernel of the local marked projection on the free readers is primitive (the marks are onto). Lift that residual to the integral supported kernel on one side and subtract it. Such a reader changes no return or probes; its supported radical property uses the genuine signed ports just checked. This produces the literal raw agreement. Gauge changes in the initial witnessed representatives alter the normalized residues by a common translation, hence do not change the tests.

The exact return-image length, in base \(p\), is
\[
        16(h+k)-\sum_j\ell_j-\ell_0+
          \max_j(\ell_j-s_j),
\]
with absent \(\ell_0=0\) and empty maximum zero. Indeed the per-receiver mark-difference map is onto its product of residue rings (two independent coordinates at 0). The gauge image has size \(p^L\), \(L=\max(\ell_j-s_j)\), from a common scalar modulo \(p^m\). The valid index on mark representatives descends to the same index on the actual returns because the test is invariant under the independently allowed kernels. At \(p=2\) the count of full observed output pairs further has \(24-2\#\{j:\ell_j=m\}\) powers of two from the native probe slots. This records the actual observations of both copies; it does not identify a fresh shallow tester with direct reduction of a deeper one.

## 3. Actual mixed-clock obstructions

Take chart 0 at depth \(h=4\), chart 2 at \(k=3\), \(p=7\). The source specified return has prototype \(7D_4\) on receiver 1 alone, where its actual pinned stable row has \(f_3(D_4)=1\) and both probes zero; the target return and probes are zero. Use clocks \((\ell_1,\ell_4)=(3,2)\). At receiver 1 the equation is \(126t=-7\bmod7^3\), so use \(t=19\bmod49\). Receiver 4 contributes no gauge constraint at clock 2 because its coefficient is \(-98\). The literal overlap exists. If **only** the receiver-4 clock is raised to 3, it imposes \(t=0\bmod7\), incompatible with the receiver-1 residue. Both overlaps still exist separately. This obstruction compares different rebuilt charts with named receivers and does not apply the same clock to the whole overlap.

At \(p=2\), take the same chart pair at depths 3 and 2, both returns zero, and give both the first normalized probe bit on receiver 0. Sharing at clock 1 is possible. At clock 2 the deeper raw reader's top bit reduces to zero but the shallow probe does not, so sharing fails. Changing **only the shallow bit** to zero restores sharing; the deep bit remains free. Allowing a separate fresh shallow tester without literal sharing is a different pullback.

For a stale-address hostile check, the source stable row
\[
 -e_{19}-e_{23}+e_{26}+e_{30}-e_{35}-e_{39}+e_{42}+e_{46}
\]
and its actual chart-2 word image
\[
 -e_{21}-e_{23}+e_{28}+e_{30}-e_{37}-e_{39}+e_{44}+e_{46}
\]
both solve the independently rebuilt raw equations. Both fresh \(f_3\) reads are zero, while the stale source covector on the moved row reads one. Thus using a stale numerical address forbids a genuine matched raw pair at receiver 4, for instance at a 7-adic clock of 1 or 2 where this mark cannot be shifted by its gauge.

## Reproduction and limits

The companion [`check-mixed-chart-raw-overlap.js`](check-mixed-chart-raw-overlap.js) takes the pinned CYCLE35 replay file followed by the directory containing its native intrinsic-comparison inputs. It captures the actual independently assembled recovered forms and raw equations, recomputes their labelled kernel images, and tests raw sharing using the product word permutations. The finite computations eliminate the individual raw equations first by their certified Smith/free-and-tester split. They then impose the **64 raw equality equations** at each requested common clock on those stable and tester variables, with signed returns taken from the independently rebuilt 181 forms. No return-coset equality is used to define these replay membership matrices.

Exact controls on the independently rebuilt endpoints: 108 joint-image cardinalities, 648 raw-sharing membership trials (314 compatible, 334 incompatible), 108 probe-bearing trials, and eight exact hostile checks. They use primes 2, 5 and 7, all three relative chart directions as well as chart 0 directly against chart 2, and include both choices of which copy is shallower. This is a heterogeneous finite witness gluing rule on these relative charts, not a pole-moving claim, an ambient entry-11 reconstruction, or a zero-depth free replacement of the actual dyadic system.
