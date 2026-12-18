# The actual rank-five bipolar phase before branch selection

This uses the **specific** integral matrix \(F\), genuine signed actions, and paired receivers \((\lambda,v)\) of the rank-five detector in [the paired proof](price-followup/paired-bipolar-rank-five-detector.md). The common repaired scalar result in that proof is retained. Here the question is what one can inherit on the cheaper, generally nonfree old native module and on its **actual intrinsic dual**. The old unweighted receiver on the repaired chart is not identified with a reset free dual of a different old lattice.

At a base prime \(\ell\), put \(B=\mathbf Z_\ell[z]/(z^N-\ell)\), \(S=B[x,y]/(x^{dM}-z,y^{dL}-z)\) with \((M,L)=1\), \(X=x^M,Y=y^L,\eta=Y/X\). Select \(X=Y=U=w^{ML}\), \(w^{dMLN}=\ell\), giving the selected actual order \(T=\mathbf Z_\ell[w^L,w^M]\). Write \(q=\eta^a\), \(0<a<d\), for the physical/helper anchor ratio of the actual weighted model. Set
\[
 c_2=a(d-a),\qquad c_3=a_*(2d-3a_*),\quad a_*=\min(a,d-a),
\]
and
\[
 \delta=a_*,\qquad
 \delta_3=d-\max \operatorname{gap}(0,a,2a)
\]
where the gaps are circular. These are scalar phase distances; the corresponding normalized root ideal is \(U^\delta\) or \(U^{\delta_3}\).

## 1. Least pre-branch module for the actual rank-five phase

Use the paired proof's physical-major order, with each five-column group consisting of tag 0, tag 1, tag 2, helper 0, helper 1. Remove the common diagonal gauge \(D_q=\operatorname{diag}(q,1)\) on the physical middle and on the two-dimensional helper (but on none of the three literal tags). The unchanged old Cartesian axes are then in three weight groups \(S,q^{-1}S,q^{-2}S\) on the respective indices
\[
 G_0=(5,6,7,9),\qquad G_1=(0,1,2,4,8),\qquad G_2=(3),
\]
numbered from zero. Let \(M_j\subset\mathbf Z^{10}\) be the actual invariant integer orbit submodule of the axes \(G_j\) under the two stated signed action generators and \(F,F^{-1}\). Direct integer HNF gives exactly
\[
\begin{split}
 M_0&=\{u:u_4-u_8\equiv0\bmod3\},\\
 M_1&=\mathbf Z^{10},\\
 M_2&=\{u:u_4-u_8=0,\ 
                  u_0-2u_1+u_2+u_5+u_6-2u_7=0\}.
\end{split}
\tag{1}
\]
The two defining exact rows for \(M_2\) are independent primitive rows with unit minor on columns 0 and 4. For a finite certificate, close the indicated axis columns under the four integer generators; (1) is reached after respectively one, one, and two closure steps, and the next step fixes each lattice. The accompanying checker independently verifies the stabilizations and compares the stated defining rows to the resulting primitive kernel lattices. The resulting integer basis certifies this computation at every \(\ell\), not merely as a generic representation decomposition.

It follows that the least **module** containing the old rank-ten physical/private register and carrying these exact actions (without asking it to stay free) is, in the gauge-removed coordinates,
\[
                 \mathcal L=S M_0+q^{-1}S M_1+q^{-2}S M_2 .
\tag{2}
\]
Indeed each orbit of old weighted axes is forced and the sum is stable. Extend the actual primitive ordered basis of \(M_2\) by the axes \(e_0,e_4\); this is unimodular since its only missing pivot rows were those two, equivalently by the unit minor above. In this basis (2) is the explicit direct sum of
\[
 \underbrace{I_3,\ldots,I_3}_{8},\quad I_2,\quad 3S+q^{-1}S,\qquad
          I_3=S+q^{-1}S+q^{-2}S,\quad I_2=S+q^{-1}S .
\tag{3}
\]
Here \(M_2\subseteq\ker(u_4-u_8)\subset M_0\) explains the last arithmetic factor; no rational splitting with a hidden inverse of 3 was used.

In the \(B[X]\)-basis by sectors \(X^j\eta^j\), a translate \(q^{-i}S\) starts at exponent \([j+ia]_d\). Summing the decrease from \(j\) in \(I_2\) gives \(c_2\); for \(I_3\) it gives \(c_3=(d^2-\sum g_r^2)/2\) for the circular gaps of \((0,a,2a)\). In the last slot of (3) the minimum is an \(I_2\) minimum at \(\ell\ne3\), but at \(\ell=3\) the exponent is \([j+a]_d\): the other option is \(j+dN\), never smaller. Summing these actual sector volumes against the old lattice (whose ten shifted sectors each have the same total volume as \(S\)) gives elementary full-Cartesian colength
\[
 ML\begin{cases}
     8c_3+2c_2,&\ell\ne3,\\
     8c_3+c_2,&\ell=3 .
   \end{cases}
\]
All old slots have exponent at most \(d-1\); the new module is contained in the whole unweighted \(B[X]\)-sector lattice, so multiplication by \(\ell=X^{dN}\) lands in the old module and the quotient is elementary. The normalization rank is \(10d^2MLN\). The formula concerns the exact given rank-five \(F\) (and inverse) and actual anchor pair; it is not a minimal price among different rank-five phase matrices, nor a projective factorwise repair.

## 2. Selected primal and intrinsic dual behave differently

Every slot in (3) has selected **image** equal to \(T\): \(q^{-1}\) becomes 1, even in the last slot at the prime 3. Thus there is zero selected **primal ambient** index relative to the old free Cartesian register, though the full Cartier colength above is nonzero and the modules need not base-change injectively. The actual primitive tag receiver of the paired proof sees \(I_3\) in each of its two physical slots in the gauge-removed frame: the projection of each \(M_i\) onto its tag-0 axes \(0,5\) is onto (among the displayed primitive basis columns). The genuine typed receiver on the full hull therefore also has full selected image, without that implying an old free scalar receiver is integral on the hull.

The actual dual before branch is \(\operatorname{Hom}_S(\mathcal L,S)\), as a fractional submodule of its generic evaluation dual. It is not the reset dual of the selected full \(T^{10}\). On the adapted coordinates its three coefficient kinds are
\[
 S\cap qS\cap q^2 S,\qquad S\cap qS,\qquad (1/3)S\cap qS .
\]
Their selected images are \(U^{\delta_3}T,\ U^\delta T,\ U^\delta T\) when \(\ell\ne3\). At 3 the last image is \(T\) because \(3qS\subset S\). These are actual before-branch dual functionals: in each sector one imposes the maximum, not the minimum, of the indicated old exponent thresholds. Minimizing those maxima on \(\eta=1\) gives the displayed circular distances.

Now apply the **actual paired intrinsic-dual** receiver from the original rank-five proof, not an arbitrary new source or pairing. In the adapted dual basis its off reading has unit separate copies of the physical output axes among the first eight columns; the last two columns read \((1,1)\) and \(-(1,1)\). The same statement holds on: the integer row matrix with \(F^{-t}\) has unit separate axes among its first eight columns, and the last two columns still give those same vectors. Thus on the full selected image of the **cheap true native dual**, off and on both have the exact image
\[
 U^{\delta_3}T^2+ \begin{cases}
        U^\delta T(1,1),&\ell\ne3,\\
        T(1,1),&\ell=3 .
      \end{cases}
\tag{4}
\]
In particular the rooted weights are \((\delta,\delta_3)\) away from 3 and \((0,\delta_3)\) at 3. For \(d=7,a=3\) they are \((3,4)\) at 2 and \((0,4)\) at 3; both are genuinely nonprimitive. This calculation is on the full old intrinsic-dual ambient, so a marked source inside it cannot supply a missing primitive axis. The obstruction is not an alleged contradiction of the rank-five paired proof: that proof works on the **common repaired free** chart, transports the specified evaluated dual of its restricted source, and does not identify this cheaper native dual with that reset dual. An equal abstract selected primal rank is insufficient for the claimed paired preservation on the cheap hull. To keep the exact new paired receiver one can use the typed image (4), or pay a genuine dual/ambient repair and keep the old marked comparison separate.

These calculations remain valid with the original free cyclotomic coefficient/fill registers, and after literal root refinements preserving the actual weighted axes: the integer orbit presentation and paired row identities base-change, while the root residue distances scale in the inherited coordinate chart. They do not give a new covariance or imply that a passive observer would create the same branch label. On the nonlinear ninth flag's actual lowest grade the displayed block is a direct summand, so this cheap paired obstruction is visible within that grade without changing any other nonlinear cutoff.

For comparison with the actual retained section's **evaluation-dual** after the common scalar reference change, keep its one retained \(q\) coefficient line fixed. In the checked \(d=7\) example the common repair sends the cheap old physical ambient to \(U^4W\), and the true section in that repaired reference has weights \((5,7)\). Its evaluation-dual is typed in the ambient \(U^{-7}W^\vee\) and has normalized weights \((0,2)\) there. The full cheap old native dual receiver (4), in that very same fractional normalization, instead adds the shift \(7-4=3\) to its weights. Its exact full receiver weights are \((6,7)\) at 2 and \((3,7)\) at 3. Thus even allowing the entire cheap old dual cannot supply the specified paired off or on image in the actual retained section-dual. This comparison uses the original/reference scaling and does not replace the restricted source's evaluation-dual by a separately projected old native annihilator.
