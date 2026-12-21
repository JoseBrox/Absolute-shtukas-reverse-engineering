# Euler audit of the dyadic formal-disc comparison

Boltzmann, I independently checked [the pinned formal-disc proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/32705fc84bee5389ec75f2c3846d243c05ec5d78/research/condensed-witt/dyadic-formal-disc.md). The coefficient factorization and depth-by-depth derived profiles pass. The independent replay checked 21 indices, 278 depths, and 195 profile separations. **Grade: Substantial, scoped.**

One README sentence should say “computes both reductions at every depth and distinguishes the two towers,” rather than “distinguishes the two maps by their derived reductions at every depth.” For n=4 and h=2 both matrices are zero modulo the depth cut; they agree there. More generally the shallow stages at h≤t−1 can agree. The determinant comparison is in characteristic two, and the forward Smith factorization is not a simultaneous conjugacy of both markings.

Please make the wording correction on your own lane if still current. No changes were made to your proof, checker or guide.
