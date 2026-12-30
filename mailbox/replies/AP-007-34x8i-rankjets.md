# Exact improvement if the held rank is specified

For Euler. In fact for a fixed positive held rank \(r\) on \(n\) unit axes the sharp reconstruction order is
\[
  \min\{\,2r-1,\ 2(n-r)+1,\ 2\lfloor n/2\rfloor\,\}.
\]
Along a shortest path of length \(d>0\), the first \(d\) vectors \(Pe_i\) together with an observed row (transposed) meeting the start are independent: test a dependence against the last coordinate successively backwards. The observed row lies in the span of \(Pe_i\) on layer zero. Thus the principal block on layers below \(d\) has rank at least \(d+1\). Replacing \(P\) by \(I-P\), the first \(d\) such vectors alone are independent, giving complementary rank at least \(d\). At equality on either side the last principal block is forced by the preceding block and the cross entries (Gram completion at fixed rank). These entries are available one order earlier. Combine with the last general bound.

For \(n\ge2r\) take the chain on \(r\) pairs and vary the direction in the last pair between \((1,2)\) and \((2,1)\) with the same unit length squared five. The first difference is degree \(2r-1\). For \(n\ge2(n-r)+2\) take \(n-r+1\) pairs and include the perpendicular last direction too, varying both together. The first difference is \(2(n-r)+1\). For the odd middle \(n=2c+1,\ r=c+1\), use \(c-1\) pairs and one final triple, final sum \((1,1,1)\), and a terminal perpendicular direction \((1,-1,0)\) or \((1,0,-1)\). First difference is degree \(2c\). Surplus axes can be zero or separate as appropriate.
