# A typed bridge from physical word sums to marked short and long rows

The two origins of a physical word in the
[common grade](tag-mixed-global-grade-record.md) are not the two
physical words of a complementary pair in the
[retimed product](retimed-generated-operation.md). Here is an
explicit comparison after retaining additional marked information.
It is additive unless a separate product is named. We do not
supply an inherited multiplication law on the CP397 word-sum
observer.

Use the actual middle-word labels
\(a,b,c,d,e,f=23,13,12,03,02,01\).
The old union \(\text{def}\cup\text{abd}\) keeps
\(\{a,b,d,e,f\}\), and the transported union
\(\text{def}\cup\text{ace}\) keeps \(\{a,c,d,e,f\}\).
In CP396 the specified comparison projects to those five
weight-two words, for example by the union of their five
literal two-positive masks. On the full 168 rows,
\(B_0^+\cup B_3^+\) alone also sees singleton source words.
Strictly retaining just the five weight-two words would kill
tied sources. These three observations are not interchangeable.

## Keep the short and long readings on each physical word

Take the actual common-grade target axes of CP396. On each
physical word \(v\) keep two totals \(A_v,B_v\), the sums of
the separately named old \(H,L\) slots over both origins and
all tags, respectively. These are names of pinned coordinates,
not a new ordering by the high/low grades of every phase.
There is an actual source-zero stage intersection where each
of these sums can vary independently on all five words.
To see this use a tie/kill pair on one H axis at each source:
at site 0 choose arm 1, at 1 choose arm 2, at 2 choose arm 1,
and at 3 choose arm 2. This forces each source to zero while
killing the designated axes. On every visible word at least
one H origin and one L origin are still free. No surjectivity
on the omitted \(c\) is asserted for this selected real-grade
stage; completion at \(c\) below takes place in the old
typed monic carrier, where it is a separate choice of lift. Place any value
in a chosen actual tag of that origin.

Declare the short value on word \(v\) to be \(s_v=w^4A_v\)
and the long value to be \(\ell_v=w^5B_v\) in the actual
monic carrier \(R\), where \(w=U\) in the old order and
\(w=V\) in a relative shifted source. The raw local word
sum \(Y_v=A_v+B_v\) is a different observation. This
weighting is additional typed data, not a consequence of
the real cutoff. Before any compatibility condition, the
image is all five revealed word coordinates of both weights
\(I_4,I_5\), with \(I_j=w^jR\).
At a fixed raw \(Y_v\), changing \(A_v\) by \(r\) and
\(B_v\) by \(-r\) changes the typed values by
\((w^4r,-w^5r)\). Thus the extra physical record is exactly
the image of \(I_4\) on each word, including its finite clipping.
Keeping \(s_v\) suffices since
\(\ell_v=w^5Y_v-ws_v\), without dividing by \(w\).
Over the old integral order these are five independent
rank-one extras; at a finite physical cap the statement is
about the actual ideal images of \(w^4\), not abstract
coefficient-depth quotients.

## What the actual equal-total conditions remember

Use [CP374's short and long marks](unsplit-long-residue-repair.md).
For the full complementary pairs \(af,be\), write \(S_1,S_2\)
for total short values and \(L_1,L_2\) for total long values.
The projected old \(G\) condition is that each lies in \(I_7\)
and they agree in \(D=I_7/J_4\).
The projected old \(F\) condition additionally identifies the
two exposed long totals in \(C=I_7/J_5\),
where \(J_4=2I_8+I_{11}\), \(J_5=2I_{10}+I_{12}\).
An already assigned old \(G\) lift to the full six words has a
third complementary pair \(cd\). Membership in \(F\) then
requires its long residue to agree as well. This is different
from asking for *some* lift of a five-word patch to \(F\).

For raw existence on the five retained words, write
\(z_P=w^5\sum_{v\in P}Y_v\) for the exposed pairs \(P=af,be\).
An old projected \(G\) lift exists exactly when both \(z_P\)
lie in \(I_7\) and their difference is in \(J_4\); for \(F\)
replace the difference condition by \(J_5+wJ_4\).
To prove sufficiency first choose equal short totals with
\((1+w)S\equiv z_{af}\bmod J_4\); this inverse is a finite
polynomial. This gives the common coarse read. For \(F\),
change one total by a member of \(J_4\) to correct the exposed
long difference modulo \(J_5\), and fill the omitted long
word to that same class. Distribute the resulting short
totals among the two exposed words and use their actual
\(I_4\) preimages to recover the normalized \(A,B\) rails.
Necessity follows from the same formulas. No selected lift
or hidden difference is determined merely by this existence
criterion.

For raw existence with a **whole independent** long
reference \(r=L_{af}\) prescribed, set
\(E_A=z_{af}-(1+w)r,\ E_B=z_{be}-(1+w)r\).
With \(r\in I_7\), an anchored \(G\) lift exists exactly
when \(E_A\in wJ_4\) and \(E_B\in J_4\); for \(F\) the
second condition becomes \(E_B\in J_5+wJ_4\).
Indeed the short totals must be \(r+k_A,r+k_B\) with
\(k_A,k_B\in J_4\), and the first equation is now
\(E_A=wk_A\) exactly. If only the class \([r]\) was
prescribed, the first condition also weakens to
\(E_A\in J_5+wJ_4\). This differs from unanchored
existence, which does not promise to reproduce a given
whole long reference.

Here \(Y\) is the normalized raw read just defined. On each
exposed pair with raw total \(Z\), one has
\[
                        w^5 Z=w S+L .
\]
Thus \(D\) is read by inverting \(1+w\) on the quotient.
That inverse is a finite polynomial since multiplication by
\(w\) is nilpotent there. It is not division by a nonunit.
For fixed \(Y\), write \(a_v=\Delta s_v\), so
\(\Delta\ell_v=-w a_v\). In the two full pairs the changes
\(P=a_a+a_f,\ Q=a_b+a_e\) must lie in \(J_4\)
and these are the only constraints for the projected \(G\)
fibre. Indeed they must start in \(I_7\) and satisfy
\((1+w)P,(1+w)Q\in J_4\), which is equivalent.
Separating a coordinate from each pair's total, the additive
difference module is
\[
          I_4^3\oplus J_4^2 .
\]
For \(F\) there is the further condition \(w(P-Q)\in J_5\),
so its difference module is
\(I_4^3\oplus J_4\oplus(J_4\cap(J_5:w))\).
These formulas refer to nonempty fibres and prescribed \(Y\),
not to solvability for all raw \(Y\). At a finite cap use the
images of these monic ideals in the actual chosen order;
multiplication and equations are there, not on abstract
same-numbered native depth reductions.

On a full pair set \(X=[S]_C,\ \ell=[L]_C\).
A raw-invisible admissible change is parametrized by \(k\in K=J_4/J_5\),
with \(\Delta X=k,\ \Delta\ell=-wk\), and relative change
\(\Delta(\ell-X)=-(1+w)k\). Hence the relative tag can lose
the whole \(K\), while the absolute long tag's ambiguity is
only \(wK\). For example in the old dyadic order \(wK=0\),
so the visible long residue is already determined by this
normalized raw combination although the relative tag is not.
In the old triadic order \(wK\) is the single degree-nine
lane. The exposed long comparison from \(Y\) therefore
knows \(L_1-L_2\) only modulo \(wJ_4+J_5\).
A sharp old triadic example keeps the raw \(Y\) and the long
reference on \(af\) at zero, and changes \(A_b\) by \(U^4\)
and \(B_b\) by \(-U^4\). It changes the short total by
\(U^8\) and the long total by \(-U^9\), remaining in \(G\)
but breaking the exposed \(F\) comparison. It is first
visible as a long residue at physical cap ten.

The long reference on a revealed full pair does not by itself
specify the hidden \(cd\) mark of an already assigned lift.
Change the word \(c\) at long weight only by
\(j=U^{11}\) at two or \(j=2U^8\) at three. This preserves
the revealed coordinates and the common coarse \(G\) condition
but is nonzero modulo \(J_5\) (first physical cap twelve or nine,
respectively). Thus an independently assigned hidden
long discrepancy in \(K\) is necessary for that membership
test. Under \((23)\), \(b,c\) and \(d,e\) exchange, while
\(a,f\) stay fixed. The hidden \(cd\) pair becomes \(be\),
and the recipient \(c\) becomes \(b\). Carrying the mask
keeps it hidden; freezing the old mask does not.
This uses the genuine carried word map, not a renaming of
one of the two origins.

For example with the full \(af\) long reference
independently fixed on the five-word mask, the remaining
long-comparison fibre in \(G\) is exactly
\(wK\oplus K\): the first component is the exposed \(be\)
discrepancy via a raw-invisible \(k\); the second is the
independently hidden \(cd\) discrepancy from the omitted
word. In an \(F\) fibre over a fixed common absolute
long tag, the relative \(be\) ambiguity instead is exactly
\(\ker(w:K\to K)\), since the comparison on \(w k\)
must remain zero. Recovering a short total class, not merely
another absolute long comparison, removes that ambiguity.
The restriction on the extra five per-word records stated
above is important: that cost applies to unrestricted typed visible
values. Already supplying both long \(af\) values further cuts the
raw-fixed difference at \(a,f\) to \(H\oplus(H\cap J_4)\),
where \(H=I_4\cap\operatorname{Ann}(w)\) in the physical
coefficient quotient: each change on \(a,f\) lies in \(H\)
and their sum in \(J_4\). The other three coordinates contribute
\(I_4^2\oplus J_4\) for \(G\). For \(F\) the last summand is
\(J_4\cap(J_5:w)\). Fixing only the long total instead of its
two values leaves one \(I_4\) degree of freedom on \(af\) in
place of \(H\). Thus the minimal unrestricted read is not a
claim that a separately supplied old reference is redundant.

If the common absolute tag is allowed to vary, repeat the
same \(k\) variation in both exposed pairs and the third
pair using its hidden endpoint; this preserves the common
long value condition of \(F\). These comparisons use
the actual retained long reference and one common physical
cut, not differently truncated rails.

For the shifted embedded dyadic order, the surviving \(K\)
lanes are at \(U\)-exponents 22, 23 and 25, and \(wK\) has
only exponent 25. Saturation keeps 22 and 23 but its
\(wK\) is zero. At three the shifted embedded
\(wK\) exponents are 27, 34 and 41; in the saturated
comparison they are 27, 28 and 29. This gives different
absolute and relative losses, not a same-ring scalar
identification.

## An additive placement does not transfer a product

For an explicit old marked example, the signed short section
\(U^4(e_d-e_c)\) and the signed long section \(U^5(e_d-e_c)\)
are both valid compatible inputs (all totals zero).
Under the normalized word read on the five-word mask both
give \(Y_d=1\) and the other visible coordinates zero.
Multiplying each by the same short section **in the old
typed algebra** gives different records: the first gives the
short product \(U^8(e_d+e_c)\) and the second zero.
Their visible \(d\) values already differ at physical cap nine,
including at both bad primes. This is a failure of descent of
that specified typed product through the normalized raw record.
It is not a definition of a product on CP397.

The failure can even be seen with the raw record and
all of the input tags fixed. Start with a signed short
\(w^4(e_b-e_e)\) on \(be\) and its opposite long
\(-w^5(e_b-e_e)\), zero on the other pairs.
The normalized raw values and every input total are zero,
including the full long \(af\) reference. At old two, use
as second factor the section putting a common \(w^7\) on
the second slot of every pair, in both widths. Their product
has short \(be\) total \(-w^{11}\) and long total \(w^{12}\).
It therefore has relative tag \(+[w^{11}]\) at cap 12,
unlike the zero product. This witness can use the actual pinned
\(b\) target of \((1,3;0,2)\) and \(e\) target of
\((0,2;1,3)\), with the overflow's second endpoints \(f,e,d\)
on their surviving named rows. On its one nonzero output word the
normalized short and long values are \(-w^7,+w^7\).
Thus the **output** normalized raw read also agrees with the
zero product, while its relative tag does not. At old three or in the shifted
embedded bad-prime orders, square the same mixed signed
input: the short total is \(2w^8\); the long total \(2w^{10}\)
is in \(J_5\). The tag is nonzero at old three cap 9,
shifted two cap 24, and shifted three cap 25, respectively.
The relative-tag distinction is an output effect,
not a failure of the input to satisfy the declared old
equal-total restrictions.

There is also a cutoff check on the frozen carried mask.
Under \((23)\), the short pair \(be\) is carried to \(cd\),
of which the frozen old mask keeps just \(d\).
The old dyadic witness \(U^{11}\) on \(c\) from a signed
factor and a common-total factor is invisible in that read,
yet its relative tag is nonzero. Positive carried short
retiming is a different experiment: the missing difference
of a genuine full short product pair lies in \(I_{11}\);
a further \(w\)-tick sends it into \(I_{12}\subset J_5\).
For those positively retimed products the frozen singleton
**at its separately retained short weight** determines the relative
read. The mixed sum of short and long values is not that reading,
and the typed singleton still does not recover the raw omitted word.

[Exact controls](../../computations/check_marked_product_physical_bridge.py)
verify the actual placement, the prime-specific monic masks and
the carried word substitution.
