# A labelled bridge at 2 and 7 for the OR3 receiver

**Result (outstanding, scoped).** Euler's team builds the OR3 side of the entry-11 extension from the full physical word labels, with signed linear graph relations. This recovers the actual names and maps, not just the ranks. The other end of the extension is held fixed: the native K blocks, entry-11 core, OR1 controls, and correction weights are supplied. This is not a reconstruction of that core, and it does not identify it with the separate [891287a signed 456-core](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/891287a6027f34050f16f63efcb323681b961c0a).

## 1. Word coordinates and graph relations

Use both signed copies of the physical word set. On an eight-word fibre let \(e_y\) be the integral coordinate for \(0\le y<8\). Write \(p(x,y)\) for the parity of the bitwise inner product of \(x\bmod 8\) with \(y\). A word \(x\) with top bit zero gives a coordinate cut: its positive mark keeps \(p=1\), and its negative mark keeps \(p=0\). A word with top bit one gives the positive graph line
\[
 q(x)=e_0-\sum_{p(x,y)=1}e_y.
\]
Its exact annihilator has generators \(e_y+p(x,y)e_0\) for \(1\le y<8\). The common \(e_0\) coordinate is shared, not a separate witness for each word.

For an ordered frame \(F\), let \(x\) be the XOR of its frame vectors selected by the bits of a head label \(l\in\{1,2,4\}\). Let \(k\) be the unique dual word pairing to one with the frame vector selected by \(l\), and to zero with the other three. Put \(c=\lfloor k/8\rfloor,\ j=k\bmod8,\ \sigma=2c-1\). If the top bit of \(x\) is zero, the head sends \(e_0\) to \(c\sum_{p=1}e_y\), sends each \(e_y\), \(y\ne0,\ p=1\), to itself, and sends the other \(e_y\)'s to \(\sigma e_{y\oplus j}\). If the top bit of \(x\) is one, its head sends \(e_y\) to \((c\,1_{y=0}+\sigma\,1_{y=j\ne0})q(x)\). These are explicit integral linear relations on the named words. For the two-word OR block use the positive head \(I-(I-H)\otimes(I-H)\), negative head \((I-H)^{\mathsf T}\otimes(I-H)^{\mathsf T}\), positive mark \(P\otimes V+V\otimes P\), and negative mark \(P^\perp\otimes P^\perp\). Here \(V=\mathbf Z^8\), and the pairing is the usual coordinate pairing on the named mate.

The map inputs are similarly regenerated from named tensor products. For example, with \(d(a,b)=e_a+e_b-e_{a\oplus b}\), the two measured probe rows are \(d(1,4)\otimes e_4\) and \(e_4\otimes d(1,4)\). The old incoming factor through OR3 is \(-d(1,2)\otimes e_4\) times the supplied row on the old core’s exceptional negative donor. The [replay](rebuild-or3-k-labelled.js) lists the other literal port rows and verifies that the regenerated factor agrees with the original input matrix before any return is computed.

## 2. Why coordinate cuts alone cannot work

In the marked frame \((8,9,2,4)\), labels \(1,5,13,9\) become words \(8,10,14,12\). In the pole fibre let \(a=e_2+e_3,\ b=e_4+e_5,\ c=e_6+e_7\). The four generator rows are
\[
 e_0,\quad e_0-a-c,\quad e_0-a-b,\quad e_0-b-c.
\]
The ambient span of \(e_0,a,b,c\) is a direct summand of \(V\). On that basis the four rows have determinant of magnitude two. Each triple has a unit minor on the first three columns; therefore every proper subfamily is primitive. Their full join \(L\) gives \(V/L=\mathbf Z^4\oplus\mathbf Z/2\). The corresponding OR join has quotient \((V/L)^{\otimes2}=\mathbf Z^{16}\oplus(\mathbf Z/2)^9\), hence 39 unit pivots and nine factors of two. A join of ordinary coordinate subsets in a single integral basis is primitive; it cannot represent these labelled cuts. This is a restriction on coordinate-only decoding, not on systems with graph equations.

## 3. Replay on the same integral extension

The [native source](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c0f393b98f966e9a48aa042d21852684ad008264/research/intrinsic-comparison/sixteen-letter-max11-k-prime-seven-four-copy-repair.md) is not used as a table of new OR3 outputs. The replay replaces the OR3 heads, marks, and listed port rows by the formula above, runs the unchanged exact harness, and leaves the native K/core inputs and the OR1 inputs in place.

- **At 2:** the original receiver has the same two hidden probes and the same 12 dyadic radical rows. Direct reduction erases the probe digits; regenerating the solutions with the full pulled-back equations recovers them. The 21 strict depth pairs among depths 1 through 7 check the distinction from output-only padding. Separate tags yield 16 ordered pairs at zero return, whereas sharing the physical receiver yields four diagonal pairs.
- **At 7:** on the same ordered 181-reader domain the old return normal form is \(J^{\oplus7}\oplus7J\oplus0_{165}\), and the repaired form is \(J^{\oplus8}\oplus0_{165}\), with \(J=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\). The repaired case retains all 98,304 tested carries. These are forms of the extension return, not defects of the determinant-one core.

Run the linked JavaScript with Node.js, passing the directory containing the eight pinned native source files at commit [c0f393b9](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/c0f393b98f966e9a48aa042d21852684ad008264). The script checks their exact Git blob IDs. It includes a test of the literal marked quartet at depths 1 through 7 and of every proper subfamily. The scope is a finite signed integral presentation on this relative benchmark, not a derivation of the graph data from AP-007 scalar scores alone.
