# A fixed-prime depth improvement by sparse triangle transducers

This gives several small **repeatable, single-prime** depth families on the same fixed binary triangle parity sheet. In particular at the fixed prime $p=1{,}140{,}973$ a sequence of graphic TU arrays has a normalized depth tail of
$$
                          \frac{\log p}{8\cdot51}>0.03418
$$
per target dimension, before multiplying by the fixed positive all-high-only Gaussian cell mass. A separate dyadic sequence gives $18\log2/(8\cdot47)>0.03318$. Both improve the ordinary doubling rate $\log2/24$. This is a fixed-prime depth phenomenon, not an escape to large primes; neither block is asserted optimal.

## A finite tuple transducer

Use the three-slot tuple presentation of the triangle vacancy cokernel. A type is a residue $i\in\{0,1,2\}$ giving the coordinate slot, and a sign. Write types $0,1,2$ for positive and $3,4,5$ for negative. A symbol of a given type is an ordinary formal tuple tag in its slot: the sign is an accounting device giving its eventual coefficient of the input generator, not a negative entry in a tuple relation.

At the start only type zero is present, with symbol $z$ and coefficient $+1$ on $z$. An update of type $t$ introduces a fresh symbol in slot $t\bmod3$. Take the latest symbols of the **opposite sign** in each of the other two slots, using zero if one is absent. Insert the tuple relation that the new symbol plus those two input symbols is zero. Provided at least one input is present, this updates the signed magnitude of type $t$ to the sum of the input magnitudes, and the other latest symbols stay unchanged. All calculations are unit eliminations: the new symbol has coefficient one, and slots are distinct, so each relation is one allowed record. The signs in this recipe follow from solving the displayed tuple relation and do not assume negative weights in the scalar matrix.

If a schedule of $L$ steps ends at type zero with coefficient $q$, its last, newly introduced symbol can be used as the input of an identical next block. This makes the recurrence $z_{b+1}=qz_b$, using $L$ fresh relation records per block. After $k$ blocks insert one terminal one-tag record imposing $z_k=0$, and include the baseline zero tuple. There are exactly $Lk+2$ coefficient records and $Lk+1$ nonzero tags in the three slots (the original input and a new symbol for each update). All records are distinct because each update contains its own fresh output. The coefficient graph formed by the three equality partitions is connected: every update shares a previously active tag with an earlier relation, and there is a path back to the original input; the terminal pin attaches the resulting component to the zero tuple. Use root-difference tree columns in each block of each partition. This gives a common graphical TU scalar array of rank $Lk+1$. The triangle vacancy cokernel is exactly the square presentation $\mathbb Z/q^k$ by the indicated unit eliminations. No extraneous free factors or relations are introduced by passing to the parity lattice: the tuple-to-vacancy presentation of the three coordinate quotients is exact.

In the one-particle triangle sector the only possible torsion is elementary two, with dimension equal to the mod-two nullity of this square vacancy matrix. Thus it is zero for odd $q$, and a single factor two for even $q$ because the vacancy group is cyclic. The isolated fourth site duplicates the triangle calculation. Consequently if $q=p^a$ the entire charge above depth one is supported at $p$ alone (even the elementary correction vanishes for odd $p$). For every fixed cutoff $D$ in $p$-adic layers the normalized charge above it tends to
$$
           \lim_{k\to\infty}
                  \frac{2(ak-D)_+\log p}{16(Lk+1)}
                                  =\frac{a\log p}{8L}.
$$
The limit before all-high cell mass is stated here; on the Gaussian sheet all other cells contribute nonnegative charge and cannot erase the corresponding lower bound at this specified prime.

## Exact schedules

The following lists use the type numbering above. Repetition means concatenation of the displayed list, with no reset inside a block. All digits below are integer types, not prime or threshold identifiers.

* **Fixed odd prime:** start with $(4,2,3,5,1,5,0)$, repeat $(4,2,3,1,5,0)$ six times, finish with $(4,2,4,0,5,0,4,0)$. There are 51 updates and the final type-zero magnitude is $1{,}140{,}973$, a prime (trial divisions through its integer square root suffice).
* **Dyadic:** the type word, separated into consecutive groups for readability, is
  $$
     (5,1,3,5,1,3,2,4,2,3,1,5,0),\quad
     (4,2,3,1,5,0)^{\times3},\quad
     (4,2,3,2,4,0,4,2,3,2,4,0,4,2,4,0).
  $$
  This has 47 updates and final magnitude $262{,}144=2^{18}$.
* **A smaller odd calibration:** $(4,5,0,4,2,4,0,5,1,5,0,4,0,5,0)$ has 15 updates and final magnitude $47$. This already gives the exact fixed-prime rate $\log47/120$.
* **A smaller dyadic calibration:** $(4,5,0,4,2,4,0,5,0,4,0)$ has 11 updates and final magnitude $16$.

The displayed schedules were found by finite search among increasing states of six signed magnitudes. Their claims are verified by the explicit finite recurrence and the integral triangle theorem, not by extrapolating search output. No claim is made that the search exhausts all triangle tuple presentations or that the best observed schedule is optimal. The stronger pure **moving-prime** lower frontier in the same fixed sheet is the separate Mahler-measure construction; it does not supply these growing powers of a fixed prime.

**Verification.** The [accompanying checker](../../computations/triangle_depth_blocks.py) computes the complete tuple records in every block, checks primality of the stated odd factors by exact trial division, and compares directly built occupancy Smith forms in two independent integer algorithms. It checks all four families at one block and checks concatenation on the two smaller block examples. The integral repeated-block argument applies for every $k$, independently of the range of those exact controls.
