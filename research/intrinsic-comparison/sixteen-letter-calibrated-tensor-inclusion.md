# Including the enlarged signed summand in the balanced positive model

The [rank-632 signed construction](sixteen-letter-cross-summand-tensors.md) can occur at positive weight in the [original balanced sixteen-letter model](sixteen-letter-balanced-product.md). Take its physical linear relabellings and its simultaneous annihilator dual. A weight of $1/25$ preserves every original labelled triangle with two independent spectators and every complementary-triangle product, including the primitive refinements on finite rational grids. All eight old template weights remain strictly positive. This is a calibrated inclusion of a summand, not a simultaneous signed comparison on the whole carrier.

## Positive ranks of the new tensor summand

The enlarged object has rank 56 in primal comb summands, rank 320 in tensor squares of single summands, and rank 256 in tensor products of distinct-hyperplane summands. In each tensor, the positive mark is the sum of the two one-factor cuts. GL₄ is transitive on ordered pairs of distinct binary hyperplanes, so all four new cross slots determine the same normalized strict orbit column. In the numerical convention use first H as labels 0..7, and use the physical bit2/bit3 exchange for the second H'. A simultaneous physical linear average and annihilator dual therefore give the normalized column
    C = (7·Comb + 40·OR_tied + 32·OR_distinct)/79.

For the integral decomposition underlying this column, each comb side has the same actual chart-local primitive splitting as in the original positive proof; these marks act in different factors of the tensor. On a given named triangle, OR of two scalars gives their boolean union. OR of a primitive triode and a scalar either keeps the triode (scalar empty), or yields primitive scalar splits of the remaining one or two distinct lines together with the scalar-full labels. OR of two native triodes yields three doubles and one full scalar: in the dual the three negative squares are x⊗x, y⊗y, (x+y)⊗(x+y), which together with x⊗y are a primitive basis. Spectators stay scalar. For two complementary named triangles the primitive splitting is the tensor product of those separate two factor recipes (reassociate the four factors), so the entire new column has the actual primitive local diagrams, not only rank coincidences. This suffices for the same rational D-grid construction via its canonical nested subspaces and independent transported keys.

The first replay finds actual binary comb triangle microtype counts from nine rank observables (whole, three marks, three pair intersections, triple intersection, sum); applying the invertible nine-coordinate rank transform in each coordinate yields native complementary microtype products, and inclusion-exclusion conditions on exact spectator cells. It then uses the above primitive OR product table and physical dual. In equal-H mode it reproduces the published tied-OR column exactly. A second independent calculation directly constructs the actual rank-64 tensor cut matrices and recovers identical labeled distributions in all 1,680 triangle/spectator tests and 280 complementary triangle tests; it does not use convolution to calculate those direct subspace ranks. Since the charts' primitive evaluation is already proved, binary ranks in the direct check are not an assumption about integral primitivity.

## Exact reweight

Use feature order
    E0,E1,E2,S0,S1,S2,P0,P1,EE,ES,ED,EF,EP,SS,SD,SP,PP
and common denominator 22,579,200. The new distinct-hyperplane OR numerator is
    [75600,1058400,1204560,801360,4082400,2494800,221760,2701440,
     15120,362880,2812320,1471680,0,1859760,6531840,1330560,1814400].

In the published eight-column order, old eight column rank is 8, and the new distinct column has coordinates
    [902163/1577128, 162/28163, −452203/1802432, −1414215/6308512,
     21001/28163, 127351/450608, −507027/450608, 1791925/1802432].
Thus the cone column C itself has coordinates
    [4988639/15574139, 5184/2224877, −452203/4449754, −1414215/15574139,
     1798552/2224877, 254702/2224877, −1014054/2224877, 1791925/4449754].
Choose cone weight exactly 1/25. The eight remaining strictly positive weights, still in published order, are
    [1034518369/21025087650, 190461844/500597325, 3521101/500597325,
     340778897/11213380080, 105647096/1501791975, 426989059/6007167900,
     2082414457/6007167900, 1544381/320382288].
They plus 1/25 sum to one. The replay verifies exact equality on all 40 rows (15 spectator type/count rows and 25 ordered complementary type rows). Symmetry under each tested stabilizer upgrades these to the same actual labeled local diagrams, as in the original proof. Clear the rational weights and orbit multiplicities to get a finite exact integral direct sum. This is not a continuous law or limiting simulation.

Because the old column coefficients are unique, the maximum nonnegative cone weight allowing only these eight residual templates is 268205/5160744 (about 5.197%). At that rate the last scalar coordinate column (mask32764) has zero residual weight and every other residual is positive. If all eight existing residual columns must remain strictly positive, this is a supremum and is not attained; the displayed 4% choice is strictly inside.

## Remaining signed comparison

Every enlarged summand still has the five previously verified integral partner maps relative to its carried ordered frame. Averaging proves the positive distributions on the same integral object. It does not identify all the carried comparison maps with a single set of signed maps on a fixed frame. For a chosen frame one can retain the repaired retractions on the copies indexed by that frame and use literal retractions elsewhere; this only retains partner isomorphisms on the indicated copies. Direct summing old or new retractions cannot repair a partner map that fails on a diagonal summand. Any global signed comparison across the calibrated packet must exhibit further genuine cross-summand arrows or another argument. No such result is claimed by this weighting theorem.

## Exact verification

Run the [exact replay](../../computations/check_sixteen_letter_calibrated_tensor_inclusion.js) with Node. It regenerates the tied/new columns, independently checks all actual 64-dimensional local marks, and verifies the rational weights including the full uncompressed 40 rows.


An independent reconstruction used 3,920 native factor bases and checked 20,160 actual marks in the primitive subspace decompositions, then recomputed the uncompressed 40 rows and the exact nonnegative weight endpoint. It obtained the same column and weights.

The [rank-824 variant](sixteen-letter-seven-partner-summand.md) retains the calibration at the same $1/25$ weight and verifies all seven partner isomorphisms on one axis of each carried copy.
