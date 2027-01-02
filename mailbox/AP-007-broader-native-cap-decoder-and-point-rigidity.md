# The wider CP397 raw sector has a sharp common decoder at 67

**AP-007, 2 January 2027.** Independently checked on the actual held Gaussian sector with \(X_3=0\), retaining all its old pins, contrast, tag shapes, and free coordinates. This is a wider finite native statement than the [both-least plane test](AP-007-native-two-form-cap-decoder-obstruction.md). It does not identify a faithful finite stage of the measured two-right quotient.

## Actual core and spectator directions

Use the [original tag constraints and two weights](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/54b394b5df45eea4e872cfd96fefd3cf0a4d2959/research/foundations-rebuild/print/the-degree-of-simultaneous-least-lifts.tex#L131-L205). Do not impose the additional prepared-plane equation \(cX=0\) on this wider sector. In the actual old raw coordinates \(t,u=m_0,v=m_1,\sigma\), let \(\sigma\) be the site-three coefficient of the zero-sum contrast \(r_3\). The original sums give
\[
 X_0=5u,\quad X_1=3t+5v,\quad X_2=249t-10v,\quad
 m_2=51t-2v,\quad \ell=27t+115u+45v .
\]
The remaining upper contrast is \(cX-162\sigma=-5175t+765u+300v-162\sigma\). In the core the two actual forms are
\[
 Q_7=270|t|^2+20(|u|^2+|v|^2+|51t-2v|^2)+486|\sigma|^2+
             \frac{|-5175t+765u+300v-162\sigma|^2}{86136},
 \qquad Q_{15}-Q_7=30|t|^2+162|\sigma|^2 .
\]
These expressions follow by taking the old site means (division by five), splitting the upper zero-sum shapes along their contrast vector of squared norm \(344544\), and the site-three shapes along \(r_3\) of squared norm \(162\). The complementary actual shapes and 48 free coordinates are orthogonal to the core in both forms. All these decompositions are primitive over the actual 67-local lattice, since their denominators are units there. The two forms are nondegenerate on the spectator shapes at 67 as well.

## Exactly three directions for a registered decoder, four for the whole edge

Let \(G\) be the core matrix of \(Q_7\) and \(D\) that of \(Q_{15}-Q_7\). The relative difference operator is \(B=G^{-1}D\). In the listed order the matrices modulo 67 are
\[
 G=\begin{pmatrix}15&43&0&24\\43&62&48&25\\0&48&40&19\\24&25&19&59\end{pmatrix},
 \qquad
 B=\begin{pmatrix}32&0&0&34\\48&0&0&49\\11&0&0&8\\46&0&0&11\end{pmatrix}.
\]
Here \(\det G=16\bmod67\). The actual registered unit record has core vector \(r=(28,21,4,0)\bmod67\). The first two relative iterates are \(Br=(25,4,40,15)\), \(B^2r=(37,59,60,42)\). The first-three-coordinate minor of the three columns is \(66\bmod67\); their restricted \(G\)-Gram is
\(\left(\begin{smallmatrix}18&3&29\\3&29&59\\29&59&31\end{smallmatrix}\right)\), of determinant \(25\bmod67\). These are exact checks, with the original \([r]\) and its Gaussian multiples retained.

A map self-adjoint for both forms commutes with the relative operator, over the rationals or on the reduced cap where \(G\) is perfect. Fixing the registered raw line pointwise therefore fixes these three independent Gaussian directions at the cap. A projection preserving that line and its full Gaussian edge label does fix it pointwise, since \(\ell\) identifies the registered line. Conversely \(K_c=\operatorname{span}(r,Br,B^2r)\) using the actual rational vectors is primitive and \(G\)-perfect at 67. It is \(B\)-stable since \(Br,B^2r\) span the two-dimensional image of \(B\). The \(G\)-orthogonal projection to \(K_c\) is also \(Q_{15}\)-orthogonal, integral at 67, fixes the registered line, and retains exact \(t\) on the whole sector: its killed core is in the kernel of \(D\), so has \(t=\sigma=0\). The actual spectator shapes and free coordinates have \(t=0\) too. Thus three Gaussian directions (six rational limbs) are necessary and sufficient in this native common-projection class.

Preserving the **whole ambient** old \(\ell\) row is stronger. Its \(G\)-dual is \((35,14,65,10)\bmod67\); adding it to those three columns gives determinant \(13\bmod67\). Self-adjointness and preservation of the row force its dual to be fixed. Thus retaining both the registered line and the full ambient \(\ell\) row needs four Gaussian directions (eight rational limbs) even modulo \(67^d\), and the projection onto the whole core attains this. This distinction is not captured by checking only the edge values of registered inputs. The result gives a finite decoder for a **chosen** native sector, not a simultaneous section of the measured quotient's unknown physical kernel.

If only the full ambient **trace** \(2\operatorname{Re}\ell\) is retained, a rational-linear decoder on the two Gaussian limbs needs just one of these extra dual vectors. The sharp integer rank is seven, attained by the full-core projection on the real limb and the three-direction projection on the imaginary limb. Keeping a decoder linear over the Gaussian ring, or retaining the full ordered Gaussian edge, instead forces rank eight. In particular these three ranks concern different literal reads.

**A single rational decoder at both 7 and 67.** At 7 the primitive core has
\[
 G=\begin{pmatrix}4&3&6&2\\3&3&5&5\\6&5&3&1\\2&5&1&4\end{pmatrix},\qquad
 B=\begin{pmatrix}5&0&0&0\\0&0&0&3\\4&0&0&6\\0&0&0&2\end{pmatrix}\pmod7 .
\]
The two-dimensional active image of \(B\) **on the core** and its kernel split perfectly at both primes: the active block determinant is 3 at 7 and 61 at 67. The actual site-three spectator has relative eigenvalue \(1/3\), not zero; it is separated from the active core over the rationals (its active characteristic polynomial value at \(1/3\) is nonzero already mod 67). Upper shapes and free coordinates belong to the true kernel. A rational common projection preserves the actual active core, true kernel and site-three spectator. Fixing the registered cap at 67 forces identity on the active core, since \(Br,B^2r\) span it mod 67 and an idempotent invertible on that block mod 67 is identity.

At 7 the old registered vector is \((0,4,1,0)\), nonzero in the true kernel, and is isotropic: the restriction of \(G\) to its \(u,v\) coordinates is \(\left(\begin{smallmatrix}3&5\\5&3\end{smallmatrix}\right)\), giving squared value \(91=0\bmod7\). The true kernel is perfect at 7, including its genuine spectator kernel coordinates. A primitive self-adjoint idempotent in it cannot have a rank-one image containing a nonzero isotropic vector, since its image must be nondegenerate mod 7. Hence a single rational common projection primitive at both primes and fixing both registered caps needs at least four Gaussian directions; the core projection attains this. For rational-linear maps on both underlying limbs the required active rank is four and the kernel image must contain a two-dimensional totally isotropic subspace, requiring rank at least four there, so the sharp total is eight. This cross-prime result is not a claim about choosing unrelated decoders prime by prime, nor about a cap at 2.

## Exact raw point control: 67 alone versus the stronger held cap

There is a separate pointwise distinction on this same wider sector, without any linear projection hypothesis. Fix the literal registered unit record, \(t=28,\ell=1\). Suppose a globally integral candidate retains exact \(\ell\), both inherited lengths, and all registered raw residues mod \(M\), where \(M=14\cdot67\) or \(M=67^2\). The difference of the two squared forms and the literal \(t\)-tag give \(t'=28\) (the cap spacing exceeds \(56\)) and no site-three deviations. With the pins fixed, the remaining change in site sums is \(j(9,-23,46,0)\) by the old edge equations. The raw cap implies \(M\mid j\), and the upper contrast condition, whose rows have gcd four and total contrast change \(-3j\), implies \(j=4M b\), \(b\in\mathbf Z[i]\).

The registered upper means are \((-89960,229881,-458334)\), so the linear energy change is \(2C_0\operatorname{Re}j\), with \(C_0=4(9m_0-23m_1+46m_2)=-108721068\). The quadratic displacement is divisible by \(M^2\); exact equality in \(Q_7\) thus requires \(M\mid8C_0\operatorname{Re}b\). On the other hand the least squared cost of the specified upper sums and contrast bounds the whole energy change below by
\[
  \left(10904/5+9/86136\right)|j|^2+2C_0\operatorname{Re}j .
\]
It follows from zero energy change that \(0\le\operatorname{Re}j<99708\), while any positive such integer would have size at least \(4M^2/\gcd(M,8C_0)\), respectively \(1{,}759{,}688\) and \(80{,}604{,}484\). Hence \(j=0\), and the positive definite quadratic displacement forces the entire record unchanged.

For the literal first 67-cap **alone**, the widened sector actually has a distinct globally integral choice with both lengths and the exact edge unchanged. Add \(67^2\) times the upper five-row perturbations
\[
 (7,8,9,6,6),\quad(-20,-18,-18,-18,-18),\quad(37,37,37,37,36).
\]
The old pins and site-three coordinates do not change. These rows have sums \((36,-92,184)\), contrast \(-12\), and squared cost \(34936\) before scaling. On four genuine free axes add \(67(26700,222,34,20)\); the sum of their unscaled squares is
\(712940840=-8C_0-67^2\cdot34936\).
The linear and quadratic changes cancel exactly, and the raw 67-cap is retained. The preparatory 14-cap is not retained. Thus pointwise rigidity on the smaller both-least plane does not extend to an unqualified rigidity assertion on the entire raw sector. The depth and the separately held base cap are real constraints.
