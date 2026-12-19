# Carrying all three marks around the named return

Use the [actual short arrow of CP374](unsplit-long-residue-repair.md)
\(\texttt{0123}\to\texttt{0213}\) and the [pointwise moves
of the CP367 cover](literal-triangle-marked-cover.md).
As in [CP401](three-way-unequal-phase-descent.md), \(X\) is
the absolute total of the common short pair, and \(\ell,r\)
are the absolute marks of the incident left and right long
pairs in their **ordered** roles. Let
\[
  \delta_L=\ell-X,\qquad \eta=\ell-r,\qquad
  \delta_R=r-X.
\]
Here \(C=I_7/J_5,\ D=I_7/J_4,\ K=J_4/J_5\) refer to the
declared order and physical images; the three comparisons
take values in \(K\). Old \(G\) allows independently changing
the three marks within a common coarse class, while old \(F\)
requires \(\ell=r\) as absolute marks. We do not replace a
full pair by its one visible word.

## The actual four stages

Apply each site move to **both** charts of the arrow, and
to their ordered word slots and associated reciprocal tags.
The path is therefore not a sequence of evaluations on one
fixed word pair across different adjacent overlaps.

| Carried arrow | Shared short \(X\) | Left long \(\ell\) | Right long \(r\) |
| --- | --- | --- | --- |
| \(\texttt{0123}\to\texttt{0213}\) | \(cd\) | \(be\) | \(af\) |
| \(\texttt{0213}\to\texttt{0123}\) after \((12)\) | \(cd\) | \(af\) | \(be\) |
| \(\texttt{0312}\to\texttt{0132}\) after \((23)\) | \(be\) | \(af\) | \(cd\) |
| \(\texttt{0132}\to\texttt{0312}\) after \((13)\) | \(be\) | \(cd\) | \(af\) |

The old short slots \(01,10\) and long slots \(00,11\)
are unchanged in their transported positions. The last row
is the **reverse** of the CP374 named \(\texttt{0312}\to
\texttt{0132}\) arrow, not the next outgoing arrow of the
matching cover. The whole lap has site action \((23)\);
the second lap restores the full labels. In particular old
\(d\) in the shared short \(cd\) becomes \(e\) in the actual
short \(be\). The old site-3 positive cut retaining \(d\)
becomes site 2, which retains \(e\); the untransported
site-3 positive cut retains \(b\) instead. These are actual
restrictions, not a renaming of a surviving scalar.

Transporting the ordered reads gives the same three tag
values and the same exact equation
\(\delta_L-\eta-\delta_R=0\), at the original indicated
physical caps. If one reports the transported arrow in the
opposite orientation, the comparison triple becomes
\((\delta_R,-\eta,\delta_L)\), with the two exterior caps
also interchanged; the signed relation changes only by sign.
At differing caps only form the signed sum
through the minimum of the three. The transported data
themselves keep their separate higher caps. This is not a
claim that unrelated absolute real grades coincide.

## One frozen physical reference can evade the cycle test

At the last stage the literal pair \(be\) is now the
**transported short pair**, and the old long \(be\) has
moved to \(cd\). Consider a literal frozen-left observer
which still requests the old left long reference on
physical \(be\), but otherwise preserves the two genuine
transported reads. It takes the full **literal total** of
\(be\) for the left reference, hence substitutes \(X\)
for \(\ell\). This is a distinct policy from rescaling
a reciprocal or changing the old full-pair total.

If both comparisons using the left reference make this
same mistake, the reported triple is
\[
   (0,-\delta_R,\delta_R).
\]
Its error from the true triple is
\((-\delta_L,-\delta_L,0)\), so the signed cycle equation
still holds exactly. Thus a synchronized wrong left
reference cannot be detected by the relation alone.
If **only one** of those comparisons freezes while the
other retains the true carried left reference, the signed
cycle error is \(-\delta_L\) (freeze the left-relative
comparison), or \(+\delta_L\) (freeze the long comparison).
In each case the error ranges over the whole actual \(K\)
at the common kept cap: choose genuine totals with the
independent difference \(\ell-X\) on the indicated lane
and fill the old complements. This is distinct from
the CP401 example of pairwise-compatible but unrealizable
requests; here we compare true readings on a given
physical section with a particular change of reference.

For old bad-prime orders the first such possible relative
error is at physical exponent 11 at two and 8 at three
(first caps 12 and 9). In the shifted embedded orders
the first exponents are 22 and 24, respectively
(first caps 23 and 25). More fully the two shifted
embedded supports are \(\{22,23,25\}\) and
\(\{24,27,31,34,38,41\}\); saturation gives
\(\{22,23\}\) and \(\{24,25,26,27,28,29\}\).
For example the shifted triadic highest coefficient
\(9V^9\) at exponent 41 gives a genuine mixed-reference
error through cap 42, erased by actual saturation;
position 28 can instead give an error only in the
genuine saturated relative module, not by using saturated
absolute labels on the same embedded input. These witnesses
use the actual common long reference and allowed short
adjustment; in \(F\) one may take both long marks zero and
vary the short correction.

Freezing **all** old literal word names is yet another
policy. Before any reciprocal reinterpretation, the last
row then swaps \(X,\ell\) and keeps \(r\), giving
\((-\delta_L,-\delta_R,-\eta)\). This is an involution
on these total comparisons if explicitly retyped back;
it is not the duplicate-\(X\) observer above. It puts a
long pair in an old short role and vice versa. A frozen
comparison additionally insisting on the old normalized
reciprocal is the different [CP379 typed-weight
problem](two-views-on-the-marked-return.md), not a
license to divide a finite physical pair by its weight.

## The exact joint receiver at unequal caps

Write \(\delta=\ell-X,\ \rho=r-X\), independent in \(K\)
for old \(G\), and use caps \((a,b,c)\) on the left,
long and right comparisons. The true triple and the
synchronized literal frozen-left triple are, respectively,
\[
  (\delta,\delta-\rho,\rho),\qquad (0,-\rho,\rho)
\]
with each coordinate clipped at its own cap. Denote by
\(K_t\) the physical image at cap \(t\), and put
\[
  A_*= \max(a,b),\qquad R_*=\max(b,c),\qquad
  m_*=\max(c,\min(a,b)).
\]
The exact joint image is \(K_{A_*}\oplus K_{R_*}\)
in the coordinates \((\delta,\rho)\): on the long read
subtract the frozen from the true value to recover
\(\delta\) to cap \(b\), and the frozen and right
comparisons give \(\rho\) to cap \(R_*\). Conversely
these two typed columns reconstruct both triples.
Each is realized independently in old \(G\).

With the frozen view already known, the sharp
conditional extra is the whole \(K_{A_*}\);
recording the corresponding left comparison is an
actual linear choice attaining it. At equal caps this
is exactly one missing copy of \(K\). In the reverse
direction the true view knows \(\rho\) through
\(m_*\) and may not know all the higher frozen value:
the precise remaining ambiguity is the image of
\(F_{m_*}K\) at \(R_*\). Indeed if this tail is nonzero
then \(b>\max(a,c)\); varying \(\delta=\rho\) by that
tail changes neither the true long comparison nor the
other two at their caps. Thus neither view has to
factor through the other. These are conditional image
sizes, not an asserted scalar-linear splitting of
the tails.

For old \(F\) one has \(\delta=\rho\).
The joint record is a single \(K_{\max(a,b,c)}\).
The frozen view knows the same column at \(\max(b,c)\),
and the true view at \(\max(a,c)\); any missing part is
the corresponding clipped tail. This is a statement
about the comparison tags, not recovery of the individual
long physical words, whose input rails remain separate.

A sharp fixed-linear reverse supplement is visible in the
actual highest \(9K\) context at three: take
\(a=c=41,\ b=42\). The true view then misses only the
common diagonal value at exponent 41, whereas the frozen
long comparison retains it. Conditionally one \(A=O/3\)
lane suffices. A fixed \(B\)-linear standalone auxiliary
on the declared two-lane source must keep the whole
38-to-41 diagonal chain. It must distinguish each pure
tip difference; any nonzero kernel on the chain either
is a tip or becomes a nonzero tip after multiplication
by \(w=V\). Recording that whole right comparison attains
two \(A\)-lanes. This uses the genuine highest context
with differences in \(9K\), not a splitting of the
unscaled tag onto its highest layer.

[Exact controls](../../computations/check_typed_three_way_transport_cycle.py)
verify the actual arrow and slots, both literal freezing
policies, the unequal cap receiver and phase supports.

## Supplement: a full fixed-word swap is not a carried read

Use the CP374 arrow **0123→0213**. Put \(X=\sum cd\) for the actual
short total, \(\ell=\sum be\) for its left long total, and \(r=\sum af\)
for the independent right long total. Always read full pairs, not
single words. Write \(I_k=w^kR\), \(J_4=2I_8+I_{11}\),
\(J_5=2I_{10}+I_{12}\), \(C=I_7/J_5\), \(D=I_7/J_4\),
\(K=J_4/J_5\), and \(\pi:C\to D\). Use \(w=U\) in the old
order and \(w=V\mapsto U^p\), \(V^7=6^p\), in the shifted
embedded and saturated comparisons. A phase cap \(N\) retains
exponents \(<N\); its tick \(s\) is \(1\) or \(p\). We work at
\(p=2,3\) for the unit statements below.

After the genuine lap \((12),(23),(13)\), the transported CP374
arrow is **0132→0312**. The first and second pair names exchange
(\(cd\mapsto be,\ be\mapsto cd\)); the independent \(af\) stays.
Transport preserves weights and all three marks, not the
identity of their words. The tests below instead force **all
physical pair names** to stay fixed. They are different from
freezing just one read.

### Keeping physical values, without keeping the old reciprocals

The old short \(cd\) values are now on endpoint \(be\). A frozen
long reader at \(be\) can keep both those literal values exactly when
they lie in \(I_5\). Since their sum is
in \(I_7\subset I_5\), the exact width obstruction is one
\(I_4/I_5\) on its first word, with the old CP379 phase masks.
The totals go to \((\ell,X,r)\). Coarse gluing in \(G\) survives,
but starting from \(F\) the new designated equality of long totals
holds exactly when \([X-r]=0\) in \(K\). All of \(K\) occurs:
use first words zero, \(X\in J_4\), and \(\ell=r=0\).
The three signed comparison values on the new roles are
\((-\delta_L,-\delta_R,-\eta)\) in the order
\((\delta'_L,\eta',\delta'_R)\). Their cycle still closes.
The old required zero leg \(\eta=0\) has moved to
\(\delta'_R=0\), not to the required \(\eta'=0\). Thus a
valid cycle statistic alone does not detect this role error.

### Keeping normalized values, by changing physical values

Start with the genuinely carried endpoint in the table: it puts
the values \(X\) at physical \(be\) and \(\ell\) at physical \(cd\).
Freeze the observer's original assignment of types to names, not
the data at their original pre-carriage names. Thus the frozen
observer treats endpoint \(be\) as long and endpoint \(cd\) as short.
To preserve the normalized values on those endpoint names, multiply
the carried \(X\) by \(w\) on \(be\), and move the carried
\(\ell\) down by one \(w\)-tick on \(cd\). Align signed slots by
their contributing word, without asserting unchanged pivot maps.
The downshift is an inverse on its typed ideal, not
division in the finite order: multiplication maps the reduced
\(I_4\) at cap \(M\) isomorphically to the reduced \(I_5\) at
cap \(M+s\) *as that multiplied image*, by the monic coefficient
support. Apply the same convention to the total; it is eligible
exactly when the old long total is read in the image of
\(I_8=wI_7\) (using the translated cap). Otherwise its downshift
has the exact \(I_7/I_8\) overflow, not a short total in \(I_7\).
For example at shifted \(3\) the stable overflow exponents are
\(21,28,35\) embedded and \(21,22,23\) saturated. The natural
embedded-to-saturated overflow map retains only exponent 21;
this does not assert that a forbidden downshift has become valid. We assume an eligible actual old profile
\(\ell=wL\) as known physical full totals before clipping, with
\(L\in I_7\) and the independent reference prescribed as before. The new totals are
\[
           (L,wX,r).
\]
On old \(G\), \(\pi X=\pi r=\pi(wL)\). With \(d=\pi(L-r)\)
the exact two normalized-swap coarse residuals against \(r\)
are
\[
           \bigl(\pi(L-r),\pi(wX-r)\bigr)=(d,-wd).
\]
Their image is all \(D\) in graph form: take \(X=\ell=r=wL\)
and use the unit \(1-w\). With the same cap on the two residuals,
the raw \(G\) test is exactly \(d=0\). In the uncut order
it is equivalent to \(L,X,r\in J_4\). It does not merely
ask that the two retimed long reads agree.

On old \(F\), let \(Y=[L-X]\in C\). By the old equality
\([r]=[wL]\) in \(C\), the new short coarse test and the
new long absolute test are
\[
           (d,\theta)=(\pi Y,-wY).
\]
All \(Y\in C\) are attained by \(X=\ell=r=wL\) with
\(L=(1-w)^{-1}Y\) on representatives; choose first words zero
and fill the established actual complements. The smallest
joint record recovering *both values* is their exact image,
\[
       C/(K\cap\operatorname{Ann}_C(w)),\qquad
       0\longrightarrow wK\longrightarrow
       \operatorname{im}(\pi,-w)\longrightarrow D\longrightarrow0.
\]
Distinct image values need distinct receiver labels, regardless
of linearity. On the raw-admissible fiber \(d=0\), the conditional
defect is exactly \(wK\); \(X\in J_4,\ L=\ell=r=0\) realizes
it independently. There is no linear splitting assumption.
The uncut sequence is nonsplit over the declared scalar ring at
\(3\) in all three orders:
\(w\) kills \(D\) but not the image, and its kernel \(wK\)
is itself killed by \(w\). At embedded \(2\), use \(2w\)
in the same argument: it kills \(D\) and \(wK\), but the class
of \(w^7\) (exponent \(14\)) survives multiplication by \(2w\).
The resulting class has physical exponent \(23\) in the image's
source quotient. At old and saturated \(2\),
\(wK=0\).

### Unequal caps and actual probes

On known eligible old reads with caps \(N_X,N_\ell,N_r\),
the rescaled raw reads have caps \(S'=N_\ell-s,\ L'=N_X+s,\ R'=N_r\).
Write \(a=\min(S',\max(L',R'))\), \(b=\min(L',R')\).
The comparison of the new short read with the higher long
read gives either \(d\) (independent \(af\)) or
\(\pi(L-wX)=(1+w)d\) (converted old short \(cd\), on fixed \(be\))
through \(a\).
The unit \(1+w\) preserves the physical filtration, so either
is the same vanishing test, and the retained value can be
normalized by its filtered inverse. An actual lift in the declared \(G\) receiver of the new typed
full-pair readings under those eligible translated caps is equivalent to \(d=0\) through \(a\)
and \(wd=0\) through \(b\). For old \(F\) input and new
\(F\) output replace the second test by \(\theta=0\)
through \(b\). These are the fixed-type raw lifting tests of
CP400: compare long values on their common cap, then take the
higher long value as the anchor for the short read. This
does not suppose that the lower long read supplies any value
above its own cap. Nor does it choose an eligible lift of an
unspecified old finite normalized label. For a strict countercontrol
in the shifted embedded triadic order, take old \(X=\ell=r=3V^7\)
at respective caps \((29,28,28)\). The clipped long value is
zero and can look eligible. A naive reset gives zero short at cap 25,
\(3V^8\) long at cap 32 and zero reference at cap 28; these new
reads admit a rectangular \(F\) lift. But no old eligible profile
can match the old observed coarse position 28 of \(X\): any old
long total in \(I_8\) has zero coarse class. Thus the original
eligibility guard cannot be inferred by testing the new images.

The joint \(F\) test image at these caps is the image of
\((\pi_a,-w_b)\). A monic coefficient phase \(e\) of \(C\)
is retained exactly if it belongs to \(D\) and \(e<a\), or
if \(e+s\) belongs to \(C\) and \(e+s<b\). This condition
uses the actual embedded ideal support before taking images.
It is an additive comparison image, not a decomposition of
the coefficient module into residue vector spaces. At a common
output cap, the following are the exponent thresholds (each is
visible strictly above the listed exponent).

| Order | Prime | Conditional \(wK\) | First distinct joint-output phases |
|---|---:|---|---|
| old | 2 | none | 7, 8, 9, 10 |
| old | 3 | 9 | 7, 9 |
| shifted embedded | 2 | 25 | 14, 16, 18, 20, 21, 25 |
| shifted saturated | 2 | none | 14–21 |
| shifted embedded | 3 | 27, 34, 41 | 21, 27, 28, 34, 35, 41 |
| shifted saturated | 3 | 27, 28, 29 | 21, 22, 23, 27, 28, 29 |

In shifted embedded \(3\), take \(X=\varepsilon\,9V^8\)
and \(\ell=r=0\), with nonzero
\(\varepsilon=\zeta_3-1\) in \(O/3\).
This is an actual old \(F\) section: \(X\in J_4\), and all
long residues are zero. True carriage keeps it at the short
\(be\) role and remains \(F\). The normalized fixed-word reset
has \(d=0\) and new long difference
\(\varepsilon\,9V^9\) at physical exponent \(41\). The old short cap \(39\) becomes cap \(42\) after the rescaling;
take the independent long cap \(42\) and the old eligible
\(\ell=0\) separately supplied. Both new long readings then
see the exponent-41 difference, first at cap \(42\).
It yields new \(G\), not \(F\). Genuine saturation erases
this old highest defect. Conversely saturated-only phases \(28\)
and \(29\) are realized by \(X=U^{25},U^{26}\) with other
totals zero; these do not arise from an embedded \(wK\) class.
Untyped equality of dimensions cannot identify either receiver.

[Normalized fixed-word controls](../../computations/check_normalized_fixed_word_swap.py).

[Lean frozen-receiver algebra](../../computations/formal/cp402/FrozenReceiver.lean) and [normalized-retiming algebra](../../computations/formal/cp402/NormalizedRetime.lean) check the corresponding quotient and kernel identities under their declared hypotheses, not the chart or cap realization.
