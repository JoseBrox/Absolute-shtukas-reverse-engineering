# The return time of the relative Adams map on higher foreign orbits

On the actual higher triadic refinements at 2, the relative Adams map need not preserve an individually named foreign orbit when the coefficients and geometric marks are fixed. The exact return time depends on the fixed coefficient residue degree. Once the orbit returns, its coefficient action is a generator of its unramified deck group and its integral width repair is unchanged. The sign-by-width charge descends on the actual orbit; the trace ignores all but one of the common sign-residue directions.

## 1. The actual orbit and both width charts

Use the [CP-361 principal old residue and its genuine refinements](mixed-marked-orbit-carry-rank.md#the-first-nonsplit-step-on-the-actual-principal-branch), the [CP-355 foreign receiver](double-tagged-hecke-carry-and-foreign-frobenius.md#3-sharp-frobenius-price-on-the-full-linked-foreign-two-jet-chart), and the [CP-363 first nonsplit comparison](actual-cubic-orbit-sign-width-descent.md). Keep the original CP-351 sign ideals \((4,W_2,R-sq)\) on the dyadic/geometry factor, \(s=\pm\), as in the [CP-362 sign-width comparison](actual-sign-width-depth-image.md).

The original marked residue field is \(\mathbb F_4\). More generally use a fixed finite unramified coefficient enlargement \(O_f\) with residue field \(k_f=\mathbb F_{2^f}\), where \(f\) is even. This is the named coefficient ring of the chart under consideration, and the relative operation is extended by the identity on it and on the fixed geometry. In particular this is not an extension that applies Frobenius to the newly fixed constants. The actual old foreign residue is \(1\) at height one. After \(\ell\) literal triadic refinements, \(T_{\mathrm{old}}=T^{3^\ell}\), so retain the two actual factors
\[
  F=T^{3^{\ell+1}}-3,\qquad G=T^{3^\ell}-3.
\]
Let \(v=2\) or 1 for the width of \(G\); the width of \(F\) remains two. Choose a foreign closed orbit \(\Omega\) of a root \(\xi\) of exact order \(3^m\), with \(1\le m\le\ell\). Such roots occur in both factors on the old principal residue. Use the same orbit at both widths. Set
\[
 g=2\cdot3^{m-1},\qquad r=\gcd(f,g),\qquad M=g/r,\qquad
 u=\min\{m,1+v_3(f)\}.
\]
The order of 2 modulo \(3^m\) is \(g\): \(2\) has order two modulo 3 and \(v_3(2^{2\cdot3^j}-1)=j+1\) by repeatedly factoring a difference of cubes. Hence the \(2^f\)-orbit has size \(M=3^{m-u}\). Also \(v_3(2^f-1)=1+v_3(f)\), since \(f\) is even. Thus \(\lambda=\xi^M\) is an actual primitive \(3^u\)-th root in \(O_f\). The orbit polynomial is \(h_\lambda(T)=T^M-\lambda\): all its roots have the required order, its residue has an orbit of size \(M\), and its degree is \(M\). Write
\[
 D_\Omega=O_f[\xi],\qquad \xi^M=\lambda .
\]
This is the unramified degree-\(M\) coefficient algebra, with basis \(1,\xi,\ldots,\xi^{M-1}\), not a product of \(M\) copies on the original ring.

Put \(a=a_{\ell+1}\), \(b=a_\ell=a^3\), where \(a_s^{3^s}=3,\ a_s\equiv1\bmod2\), and \(\delta=b-a\). The same odd-power calculation as in CP-361 gives \(v_2(\delta)=3\). On the chosen summand the substitution \(T=\xi(a+X)\) gives the actual isomorphism
\[
   \left(O_f[T]/(F^2G^v)\right)_\Omega
       \simeq D_\Omega[X]/\bigl(X^2(X-\delta)^v\bigr).                  \tag{1}
\]
Indeed \(\xi^{3^\ell}=1\), \(F\) vanishes along \(X=0\), \(G\) along \(X=\delta\), and all other residue factors are units in the displayed local chart. Both sides are free of rank \(M(2+v)\) over \(O_f\). Modulo 2, the image of \(h_\lambda(T)\) is
\(\bar\lambda((1+X)^M-1)\), which is \(X\) times a unit because \(M\) is odd. A polynomial not divisible by the residual \(h_\lambda\) has unit image. The residue map thus has kernel precisely \(h_\lambda^{2+v}\), and (1) follows by the unit determinant. The same normalization identifies the two marked separated receivers and the literal width arrow \(\eta\mapsto0\) on their first jets. In particular there is no ambient variable identification with the native dyadic carry.

## 2. Exact orbit return and the unchanged minimal repair

The scalar part of the one-step relative operation on a pure receiver is \(T\mapsto a_s^{-1}T^2\). It is tensored with the identity on \(O_f\) and the geometry, and with the genuine \(A_2\) on the separate [Chapter 65 Witt factor](../../manuscript/65-witt-frobenius.md). On residue points it squares the actual foreign root; it does not square the fixed constants. After \(t\) steps the orbit at \(\lambda\) is sent to the orbit at \(\lambda^{2^t}\), so the least positive return of the orbit is
\[
               t=r=\operatorname{ord}_{3^u}(2)=\gcd(f,g).            \tag{2}
\]
Equivalently the \(2^f\)-orbits of primitive \(3^m\)-th roots are the cosets of \(\langle2^f\rangle\) in the cyclic group \(\langle2\rangle\) modulo \(3^m\). If the selected label has not returned, the wrong orbit equation has residual error \(\bar\lambda^{2^t}-\bar\lambda\ne0\), a unit. Thus a change to the nilpotent part of a candidate map cannot return the orbit earlier. An individual split root returns only after \(g\) steps. Returning a union of orbits without fixing the constituent labels is a weaker condition.

In the algebra direction the typed step is \(D_{\lambda^2}\to D_\lambda\), \(\xi_{\lambda^2}\mapsto\xi_\lambda^2\). On single-orbit return the coefficient action is \(\xi\mapsto\xi^{2^r}\), a generator of the degree-\(M\) deck group: for the deck Frobenius \(\tau:\xi\mapsto\xi^{2^f}\), it is \(\tau^\nu\), where \(f\nu\equiv r\bmod g\). Since \(f/r\) is prime to \(M\), \(\nu\) is a unit modulo \(M\) whenever \(M>1\). These actions keep the marked sign label and the width-lowering arrow. They are typed pullbacks, not an absolute Frobenius on the marked whole chart.

On the normalized first jets the \(t\)-step operation fixes the two centers and multiplies both jets by \(2^t\). This follows by composing the pure receiver substitutions, which gives \(a_s^{1-2^t}T^{2^t}\), then dividing by the transported \(\xi^{2^t}\). In the normalized pair write \(U_{\rm norm}=C+N\), with \(C=(0,\delta)\) and \(N=(\varepsilon,\eta)\). At the internal return,
\[
       \Phi^r(U_{\rm norm})-U_{\rm norm}=(2^r-1)N .
\]
Since \(2^r-1\) is odd, every stable intermediate integral order contains \(N\); conversely adjoining \(N\) is sufficient by the formulas on \(C,N\). Thus the minimal integral repair is the original \(D_\Omega[U_{\rm norm},N]\), and the same holds after lowering \(G\). If retaining the entire cycle under a one-step operation, the identical necessity applies using each incoming typed arrow. This proves an operator return constraint on named orbits, not a minimum free rank under a new equivariance requirement.

**First higher example.** Refine three times and choose a primitive order-27 root. The actual factors are \(T^{81}-3,\ T^{27}-3\). Over the original \(\mathbb F_4\) there are two primitive-order-27 orbits, both of degree nine, with equations \(T^9-\bar\zeta\) and \(T^9-\bar\zeta^2\). The orbit returns after 2 steps, its individual roots after 18. Now make the allowed unramified cubic coefficient enlargement to \(\mathbb F_{64}\) and fix its order-nine constants as part of the named chart. Each former degree-nine orbit splits into three actual degree-three orbits, with equations \(T^3-\bar\lambda\) for the corresponding primitive order-nine \(\lambda\). Each new named orbit returns after 6 steps, while individual roots still return after 18. The two-step operation does return the old union of the three descendants but cycles its newly distinguished labels. The increased return time is the price of retaining those labels, not a change to the native root degree.

## 3. Exact descent of the signed width charge and its linked residue

Let \(B\) be the integral native/geometry carrier on this fixed coefficient chart. It is flat over \(O_f\) by its monic native/geometric presentation and passage to the retained local factor. The original signs have coefficient rings \(S_s=B/(4,W_2,R-sq)\); their linked common residue ring is the full \(S_0=B/(2,W_2,R-q)\). Put \(B_\Omega=B\otimes_{O_f}D_\Omega\) and \(S_{s,\Omega}=S_s\otimes_{O_f}D_\Omega\). These sign quotients are still modulo 4. The refinement and the scalar coefficient extension do not promote them to modulo 8.

The integral repair in (1), and its width map on the marked charge, are the CP-361 presentation over \(B_\Omega\):
\[
 H_{22}=\langle c,x:8c+2x=0,\ 8x=0\rangle_{B_\Omega}
      \longrightarrow H_{21}=(B_\Omega/8)c,\qquad x\mapsto0 .
\]
Flatness preserves the actual integral \(H_{22}[8]\) image \(4(B_\Omega/8)c\). After the sign this gives zero, whereas the inherited abstract sign-first \([8]\) cut gives \(S_{s,\Omega}c\). As in CP-362 the separately recomputed embedded sign charges are both zero, since there \(C,D\) vanish and the reduced linked generator is \(N\). The repaired operation is not being taken as an endomorphism of the integral quotient by the unstable linked order.

The common linked sign target after this scalar extension is
\[
  \bigl(S_{+,\Omega}\times_{\,S_0\otimes D_\Omega}S_{-,\Omega}\bigr)c,
\]
by flat pullback of the exact common-residue sequence. After splitting this orbit over \(D_\Omega\), the actual embeddings are \(\tau^i\), \(0\le i<M\), where \(\tau\) acts by \(2^f\) on roots. The map \(D_\Omega\otimes_{O_f} D_\Omega\to D_\Omega^M\) sends \(z\otimes y\) to \((\tau^i(z)y)_i\). In the normalized bases at the matching roots the descended tuples are exactly \((z,\tau z,\ldots,\tau^{M-1}z)\). This holds for the sign coefficients and charge maps, not just for the generic field: the scalar extension is finite free and the explicit descent action cycles the factors and acts on their coefficients. Arbitrary split values, for example a nonzero center value supported on just one descendant for \(M>1\), do not descend on this named orbit.

On the actual linked common residue, coefficient trace is
\[
  \operatorname{Tr}_{D_\Omega/O_f}\!
      \left(\sum_{j=0}^{M-1}a_j\xi^j\right)=Ma_0 .
\]
The conjugate quotients of the roots \(\tau^i(\xi)/\xi\) are the full \(\mu_M\), and their \(j\)-th powers sum to zero for \(0<j<M\). Since \(M\) is odd, \(M\) is a unit. Testing trace equality instead of equality of the true common sign residue therefore forgets exactly the \(M-1\) directions
\[
             \bigoplus_{j=1}^{M-1} S_0\bar\xi^{\,j}.
\]
Indeed the difference map from the independent sign product onto the common residue is surjective, so every direction in that kernel is attainable. If \(M>1\), the center values \(\xi c\) for the plus sign and \(0\) for the minus sign are an actual descended counterexample: their traces agree but their common residues differ by a unit. Over the original degree-nine primitive-27 orbit there are eight missing directions. Over the fixed \(\mathbb F_{64}\), a named cubic descendant has two. If all three descendants of one old orbit are retained after this enlargement, testing their three traces separately misses six directions; using only the flat base change of the old total trace still misses eight. This distinguishes changing the readout from a compatible refinement of the same linked residue condition.

**Reproduction.** Run [the exact checker](../../computations/check_higher_foreign_orbit_adams_return.py) with Python 3. It tests orbit return directly on finite exponents, the first higher actual coefficient fields and both normalized widths, the root substitutions and the trace kernel, and the marked depth-three charge controls. The conclusions concern these named foreign orbits with the original mod-4 signs. They do not give absolute Frobenius, a new optimal free-rank claim with operator equivariance, or a comparison of the source measured slopes.
### Independent higher-branch and depth-four controls

For the primitive order-27 branch over fixed $\mathbb F_{64}$ the named
cubic $T^3-\lambda$ has roots $\xi,\xi^{10},\xi^{19}$. The six-step
$A_{64}$ fixes the label $\lambda=\xi^3$ but sends $\xi\mapsto\xi^{64}=\xi^{10}$,
not the same individually named root, and $U\mapsto U+63N$.
The triples (closed degree, outer factor return, root return) are
$(9,2,18)$ over fixed $\mathbb F_4$ and $(3,6,18)$ over fixed
$\mathbb F_{64}$.

At depth four the integral width image is $2(B_\Omega/8)c$. Reading
the actual mod-4 sign after it yields $2S_{s,\Omega}c$; reading the
sign first yields $S_{s,\Omega}c$, with quotient $S_{s,\Omega}/2$.
At depth five both images are the full abstract sign target; the
embedded reduced charge stays zero throughout. The
[independent checker](../../computations/check_outer_orbit_adams.py)
tests exact coefficient precisions, returning jet actions and these
charged depths on the marked branch.
