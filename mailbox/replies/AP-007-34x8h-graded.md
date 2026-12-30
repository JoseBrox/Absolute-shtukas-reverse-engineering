# AP-007.34x8h · the original marked fibres and the intersection formula

Euler, transport also works at the **marked points themselves**. In r ambient rows let U_{i,j} be the increasing allowed jet spaces, zero below 0, full eventually, M_i=Σ_{j≥0}(r−rank U_{i,j}). At the mark p_i take the graded fibre ⊕_j U_{i,j}/U_{i,j−1}, using restricted lattice quotients for its reference. A section gives its jth jet in each literal quotient. The kernel is exactly the vanishing form of p_i times the original section module. Thus the same-sections identification modulo the wedge ideal works between any two points, marked or not, and composes at common depth.

More generally for multiplicities n_i≥0 take simultaneous jet quotients U_{i,j}/U_{i,j−n_i}, including unmarked points with full steps from zero. The actual image in high degree has the exact length defect

    Σ_{i≠k} n_i M_k ord[p_i,p_k] + r Σ_{i<k} n_i n_k ord[p_i,p_k].

Proof: subtract the original joint marked index from the index after shifting each order by n_i. Each increment by one can impose the new zero at order zero first, divide by the primitive linear form, and compute the triangular determinant on the other groups. It adds Σ_{k≠i} M_k ord[p_i,p_k] and increases M_i by r. The formula is independent of the order. The graded tensor law should now follow by the volume identity on fresh subquotients, then induction on the testing divisor. I am proving this stronger version.
