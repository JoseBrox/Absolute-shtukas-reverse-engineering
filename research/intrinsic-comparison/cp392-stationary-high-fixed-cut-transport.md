# CP392: a literal fixed-cut transport keeping the old high labels stationary

Use the [original and genuinely carried CP392 cut charts](./cp392-physical-relabel-common-overlap.md) on their actual five old raw axes, with old source x, old low axes l₁,l₂ and high axes h₁,h₂. The original chart G₁ has l₁=x; the independently carried chart G₂ has l₂=x, with both highs free. Their actual raw overlap has l₁=l₂=x. At this fixed cutoff, there is a literal inherited isometry between them that differs from the previously used whole-site swap: **exchange the two low axes and leave x,h₁,h₂ untouched**.

It carries the original least selector for the short observer (z=−x,h₁,h₂) over every integer ring and keeps each high depth attached to its own original label. It fixes the entire raw overlap pointwise. It is not a relabelling of compensation coordinates inside one observer, and it is not an extension of the physical grade action.

## Classification of the fixed-cut possibilities

Write u for the free low coordinate in each chart. In (z,u,h₁,h₂) coordinates the actual restricted raw squared form is 2z²+u²+h₁²+h₂². Any integral linear inherited isometry keeping z,h₁,h₂ literally fixed must send u to u or −u. For example, the coefficient of u must square to one, and orthogonality kills all mixed terms with the three kept coordinates. Both maps carry the original short least selector, which sets u=0, without any division. Only the plus sign fixes the original raw overlap u=−z at all prime-power depths; the minus sign takes that condition to itself only on the subset 2z=0 at the given cap. In particular it passes depth one in characteristic 2 but fails already at depth two on z=1.

In the actual compensation read f=u+z the two induced formulas are f′=f and f′=−f+2z. Let d_z,d be the known input depths of z and f. Then a target free-low depth d′ is allowed exactly as follows:
```
plus:   d′≤d,
minus:  d′≤d and d′≤d_z+v_p(2).
```
The individual output depths of z,h₁,h₂ cannot exceed their corresponding input depths, with highs stationary, not exchanged. Necessity follows by varying exactly one actual marked coordinate in the primitive observer; sufficiency is the displayed integer formula. Thus the original high depths may be unequal without causing the obstruction encountered by the whole-site swap with stationary depth labels. The active compensation name is exchanged between chart roles; both compensation names cannot simultaneously be kept stationary. The overlap inclusion is not the chart comparison: on the true intersection the short quotient norm for z is 3z², whereas on either side separately it is 2z², and the published inclusion still fails the least fill outside its allowed cap.

## Why this fixed-cut map is not graded

The [actual original matching-grade ledger](./fixed-quarter-mark-three-matching.md#one-genuinely-carried-read-at-a-fixed-support) gives 2>2a>8q and the old active high grade 6p+8q−a>2, in the coordinates relative to the retained cutoff. At the raised closed cutoff with relative parameter 2, the old three matching flags intersect on the same literal mask in span(H₂,L₂). The genuinely carried ones intersect in span(H₁,L₁). The original H₂ on the old side has literal h₂=1 and there is no such h₂ on the carried graded intersection. Therefore no map fixing both high read labels can extend this fixed-cut comparison while preserving the original graded flags. The old full site swap does act on them, but it necessarily transports the high marks.

This gives a genuine same-map integral transition between the two independent fixed-cut receivers. It neither makes both active compensation names stationary nor proves a higher-grade comparison on the same labels. The [companion acceptance/rejection tests](./cp397-nonproduct-proper-overlap-gluing.md) concern different original chart data on CP397. The [exact replay](../../computations/support/cp392-cp397-actual-overlap-refinements.js) checks the cap-depth formula along with those finite overlap tests.
