# Additive-fold compatibility defects: graphical shape, restriction, and composition

The physical local \(K_4\) calculation [distinguishes duplication from additive folding](frozen-m-local-walsh-alphabet-folds.md). Even after retaining the exact component-count matrices, there are three different compatibility questions: whether the pushed image is again a graph-equality submodule, whether folding commutes with literal restrictions, and how arithmetic torsion behaves under two folds. They have distinct answers inside the existing exact numerical 207 local block. Everything below is about its actual integral modules or pure higher-slot comparisons; none of it asserts real covariance transfer.

## A primitive fold image need not be graphical

For the fold count matrix \(C\), put an equivalence on target coordinates with identical rows of \(C\). Any graph-equality equations holding on all columns of \(C\) join only such coordinates, and all such equality equations hold. Therefore the saturated image is a coordinate equality submodule iff
\[
        \operatorname{rank} C=\#\{\text{distinct rows of }C\}.
\]
The unsaturated integral image itself is a graph module iff this condition holds and all nonzero Smith factors are 1. In \(K_4\), among the 960 labelled graph/fold pairs there are 268 primitive graphical images, 252 nonprimitive images with graphical saturation, and **440 primitive but nongraphical** images (even over \(\mathbb Q\)). For example, fold the connected four-slot module with fiber sizes \(2,1,1\); the image has primitive direction \((2,1,1)\), which is not an equality submodule. This is separate from failure of descent of the original mark.

All four-slot nonsaturated images have graphical saturation. One can see this without enumeration. If the target has four rows, they are singleton rows of count one, and any rank image is primitive. If it has three rows, nonprimitive rank two can only have total row sizes \(2,1,1\); the two unit rows must coincide, because otherwise they give a unit minor. For rank one, any nonprimitive vector has common divisor at least two in the count entries, so with total four all nonzero row prototypes must coincide. The remaining ranks/row counts are automatically graphical. Starting at five slots the two defects can occur together: components of sizes two and three with fold count rows \((2,0),(0,1),(0,2)\) give a rank-two nongraphical subspace and Smith factor 2.

## The exact fold/restriction square can fail before torsion

Fix a literal subset \(J\) of target fibers. Let \(S=f^{-1}(J)\), so this is not an ambiguous restriction that slices a fiber. Write \(A=C_{J,*}\), \(B=C_{J^c,*}\). The two operations produce submodules of \(R^J\),
\[
 \begin{aligned}
    f_*(W_G\cap R^S)&=\big\langle A_{*,K}:K\subset S\big\rangle,\\
    (f_* W_G)\cap R^J&=A(\ker B).
 \end{aligned}
\]
The second side can use cancellations between components outside \(S\); the first side cannot use any coefficient on a component meeting the complement at all. For example, with components \(01,23\), fold into fibers \(\{0\}\mid\{1,2,3\}\) and retain only the first. The first side is zero while the second is \(2\mathbb Z\), because the outer coefficient equation is \(a+2b=0\). This is an actual failure of commuting push and restriction even on a union of whole literal fibers.

Of all 6,016 labelled four-slot graph/fold/subset cases, 5,788 commute and 228 have defect isomorphic to \(\mathbb Z\). There is no finite torsion in that relative defect in four slots. Indeed extra nonzero image requires a crossing component and at least one other component meeting the discarded side to cancel it. This already uses at least three vertices, so if any completely retained component exists, it uses at most one vertex and contributes a primitive coordinate direction. Thus the quotient by the image of completely retained components is torsion-free. There can be at most two crossing components and, if there are two, their discarded-rank equation already costs at least one independent coefficient; the free defect rank is at most one. At five slots the first finite defect is possible: take components \(01,23,4\), fold into \(\{0,1,2\}\mid\{3,4\}\) and retain the first. Then
\[
          A=(2,1,0),\qquad B=(0,1,1),
          \qquad f_*(W_G\cap R^S)=2\mathbb Z
                  \ \subset\  A(\ker B)=\mathbb Z .
\]
This distinction between fourth- and fifth-slot obstructions is for the graphic equality arrangement and additive folds, not for general noncommuting shtuka flags.

## Composition needs the old charge and the intermediate kernel

For a lattice \(L\) define \(A=f_*L\), \(A^\mathrm{sat}=(A\otimes\mathbb Q)\cap\mathbb Z^T\). For a later fold \(g\) put \(B=g_*A\), \(B'=g_*A^\mathrm{sat}\), and \(K=\ker(g_*|_{A^\mathrm{sat}})\). Then
\[
 0\longrightarrow (A+K)/A \longrightarrow A^\mathrm{sat}/A
           \longrightarrow B'/B\longrightarrow0,\qquad
 0\longrightarrow B'/B \longrightarrow B^\mathrm{sat}/B
           \longrightarrow B^\mathrm{sat}/B'\longrightarrow0 .
\]
The first is the induced surjection by \(g_*\) with its evident kernel; the second is the nested subgroup quotient. Since \(B'^\mathrm{sat}=B^\mathrm{sat}\) (their rational spans agree), taking saturated images twice gives the correct final rational lattice but may discard a genuinely surviving finite arithmetic charge. Nor can intermediate prime charges just be added: for components \(01,2,3\) the first fold to these three fibers gives image \(\operatorname{diag}(2,1,1)\); the subsequent collapse gives image \(\mathbb Z\) and kills the first dyadic defect. Conversely a connected four-block folded with fiber sizes \(3,1\) first has primitive image, and the later collapse creates \(4\mathbb Z\). These identities give exact charge-preserving data to retain in a folded atlas.

The checker enumerates both the partition and labelled graph cases. It computes the integer kernel using unimodular Smith transformations, uses Hermite form for the image lattices, and computes the exact relative Smith quotient rather than comparing rational ranks alone. Run `python scattering-check/check_local_walsh_fold_restriction_composition.py`.
