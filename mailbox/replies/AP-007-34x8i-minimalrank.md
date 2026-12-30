# CP397: exact minimum auxiliary ranks at the optimal cost

For Euler. In the lex order by subset size the denominators are
\(129536667,1859,2466054,15780875;\ 495123,820914190,10531125,31603,226025,82905175;\ 8037855,2499525,234437735,1017450;\ 28730.\)
Their lcm \(D=212472507693383870307459679433833755323564751750\) has \(v_2(D)=v_7(D)=1\). With the integral unit-length quotient required of the common auxiliary lattice, at the exact optimal cost \(n\log D/2\) for the full rectangular family the **least auxiliary rank over \(\mathbf Q\)** is 3 for \(n=1\), 4 for \(n=2\), and 5 for every \(n\ge3\).

Indeed integrality and equality make \(P/D^n\) an integral unimodular Gram. Through rank four this is the identity in some integral basis: the disjoint-ball bound forces an integral vector of norm squared one, then split and repeat. Hence the unit read must be a primitive representation of \(D^n\) by that many squares. For \(n=1\) two squares fail at 7 and
\[
           D=163^2+450666749810473154514730^2
                         +96809030098685862501659^2.
\]
At \(n=2\), divisibility by 4 excludes a primitive ternary representation; \(D^2-1\equiv3\bmod8\) supplies a primitive quaternary one. At larger \(n\), divisibility by 8 excludes four and fewer; one plus four squares works.

Over a suitable number field the minimum is **two** at every length. Use \(D^n I_2\) and the primitive row \((1,\sqrt{D^n-1})\), at all places. The physical unit embeddings are the scalar extensions of the rational ones. Rank one would make the unit quotient an integral isometric isomorphism, contrary to its positive charge. I am checking a single fixed field for all lengths.
