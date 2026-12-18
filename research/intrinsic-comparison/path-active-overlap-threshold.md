# A minimum contaminated-packet budget for a parity path

Suppose the upward or reverse-dual all-six atlas keeps the old literal split flags in every elementary comparison, but allows residual incidences belonging to **other** movers on an active packet. At the fixed nonresonant CP267 amplitude palette, a path of three standalone parities still requires contaminated packet source mass
\[
                            \epsilon>9/50000.
\]
At lattice base rank 60000 that means at least eleven packets if the deformation is replicated in the common coefficient and scalar-fill registers. In particular **target-only** overlap with clean sources cannot repair the path. These are necessary conditions, not a construction above the threshold.

## Scope and local grade constraint

Use disjoint elementary packets. The three incidences of the packet's own mover still take their original values \(0,\pm2\) on source and targets. The other axes may overlap them, as long as old literal split flags and old score moments and named equalities survive. Keep the CP267 positive numbers \(a,b\) (exact certificate), and choose their amplitude signs to follow the physical packet direction, as in the reversed triangle construction. Then both \(|a|,|b|\) belong to the palette in absolute value and neither is twice the other. Ordinary rows may have any residual magnitude with **zero raw even payload**. This is separate from the [ordinary nonzero-payload threshold](path-parity-payload-threshold.md), not a simultaneous allowance of both.

For a site \(i\) packet and a neighboring incidence \(D_{ji}\), each old split \(C_{ji,j}^{\pm}\) is diagonal and its literal center changes by **one** between source and either target. Both old target directions are used by some nonzero selected shear statuses. Hence preservation of both literal split filtrations under these shears forces
\[
              |D_{ji}(\text{source})-D_{ji}(\text{either target})|\le1.
\]
Indeed the signs of the two score changes must both agree with the direction of the allowed transvection (target grade at least source for a forward shear; reverse for the dual). Each target-to-target borrowed change is at most two, so the intended orientation of the singleton's two target grades does not invert. The certified CP267 gaps and their complementary endpoint gaps both exceed \(2p\), so the middling-source lane also persists under these permitted changes.

For the one-sign-change paired singleton comparison on site \(i\), the other sign is reversed and the moved-site orientation is the same. With overlap the two grade gaps on the transposed positions are \(g+2p\,\delta\) and \(g-2p\,\delta\) for the same borrowed difference and original gap \(g\). The exact cost of unequal status is the **product** of the two gaps, not their sum of squares:
\[
                          g^2-4p^2\delta^2\le g^2 .
\]
Thus overlap of those axes cannot increase the available even-lane loss at fixed amplitudes. On opposite orientations the relative matching stays raw. The normalized loss cap before phase extraction is accordingly unchanged.

## Which overlap can spoil the path phase certificate?

For each requested tested pair \(ij\), use the same parity rigidity and Walsh spectral matching as in the prior boundary. On its two mixed sheets, remove rows with either tested incidence of magnitude \(\ge2\). The mass of each removed axis event is at most \(1/16\); the retained sheets each have mass at least \(1/8\), with at most \(3/64\) raw source mass. As no ordinary nonzero \(E\) is allowed, their strict-majority medians still force \(q_i=q_j\). The path is connected. In each fixed spectator word both the joint spectra of the two incidence values and the even grade agree across the middle graph.

Use the word-level target and source balance rows \(K\), phase multipliers \(y\), energy multipliers \(z\) and base cost \(33/1600\) from the exact path certificate. Keep only the original nonzero signed amplitude bins. A true mover-\(i\) target is counted at \(|D_{ij}|=2,\ |D_{ji}|<2,\ E_i+E_j=-a_r\), and a true source is counted at the two incidence magnitudes less than two, \(E_i+E_j=2a_r\). Extending the cutoff from zero to magnitude less than two prevents a small borrowed grade from changing the incidence type. In these amplitude bins **no fake target or source is created**:
* A target of the other tested mover has its own magnitude-2 axis intact, excluding the wrong target type. No active target qualifies as a source.
* Any outside-mover or ordinary row has raw \(E_i+E_j=0\).
* A source row could mimic a target only at candidate amplitude \(-2a_r\); this is outside the fixed nonresonant palette.

Consequently deviations in the equations come only from deleted true rows. A moved-site packet contributes a target-type deletion of at most its own mass when the target tested word is mixed (two target rows, each weighted one half), or a source-type deletion of at most that mass when its source is mixed. These two possibilities are exclusive for a given tested edge. Only edges incident to the mover can see a deviation, and the path degree is at most two. If all relevant borrowed source axes are **zero**, the literal split constraint keeps their target magnitudes at most one, guaranteeing there is no deletion at all.

Let \(\epsilon\) count a packet once if any borrowed incidence can delete one of these spectral rows (counting a broader contamination class only weakens the bound). The exact path multipliers give the uniform costs
\[
 \left|\frac14\sum a_r y^\top\eta(a_r)\right|\le 9b_H\epsilon/20=:\delta,
 \qquad
 \Gamma_{\rm actual}\le 33/1600+(2/5)\epsilon=:S .
\]
Here \(b_H\) is the certified upper endpoint for \(|b|\). The maximum total absolute phase price per mover is \(4/5+1=9/5\) before normalization; for the energy sum the central path edge has maximal coefficient \(24/25\) and a pendant edge \(16/25\). These limits are on packet masses, not arbitrary row or grade amplitudes. Thus \(|q|\le \sqrt{\bar D\,S}+\delta\) without any ordinary-score variance penalty.

## Strict boundary

With \(M=3/128\), put \(L=12-32M\), \(B=16+64M\). From the old mean loss expression and \(|q|\le\sqrt{\bar D S}+\delta\), completing the square in the nonnegative part of \(q-\delta\) gives the upper bound
\[
 4Mp^2+Lp\delta+B\delta^2+
         \frac{(Lp+2B\delta)^2}{4(15/S-B)}.
\]
It is monotone in the stated parameter range, and at \(\epsilon=9/50000\) exact rational endpoints certify that it is still below \(2\Delta\) by more than \(0.000002\). (Increasing \(\bar\mu\) before optimization has nonnegative coefficient \(4(p-4q)^2\).) Thus the desired path still cannot occur with so few contaminated packets.

This proof does not cover resonant amplitude palettes permitting one packet's source to counterfeit another's target amplitude. It also does not purport to classify overlaps that destroy actual split-flag invariance, remove an owning \(D\) incidence from its own target, or add nonzero ordinary \(E\) at the same time. Run `python scattering-check/check_path_active_overlap_threshold.py` next to the path payload checker for both exact boundary certificates.

