# Reciprocal primitive retractions on the original degree-one graph component

Fix the physical axes with masks 1 and 2, their common partner of mask 3, and the actual hyperplanes of forms omitting each axis. This is the original five-vertex root lattice (degree one), with active XOR edge labels {1,2,3,4,5,6,8,9,10,12}, and inactive mark full precisely at label 15 and zero at labels 7,11,13,14. The whole original physical regular orbit, and its actual annihilator dual, are included without changing positive marks or weights. No claim for degree two or other reciprocal head pairs at this stage.

## Actual models and transport

Let W={z∈Z^5 : Σz_i=0}, with star basis e_i-e_0, i=1,..,4, and vertex form labels 0,1,2,4,8. The active cut for edge uv is its primitive root line Z(e_v−e_u). For active head x with omitted-form hyperplane K, use the natural primitive base retraction v_x⊗h_K/h_K(v_x), where h_K(e_v−e_u)=k(v)−k(u) for the actual binary vertex values k and h_K(v_x)=±1. Inactive zero/full gives the zero/identity projector. These preserve all positive cuts with labels in the respective K; for two active heads they cross-annihilate because each head belongs to the other's K, and they commute for scalar cuts as well.

Use a pullback g from actual physical forms to the template. Let H be the six linear changes among the two head forms and their parity, fixing the actual spectator axes 4,8. Work first on the actual direct sum of the six pullbacks gH. For coverage, use the left template stabilizer S of the marked root graph and decoration; S is the permutation group on the four vertices other than the vertex omitted by label 15, of order24. Each such template change has its actual integral permutation map on the root lattice. On the right let T be the six linear changes of span(4,8) fixing both heads. These commute with H, preserve the two physical omitted hyperplanes, fix their parity, and carry the tested marks. Exact enumeration finds 35 S\GL₄(F₂)/(H×T) representatives, with double-coset sizes summing to 20,160. Each original physical orbit g'H is transported from its representative: write g'=s g h t; h only reindexes the six head copies, t changes the spectator coordinates preserving both tested heads and hyperplanes, and s induces the signed graph root permutation. This supplies one integral blockwise repair on the original regular model; it does not assert equality of repairs chosen independently for every different head pair.

## Integral certificate and primitive restrictions

On each of the six pullbacks use the integral simultaneous word basis from the two natural commuting projectors; its construction can be checked by unit row reduction of their four joint word projections. In these coordinates the strict word raising operator N in the sparse certificate never loses a head and always gains at least one of two heads. Thus N³=0 and N preserves each X_i. Take
  q_i=(I−N+N²)e_i(I+N).
This is an integral retraction onto the unchanged head image, and its two versions commute on the same integral lattice. The certificate checks q_i itself against the exact annihilator of every actual cut omitting head i, not just against a rank profile or first-order approximation. All 35 representatives pass. Thirty have only first-order corrections; the five three-status cases need displayed degree-two corrections. All sparse entries of N are 0 or ±1. The checks include 41,344 generator/annihilator evaluations and both actual parity-to-head restrictions on every orbit, with unit determinants. The rank on a six-copy local restriction is 2,4,6,10, or 12 depending on its three positive mark statuses (each vertex status occurs twice). Thus X_i and the same actual parity each split integrally against ker(q_i), at every prime and depth, on the full regular degree-one component.

On the actual degree-one annihilator dual use 1−q_i*. It preserves the corresponding actual carried cuts, and the same kernel-complement argument gives the unit restriction on the dual parity. The original marks are kept fixed. This is not a new calibration of the full inventory, a D-grid rank law for this component in isolation, or a repair of higher graph degrees by taking the exterior power of N (N mixes geometry slots).


## Exact verification

A separate reconstruction verified the integral template stabilizer of order 24, the coverage of all 3,360 six-copy physical orbits by 35 representatives, all 290 displayed unit entries, and all 41,344 actual carried-mark equations on each of the primal and dual models. Both reciprocal restrictions have unit determinant in every representative. On the full regular orbit each primal restriction has rank 18,816 and each dual restriction has rank 61,824. The computation does not include the degree-two component.

From the repository root, run:

```sh
python computations/reciprocal-graph-degree-one/verify.py computations/reciprocal-graph-degree-one/certificate.json
```
