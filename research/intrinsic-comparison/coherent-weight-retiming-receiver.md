# Retiming both weight layers of the coherent five-word cut

Use the actual positive masks **def** and **abd** in the
[two-mask graph](two-mask-optimizer-gluing.md). Their union exposes the entire
pairs \(af,be\) at each weight and \(d\) at both weights in \(cd\).
Here **coherent** means reduction of the original arithmetic shape, not the
fresh finite replacement of \(H=0\) by \(2H=0\). Nor is a differential
retiming the literal site return of the [marked triangle](two-views-on-the-marked-return.md).

Write \(w=U\) in the old order and \(w=V\mapsto U^p\) in the
[changed source](relative-twisted-monic-order.md). Put \(s=1\) or \(s=p\),
respectively. Work in the old or shifted saturated coefficient order, or in
the actual embedded order (equivalently the native order with its inherited
cutoff). Let \(F_n=R\cap U^nT\) in the embedding, or its inverse image
natively, and \(I_k(n)\) be the actual image of \(I_k=w^kR\) at cutoff
\(F_n\). Empty layers are zero. Multiplication by \(w^a\) identifies
\(I_k(N)\) with the image of \(w^aI_k\) at cutoff \(N+sa\). This is an
isomorphism onto the **typed image**; its reciprocal value lies in the
appropriate coefficient quotient by the multiplication annihilator. No
division in a finite carrier, and no plain native modulo-\(p^h\) substitution
for the inherited phase, is intended.

## Overlap and high master

Set \(L_s=N+sa,\ L_l=N+sb\); multiply the entire short layer by \(w^a\)
and the entire long layer by \(w^b\). Retain them at their respective cutoffs.
The original coherent section has free parameters \(B,d_4,e_4,f_4,e_5\)
in \(I_7,I_4,I_4,I_4,I_5\) at \(N\). Put \(S_4=e_4+f_4\),
\(S_5=e_5+f_5\) and \(\eta=1+w^2\); its two equations are
\[
 d_5=2\eta B-w^2d_4,\qquad S_5=\eta B-w^2S_4.
\]
The retimed full-pair totals are \(w^aB,w^bB\). Their **common overlap**
at \(\min(L_s,L_l)\) has exact obstruction, using the long total as reference,
\[
 (w^a-w^b)B,\quad (w^a-w^b)w^2d_4,\quad (w^a-w^b)w^2S_4.
\]
These are the total difference and the two independent coherent residuals.
For \(a\ne b\), after removing the common shift, multiplication by
\(\pm(1-w^{|a-b|})\) is a unit at 2 or 3. Thus the exact additive
obstruction receiver is \(I_7(N)\oplus I_6(N)^2\); all entries occur
independently. For \(a=b\) there is no obstruction.

A **high master lift** is a genuine coherent shape at \(\max(L_s,L_l)\)
that reproduces both literal, separately received layers, staying in their
multiplied typed ideals. The higher complete pairs already prescribe its
actual total. This is stronger than comparing only at the common overlap.

* **Short deeper (\(a>b\)).** The overlap test already suffices. Use the
  higher short total \(w^aB\) and its three known short coordinates in the two
  displayed equations. Choose a lift of the lower \(e_5\), and solve for
  \(d_5,f_5\) and the partners. All outputs lie in the prescribed long rail;
  the overlap obstruction is exactly their failure to agree with its supplied
  reductions.
* **Long deeper (\(b>a\)).** The higher long layer pins \(w^bB\) and requires
  \(w^2d_4'=w^{b+2}d_4,\ w^2S_4'=w^{b+2}S_4\) at \(L_l\). The lower short
  prescriptions can therefore differ from \(w^bd_4,w^bS_4\) only by reductions
  of the **higher** kernel of multiplication by \(w^2\). That kernel is cut
  at \(L_l-2s\) in the short rail. Set \(N_*=\min(N,N+s(b-a-2))\).
  The exact high-master obstruction is
  \[
               I_7(N)\oplus I_4(N_*)^2.
  \]
  Given a vanishing obstruction, choose the higher short \(d_4',S_4'\)
  in the just-prescribed congruences, choose a lift of \(e_4'\), and fill
  the partners using \(w^b B\). Conversely the displayed higher equations
  force every obstruction to vanish. The free \(B,d_4,S_4\) and the unit
  \(1-w^{b-a}\) give surjectivity of the obstruction. The natural comparison
  to the overlap forgets the short layers in \([N-2s,N_*)\), subject to
  the physical support of \(I_4\).

This is the universal *additive obstruction* quotient (kernel exactly the
existence of a master), not a claim that a binary decision needs that many
labels. The pair of separately retimed reads is itself faithful on the
original coherent section, by the typed rail isomorphisms; the obstruction
receiver is not a replacement for those data. Over a local coefficient
factor, the short master-to-overlap quotient does not split linearly when
both head and tail are live: its domain is a cyclic module over a local
ring, so it admits no nontrivial idempotent splitting. Coefficient factors
are handled separately; the monic supports occur in each. Thus an arbitrary
conditional label of the kernel need not be a separate linear summand.

## Restoring a discarded short read is a different task

Now retime *only* the short rail by \(w\), but truncate **both** physical
outputs at the old common cutoff \(N\), instead of using the translated
short cutoff. The long complete pairs retain \(B\) and \(e_5\). In the
original coherent section set \(K_4=I_4(N)[w]\), the kernel of
multiplication by \(w\). The exact forgotten module is
\[
                             K_4^3
\]
on \(d_4,e_4,f_4\), independently: both long equations already depend only
on \(w^2\) times these coordinates and cannot see any part of \(K_4\).
Its physical support on each short coordinate is
\([N-s,N)\cap(4s+\langle s,7\rangle)\) in the embedded model and the
analogous uninterrupted window above \(4s\) in saturation. A conditional
augmentation restoring each fibre needs exactly \(|K_4|^3\) labels; for
just the marked \(d\) short coordinate it needs \(|K_4|\).

A **standalone fixed linear** augmentation is more expensive: if it is
jointly faithful with that common-cap observation, its restriction to the
original short \(I_4(N)^3\) summand (set \(B=e_5=0\)) is injective. Every
nonzero submodule of that summand meets \(K_4^3\), by repeatedly applying
nilpotent \(w\). Thus observing the original short coordinates attains
its minimum image size \(|I_4(N)|^3\); no splitting choice is hidden in the
conditional labels. Alternatively the genuinely translated cutoff \(N+s\)
restores all the short data without an extra standalone register. If
raising just this cap and a layer is lost, the exact smallest cap is one
more than \(s\) plus the largest live short source exponent below \(N\).
This discarded-read question is unrelated to the high-master obstruction:
a fully retained translated read can itself fail to have a coherent master.

## Exact cutoffs and hostile edge

For the reverse one tick \((a,b)=(0,1)\) the extra window is
\([N-2s,N-s)\) on each independent short residual. In the actual embedded
order the support of \(I_k\) is \(sk+\langle s,7\rangle\). Its length below
cutoff \(n\), per coefficient lane, is
\[
 \ell_k(n)=\sum_{j=0}^6\max(0,\lceil(n-s(k+j))/7\rceil);
\]
saturation instead gives \(\max(0,n-sk)\). These formulas apply to every
fractional tick. At \(N=7h\) the extra lengths **per short residual** are

| Prime | Embedded | Saturated |
| --- | --- | --- |
| 2 | 0 at \(h=1\), 1 at \(h=2\), 2 from \(h=3\) | 0 at \(h=1\), 2 from \(h=2\) |
| 3 | 0 through \(h=2\), 1 at \(h=3\), 2 at \(h=4\), 3 from \(h=5\) | 0 through \(h=2\), 3 from \(h=3\) |

The corresponding old window has one live layer for every integer \(h\ge1\).
For the earliest old example set \(B=0,d_4=U^4,d_5=-U^6\) and give \(c\)
the opposite values, with the other words zero. At \(N=6\) the retimed long
layer is zero at cutoff \(7\), and the overlap is coherent. But a master at
\(7\) would require \(U^2d_4'=0\bmod U^7\), impossible with the supplied
\(d_4'=U^4\bmod U^6\). The genuine shifted versions take \(d_4=w^4\),
\(d_5=-w^6\) at \(N=5s+1\), hence cutoff \(6s+1\) on the long read. The named
word is the old short \(d\) in the \(cd\) pair (chart 0123, short slot 10),
not a stationary identification with its other weight. These are first
fractional failures, not equal-prime-depth swaps of the two marks.

The counts compare inherited physical cutoffs before saturation. At 2 or 3
the relevant embedded gaps are respectively \(\{1,3,5\}\) and
\(\{1,2,4,5,8,11\}\) translated by the start of each carrier; they are not
a free replacement of the native coefficient lattice. No Frobenius or
all-prime completion follows from the receiver.

[Exact controls](../../computations/check_coherent_weight_retiming_receiver.py)
check the actual named placements, one-tick and longer-cut ideal comparisons,
and the hostile edge witnesses independently of fractional rounding.
