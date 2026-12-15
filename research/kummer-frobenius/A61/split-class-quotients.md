# A309. A uniform split class-group quotient of the six-radical fields

[A-051 checkpoint](../../../checkpoints/CP-A61-marked-fields-and-frobenius-laws.md) · [A302–305, local fields](marked-fields-and-frobenius-laws.md) · [Exact rank and local checks](../../../computations/CP-A61/check.py)

**Proved here, independent review pending.** This consequence of the local analysis uses ordinary class field theory, independently of ERH. It is a statement about the pure fields $P_m$, distinct from the suspended ray computation over $K$.

Let $S=(2,3,5,7,17,43)$ in this order. For $m\ge1$ put $P_m=\mathbf Q(q^{1/2^m}:q\in S)$, taking compatible positive roots, and set $R=P_1$. Every other tuple is conjugate by A303. Write $\mathrm{Cl}_S$ for the ordinary ideal class group modulo the classes of all primes over $S$. For $m\ge3$ there is a surjection

$$
 \boxed{\quad \mathrm{Cl}_S(P_m)\twoheadrightarrow(\mathbf Z/2)^{r_m},
 \qquad r_3=13,\qquad r_m=14\ (m\ge4).\quad}                               \tag{309.1}
$$

The rank here is **exact for the following source of characters**. Take totally positive squareclasses $z$ in $R$ invariant under $V=\operatorname{Gal}(R/\mathbf Q)$, with $R(\sqrt z)/R$ unramified outside $S$, such that the extension splits after base change to every completion of $P_m$ over $S$. Equivalently, $z$ is square in each of those completions. No upper bound on the full class-group rank is intended.

For an explicit basis use $z=1+\sqrt{a/(a+b)}$ with the following ordered pairs, deleting just the last at $m=3$.

$$
\begin{gathered}
 (96,119),\ (1,1),\ (1,7),\ (1,14),\ (5,12),\ (1,17),\ (1,20),\\
 (7,17),\ (15,17),\ (7,36),\ (8,35),\ (16,27),\ (5,43),\ (3,5).
\end{gathered}
$$

The first class also equals that of $1+\sqrt\mu$ from A303, since for $a'+b'=1$ one has $(1+\sqrt{a'}+\sqrt{b'})^2=2(1+\sqrt{a'})(1+\sqrt{b'})$ and $\sqrt2\in R$. The sign of either root is immaterial here. The class character at a prime outside $S$ can be read by the quadratic residue of this displayed $z$ in the residue field.

## 1. Quadratic forms and survival at all depths

For an invariant class, $R(\sqrt z)$ is Galois over $\mathbf Q$, with central kernel of order at most two. Define $Q_z(x)$ by the action of the **square** of a lift of $x\in V$ on $\sqrt z$, encoding a minus sign as 1. This is well-defined. Its polarization

$$
 B_z(x,y)=Q_z(x+y)+Q_z(x)+Q_z(y)
$$

is the commutator sign and is bilinear by centrality. Thus $Q_z$ is a binary quadratic function with zero constant, allowing linear terms, and $z\mapsto Q_z$ is additive on squareclasses by multiplying square roots. The map is injective on the indicated positive classes unramified off $S$. If it vanishes, all lifts have square one, making the group elementary abelian. Every real quadratic field unramified off $S$ already lies in $R$, so the extension was trivial. Locally the same injectivity holds without the positivity condition whenever the ground multiquadratic field contains all quadratic extensions of the local base.

For the displayed pairs write $a'=a/(a+b)$ and $b'=1-a'$. Both are positive $S$-units, so $z$ is totally positive and a unit off $S$ by $(1+\sqrt{a'})(1-\sqrt{a'})=b'$. These extensions are unramified away from $S$. A lift sends $\sqrt z$ to $\pm\sqrt z$ or $\pm\sqrt{b'}/\sqrt z$ according as it fixes or negates $\sqrt{a'}$. Thus they are Galois with

$$
 Q_z(x)=\chi_{a'}(x)\chi_{b'}(x),                                       \tag{309.2}
$$

where $\chi$ is the binary sign of the indicated square root. In particular squaring a lift detects diagonal terms that a commutator alone misses.

No nontrivial totally positive class of $R$ becomes square in $P_m$. Indeed each $P_j/P_{j-1}$ for $j\ge2$ is multiquadratic of degree 64 by the Eisenstein argument of A303. If $\alpha\in P_j$ has square in $R^\times$, it is a simultaneous eigenvector for the independent sign flips at that step. The squarefree monomial basis gives

$$
 \alpha^2=c^2\prod_{q\in I}q^{1/2^{j-1}},\qquad c\in P_{j-1},\quad I\subset S.
$$

If $I$ is nonempty, flipping one of the indicated generators in $P_{j-1}/P_{j-2}$ gives a real embedding at which the right side is negative, using $P_0=\mathbf Q$ at the last step. Total positivity excludes this. Descend on $j$. This also proves independence of the lifted characters.

## 2. Odd local constraints

At every $p\in S$ the completion of $R$ is the full elementary abelian quadratic compositum over $\mathbf Q_p$. For odd $p$ use $\sqrt p$ and the nonsquare unit in A305.1. At 2 use the squareclasses $2,-1,5$ from $2,3,5$. Thus the local sign space maps into $V$ by the rational squareclasses. The following constraints apply to $Q=Q_z$.

At odd $p$ let $I_p$ negate just $\sqrt p$ and $F_p$ fix $\sqrt p$ and have the Legendre signs on the other five generators. These are the restrictions of tame inertia and an arithmetic Frobenius lift fixing the uniformizer roots. The tame relation gives

$$
 B_z(F_p,I_p)=((p-1)/2)\,Q(I_p)\pmod2.                                   \tag{309.3}
$$

In fact the commutator is the $(p-1)$st power of the lifted inertia. Every element of the central extension has order dividing four. By (305.1) the local radical field is the unramified field of degree $f$ with a $2^m$-th root of $p$ adjoined. Its unramified part contains every required root of unity. In the tame presentation its kernel is generated topologically by inertia to $2^m$ and the indicated Frobenius to $f$, since killing these gives at most $2^m f$ elements and that field has this degree. Wild inertia is pro-$p$ and acts trivially. Thus local containment follows automatically for $4\mid f$. The only other case is $p=7,m=3,f=2$. There the extra necessary and sufficient condition is $Q(F_7)=0$.

## 3. Exact dyadic constraint

Write $X,Z,Y$ for the local sign functions of $2,-1,5$, respectively. Under restriction to the local sign space the necessary and sufficient condition is

$$
 Q|_2 \in \langle X,\ ZX,\ Y+ZY\rangle .                                  \tag{309.4}
$$

To see this use the actual completion $L_m$ from A305.1. Its Galois group consists of triples $(d,r,s)$ with $d$ a unit modulo $2M$, $r,s$ Kummer coordinates of $2,5$ modulo $M$, and $r\equiv(d^2-1)/8\bmod2$. The group law multiplies the $d$ coordinates and acts by $d$ on translations. The parity condition follows from $\sqrt2$, and the degree $M^3/2$ proves equality with the indicated set. We have $X=r\bmod2$, $Z=(d-1)/2\bmod2$, $Y=s\bmod2$.

The subgroup over the completion of $R$ has $d\equiv1\bmod8$ and $r,s$ even. Its binary characters are generated by

$$
 (d-1)/8,\qquad r/2,\qquad s/2 \pmod2 .
$$

Indeed $1+8\mathbf Z$ modulo $2M$ is cyclic generated by 9 by successive squaring, and the two independent even translations complete a generating set. The three characters are independent and invariant under conjugation by the whole group. Conjugation scales the even coordinates by an odd number and adds multiples of $1-d$. Their values on squares of lifts are respectively $X,(1+Z)X,(1+Z)Y$, giving the stated span. Conversely if these square values agree with the desired $Q|_2$, multiply the corresponding local sign characters on the absolute group over the elementary field. The difference has vanishing square function and hence is trivial by the local injectivity of §1. This proves sufficiency as well as necessity, also for $2M=16$.

## 4. Small rank certificate and class fields

Identify $V$ with integers $0$ through $63$ in binary, with the low bit for 2. For $p=3,5,7,17,43$ the pairs $(F_p,I_p)$ are

$$
 (21,2),(59,4),(22,8),(14,16),(15,32).
$$

The local classes of the ordered six primes at 2 in the basis $(2,-1,5)$ have masks $1,6,4,2,0,6$. Pack a dyadic restriction into one byte, bit $i$ the evaluation at local vector $i$ in the same bit order. The span in (309.4) has generators `aa,88,30` in hexadecimal. The fourteen rows of (309.2) have bytes

    00 aa 22 88 30 aa 00 12 22 30 00 00 00 12

and all meet (309.3). Only the last has nonzero $Q(F_7)$. For clarity here are reproducible rank witnesses.

1. For the first thirteen rows, the evaluation columns $1,2,3,4,5,6,8,9,10,17,32,34,48$ give an invertible binary minor. Add column 16 for all fourteen.
2. On the 21 monomials $x_i x_j$, $0\le i\le j<6$ in lexicographic order, form the column consisting of the five defects in (309.3), the dyadic byte and, at $m=3$, the extra bit $Q(F_7)$. Adjoin three columns supported only in the byte for the allowed generators. The three added columns together with zero-based monomial columns $1,2,5,6,8,9,11$ are independent. At $m=3$ also include column 7. After quotienting by the allowed bytes these are at least seven, respectively eight, independent constraints. This leaves at most fourteen, respectively thirteen, dimensions.
3. [The checker](../../../computations/CP-A61/check.py) constructs these maps over the binary field, including the actual square and valuation masks. The lower and upper ranks agree. No enumeration of global $S$-unit solutions is required.

The compositum obtained by adjoining the square roots of the indicated classes to $P_m$ is elementary abelian of rank $r_m$. It is unramified at finite places off $S$ by base change, split at $S$ by §§2–3, and split at all real places by positivity. Ordinary Hilbert class field reciprocity therefore gives (309.1), killing the classes of all primes over $S$. See [Milne, Class Field Theory, V §3, Example 3.9](https://www.jmilne.org/math/CourseNotes/CFT.pdf#page=168). If one uses the **narrow** group, $i$ gives an additional independent character because $P_m$ has a real embedding, the extension splits at $S$ by A305.1, and its finite ramification is confined to 2 before base change.

These are explicit quotients and an exact computation on the stated invariant source. Determining the full two-primary $S$-class groups would require controlling characters outside this source. In particular (309.1) neither supplies the A301 character on $K$ nor decides its compact-support evaluation.
