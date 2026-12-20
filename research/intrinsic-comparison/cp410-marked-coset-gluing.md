# A marked gluing decoder on the CP410 square, including the dyadic case

**Result (F0.7a/F0.7b, ordinary finite comparison).** On the fixed [eight labelled rows of the CP410 square](saha-marked-interval-defect-index.md), arbitrary compatible local requests can be tested for a common lift over any DVR, without dividing by the coefficient 2. A positive test constructs a single common source. This includes two nested chains of capped requests. It is an algorithm for the named finite diagram, not a reconstruction of the source’s limiting degree.

## Requests and one closing congruence

Write the source as \(x_0,\dots,x_3\) and the four outputs in cyclic order as \(y_i=d_i x_i+x_{i+1}\) (indices modulo 4), with \(d=(2,2,2,1)\). A requested source coordinate is a residue class mod \(\pi^{a_i}\), and a requested output is a residue class mod \(\pi^{b_i}\). Depth zero imposes no condition. For repeated requests on one label test agreement modulo their minimum depth and retain the maximum depth; this applies in particular to several nested chains without adding new labels. Work with arbitrary residue representatives over the DVR; items read modulo \(\pi^h\) have caps clipped at \(h\).

Choose an edge \(m\) of minimum output depth \(b_*\) and start at its successor \(r=m+1\). Modulo \(\pi^{b_*}\) the other three edges give \(x_m=\alpha x_r+\beta\) with \(\alpha=-\prod_{i\ne m}d_i\), and \(\beta\) calculated by successively applying \(u\mapsto y_i-d_i u\) starting at zero. The deleted edge is therefore equivalent, once the path edges hold, to
\[
  -7x_r\equiv y_m-d_m\beta\pmod{\pi^{b_*}}.
\]
For \(e=v_\pi(7)\), test that the right side is in \(\pi^{\min(b_*,e)}O\). If it is not, reject. If \(b_*>e\), division gives one root coset of depth \(b_*-e\). If \(b_*\le e\), leave the root unconstrained; this includes \(7=0\). Intersect with the source request at \(r\).

## Exact propagation and witness

For a currently reachable coset \(u+\pi^aO\), the next-coordinate values satisfying the path edge are exactly the coset with representative \(y_i-d_i u\) and depth
\[
  \min\{b_i,\ a+v_\pi(d_i)\}.
\]
This follows from the sum of the two ideals \(d_i\pi^aO+\pi^{b_i}O\). When \(d_i=0\), use infinite valuation and depth \(b_i\); for \(b_i=0\) the resulting set is all of \(O\). Intersect with the next source request and reject exactly if the intersection is empty. The recurrence tracks the entire reachable set, by induction along the path. From any final value, a predecessor in each prior coset exists by membership in the exact edge image. Choosing these backwards gives one simultaneous assignment. Its root value satisfies the closing congruence, so the omitted edge is satisfied as well. This works in residue characteristic 2 and for ramified or equal-characteristic DVRs. For a finite set of rational primes with ordinary integer-power congruences, coordinatewise CRT gives a common integral source after the individual tests.

## Arbitrarily late failure of overlap agreement alone

Over \(\mathbb Z_2\), for each \(h\ge2\) one chain asks \(x_0=2^{h-2}\bmod 2^{h-1}\), \(x_1=0\bmod 2^h\); the other asks \(x_1=0\bmod 2^{h-1}\), \(y_0=0\bmod 2^h\). Each lifts separately; for the second take \(x_0=x_1=0\). The common label agrees and every level below \(h\) lifts, but at \(h\) the union forces \(2x_0+x_1=2^{h-1}\bmod 2^h\), a contradiction. Thus overlap agreement does not replace the exact joint test, even when the first failure is arbitrarily deep.

The proof is the coset calculation above. Independent bounded direct enumeration compared simultaneous assignments with 19,567 profiles and 43,316 minimum-seam choices, including unramified, truncated ramified and equal-characteristic controls where coefficients become zero. Those checks do not extend the theorem to any other marked diagram.

On the actual [positive-site-1 restriction](cp403-positive-bit1-marked-gluing.md) of the original upper CP403 witness, the retained sums have a two-label dyadic gluing obstruction and no seven-adic cycle condition.
