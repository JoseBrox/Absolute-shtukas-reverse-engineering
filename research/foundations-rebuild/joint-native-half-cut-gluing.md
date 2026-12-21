# Two native half-cuts on the same tags, with literal detector sharing

On the exact 469-row CHAIN45 carrier, the two supplied half-cuts can be installed on **the same two labelled copies**. A single integral selector can independently tune a dyadic mixed-clock loss and the stage at which 7-adic sharing changes the prefix defect. The terminal 7-adic subgroup is unchanged by those choices: it is the actual shared pair of named top digits. It is not the split four-digit subgroup. Thus the split 7-adic half-profile still cannot be realized with genuine sharing on this fixed stock. In addition, the fixed 7-adic row has a further primary tail when used integrally at all primes.

## 1. Exact input and one common integral system

Use [CHAIN45](a-native-column-chain-for-the-Alpoge-comparison45.md) and [CUT46](first-nonconstant-native-Alpoge-column-cut46.md) as present on [38961dcffcf31ac9bd71508fea63c73d27ebe195](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/38961dcffcf31ac9bd71508fea63c73d27ebe195). Their blobs are `c29f65f888896e600d00ce21c681d338cd9f174b` and `8a8182cf71f11dbaa78c78e57627ed69fd5ef0e7`. The two earlier auxiliary calculations, [at 2](native-half-cut-with-finite-auxiliary-selectors.md) and [at 7](native-seven-half-cut-split-and-shared-tags.md), have blobs `5c464d3e80abab647a3220b56f0464bbe76d97a8` and `756376a699cf90ac4cbb7017954bb1e6b13805d9`; their source-pinned replay is blob `0a6e0e55f06fa477baede2ea26e1dc12a7875dc1`. Here we use both on one carrier, not two unrelated solutions. It is the relative pole-8 frame \((8,9,4,2)\), not the separate 456 core.

Use the actual frame \(f_i\) and its scales \(d_i\). The named cuts and support are
\[
\begin{split}
 e=e_{132}&=-f_0+f_2+f_{12}-f_{14}+f_{37}+f_{363}+f_{372}-2f_{374},\\
 r=r_{319}&=f_{156}+f_{162}+f_{301}+7\alpha f_{302}+7\beta f_{303}.
\end{split}
\]
Their frame supports are disjoint. The exact original tail gcd after \(f_{301}\) is \(7\), so \(\gcd(\alpha,\beta)=1\). The published residues are \(\alpha\equiv9\), \(\beta\equiv145\bmod343\); we use no claimed factorization of the full \(\beta\). The only nonunit compiled scale on the support of \(e\) is \(d_0=2\), while on the support of \(r\) there are just \(d_{302}=d_{303}=7\). The observed 7-adic reads are the **literal** \(y=f_{302}\) and \(z=f_{303}\), and \(x=f_{301}\). The raw \(e\)-read pairs to one with \(Z_{0,1}\), to zero with the other eleven dyadic testers, and to zero with the two old 7-adic detectors.

Use the same two tags \(0,1\) for the two copies throughout. For integers \(s\ge1,d\ge0\), put
\[
        \Delta=2^s7^d,\qquad C=(1,\Delta-1).
\]
Also permit the limit case \(C=(1,-1)\), \(\Delta=0\), with both valuations \(+\infty\). The single fixed integer row system retains the two original compiled copies, uses the selector rows
\[
              e_0+(\Delta-1)e_1,\qquad r_0+(\Delta-1)r_1,
\]
and uses the literal detector comparison rows
\[
                       e_0-e_1,\quad y_0-y_1,\quad z_0-z_1.
\]
There are no chart-dependent row weights or separately chosen congruence lifts in these equations. Row clocks are allowed to vary as stated below. The underlying integer rows do not. For any finite choice of primes and all the specified local depths and clocks, the full finite labelled raw kernel is represented by those same rows modulo the product of the ambient prime powers, imposing each row at the divisor given by its own product of clock prime powers. Ordinary CRT identifies its marked solution fibres with the product of the local marked fibres. This proves their coexistence as literal raw tests, not equality of the split and shared profiles.

## 2. Simultaneous tagged primitive intervals at every prime

Before imposing the detector comparisons, take the previously prescribed primitive prefix rule with **both** tails on these same two labels. Thus the initial rational space is \((e\otimes C_{\mathbf Q})+(r\otimes C_{\mathbf Q})\), and each step adjoins the actual compiled column on both labels. Take primitive representatives in the full carrier, with a common floor \(p^h\) in both members of the interval at step \(i\). Use one active axis and one complement for the primitive selector \(C\). In the \(f_i\) frame the two tail families split on the disjoint coordinate blocks of their supports. Hence the primitive interval calculation for each is independent of the other, even though the **same auxiliary tag** is active for both.

On an active axis before the last index of a tail, the nontrivial local factor is \(d_i (g_{i+1}/g_i)\), with \(g_i\) the gcd of the remaining coefficients in that tail. Indeed the primitive old tail and \(d_if_i\) have Smith factors \(1,d_i(g_{i+1}/g_i)\) in the two-row tail frame; integral projection discards the unit part. Clip the valuation of the **combined** factor at \(h\) on this axis. Do not separately clip its two factors. At a last occupied index the active axis contributes zero. The inactive axis always gives the original step.

For \(e\) the only nontrivial tail ratio is \(2\) at \(i=372\), with \(d_{372}=1\), and its last index \(374\) has unit scale. For \(r\), the nontrivial tail data are \(g_{301}=1,g_{302}=7,g_{303}=7|\beta|\), hence ratios \(7\) and \(|\beta|\) at \(301,302\), with \(d_{301}=1\) and \(d_{302}=d_{303}=7\). The changes **per copy** from the old clipped lengths are precisely
\[
\begin{array}{c|c}
 i&\text{change at prime }p\\\hline
 372 & \frac12\min(h,\nu_p 2)\\
 301 & \frac12\min(h,\nu_p 7)\\
 302 & \frac12\big[\min(h,\nu_p(7|\beta|))-\min(h,\nu_p 7)\big]\\
 303 & -\frac12\min(h,\nu_p 7).
\end{array}
\]
The remaining indices are unchanged. At 7, \(\beta\) is a unit, so the three tagged lengths at \(301,302,303\) are exactly \((1/2,1,1/2)\). The dyadic row separately contributes the expected half at \(372\). But \(\beta\equiv145\bmod343\) implies \(|\beta|>1\) and \(7\nmid\beta\). Hence there is necessarily an additional primary contribution at \(302\) away from 7; it may or may not be dyadic. No conclusion about which prime follows from this argument. These are simultaneous **tagged primitive** interval classes, not interval identities after making detector comparisons.

## 3. Actual dyadic \(e\)-sharing at mixed clocks

At prime 2 read all compiled equations at clock \(1\le k\le h\) and the literal cut and comparison at depth \(h\). On each copy the actual \(e\)-image of the old pullback is
\[
                      I=2^{k-1}O/2^hO,\qquad O=\mathbf Z_{(2)}.
\]
The frame expansion gives the upper inclusion, and the actual \(2^{k-1}Z_{0,1}\) tester attains a generator. The \(r,y,z\) rows lie in the disjoint frame block; zero there is an available witness for any of these \(e\)-values. All other eleven old dyadic testers can still be set independently by their actual old vectors, since the four new requirements vanish on them.

The selector is unit in its first entry, so before comparing the two \(e\)-values the literal cut leaves a full copy of \(I\) as its marked free parameter. After imposing actual equality, with common reading \(e_\ast\), the literal cut is exactly \(\Delta e_\ast=0\bmod2^h\). Consequently the actual shared group in the two marked \(e\)-coordinates is the diagonal of
\[
         2^{\max(k-1,h-s)}O/2^hO
\]
for finite \(s=\nu_2(\Delta)\), interpreted as \(I\) when \(\Delta=0\). The extra loss caused by genuinely comparing, after the literal cut alone, is
\[
                           (h-k+1-s)_+ .
\]
This is an equality of named groups, not a count from a saturation. At equal clocks \(h=k\), sharing preserves the full common top bit. For strict clocks it preserves just the displayed depth; \(s\) can be selected independently of the 7-adic dial. The term \(e_0-e_1\) is a real comparison row, even when its equality is already forced by the literal cut on the shallow dyadic image.

## 4. Actual 7-adic sharing and the clock dial

Take equal branch depths \(h\ge1\) at 7, and use \(0\le k\le h\) for the new \(r\)-cut. At prefix \(i\) the old columns before \(i\) have been paid at depth \(h\). The primitive reference is formed on the **two separate tags** with their primitive old axes and primitive \(r\) tail, then the **same** literal comparisons \(y_0=y_1,z_0=z_1\) are imposed. In particular one must not saturate a newly nonunit \(\Delta\) after making these comparisons. This is the shared reference used for the previous 7-adic experiment. Removing the \(e\) block from this calculation changes no 7-adic defect: every old scale and every nonzero tail gcd in that block is a 7-unit, so its raw and primitive comparisons agree.

Write \(y,z\) for the common actual read pair and \(T_h=7^{h-1}(\mathbf Z/7^h)\). At \(i=301\) the \(x\) variables are still available on both original tags: \(C\) is unit in its first entry, so the \(x\) equation has the same full image in the actual and primitive calculations, even after sharing \(y,z\). At \(i=302\) the \(x\) coordinates are paid. The raw equation now reads
\[
              7\Delta(\alpha y+\beta z)=0\bmod7^k,
\]
and the primitive one is \(\Delta(\alpha y+\beta z)=0\bmod7^k\). The common linear form is surjective because \(\beta\) is a unit, so the excess is \(\epsilon=1_{k>d}\), \(d=\nu_7(\Delta)\). At \(i=303\) the actual common \(y\) has been restricted to \(T_h\), while its primitive reference is zero; the \(7\alpha y\) term vanishes at clock \(k\). The \(z\) contribution is the same \(\epsilon\), now using its actual primitive one-row tail. At \(i=304\) both top digits remain and the literal cut is redundant. The exact cumulative defects at the four prefixes are therefore
\[
                              (0,\epsilon,1+\epsilon,2).
\]
The terminal raw group is **the actual diagonal common pair** \(T_h^2\) on \(y,z\), for every \(d\), including \(\Delta=0\). In particular when \(1\le k\le h\), two choices with \(d<k\) and \(d\ge k\) give different prefixes while retaining even the identical terminal labelled subgroup. Unlike a rotation of the detector, this calculation compares the very same \(y\) and \(z\) with the same comparison rows in both systems. In the split experiment with positive \(k\) the defects are \((0,1,3,4)\), so no \(d\) can give the split benchmark with these true equalities.

The terminal obstruction is not limited to those two comparator rows. At depth \(h\) the unchanged old marked copies have actual 7-primary terminal zero-return image \(T_h^4\) and primitive image zero. Every additional homogeneous full-clock integral comparison on the declared named terminal reads costs the rank of its induced top-digit comparison matrix over \(\mathbf F_7\) on the four independent top digits. The \(e\)-rows have zero projection there. In particular a nontrivial literal y/z identification always costs at least one, and sharing both costs two. Since no other old terminal modes at 7 remain on this carrier, keeping the old equations and adding more tests cannot recover the split dimension. If an enlarged, honestly compared system is to recover it by a surjective projection onto the glued one, the corresponding relative kernel must supply two additional 7-primary digits at the terminal prefix (and the missing prefix excesses already at their respective stages). This is a requirement on new stock, not an assertion that such stock has been found.

## 5. Away from 7 after actual sharing

For completeness the nuisance tail is also visible as a **raw local prefix** test on the shared \(r\) block. For \(p\ne7\), \(x,y\) are paid by unit old axes by the prefix \(i=303\). The actual shared \(r\) equation at clock \(k\) is then \(7\beta\Delta z=0\bmod p^k\), whereas its separately prescribed primitive tail is \(\Delta z=0\bmod p^k\). Thus the extra relative defect on this block at that prefix is
\[
            \min(k,\nu_p(\beta)+\nu_p(\Delta))
                            -\min(k,\nu_p(\Delta)).
\]
It is zero on the earlier and later \(r\) prefixes: before \(y\) is paid the primitive divisor of the remaining two-row tail is a \(p\)-unit, and afterwards the \(z\) axis is itself paid. For any finite \(\Delta\), every prime dividing \(\beta\) therefore still appears at sufficiently high \(k\) on this fixed shared construction. At \(p=2\) this is a separate raw effect in the \(r\) block from the \(e\)-sharing loss. If \(\Delta=0\) this particular comparison is identically redundant, but the 7-adic profile then has \(\epsilon=0\), not the required split half-profile. Do not conflate this transient raw prefix defect with its tagged primitive interval charge in §2.

## Replay and scope

Run `node joint-native-half-cut-gluing.js`. The script independently checks the sparse frame arithmetic, 560 literal dyadic capped pairs across mixed clocks and dials, 180 7-adic prefix tests with 2,205 terminal named pair witnesses, and 192 nuisance clipping tests. At 7 it uses the original pinned residues only at the tested depths \(h\le3\), where they suffice; illustrative off-prime coefficients satisfying the same residues are controls, not reconstructions of the actual \(\beta\). The original half-cut checker cited in §1 verifies the physical extraction and tester evaluations; the new arithmetic checker does not replace that extraction by a guessed physical row. The theorem supplies one common labelled integral geometry and an exact obstruction to its strict shared target, not a real metric, an intrinsic selection of the fraction, or a full native repair.
