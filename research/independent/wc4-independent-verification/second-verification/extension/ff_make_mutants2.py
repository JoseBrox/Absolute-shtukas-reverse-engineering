"""First-filter verifier: the five README mutants re-applied to the PRESENT file, plus the empty-sum mutant.
Usage: python3 -I ff_make_mutants2.py <Chi4WindowCore.lean> <scratch dir>."""
import sys, pathlib
src = pathlib.Path(sys.argv[1]).read_text()
out = pathlib.Path(sys.argv[2])
M = {
 "M19_readme_mass_11_10": [("theorem mass_bound : riemann / (20 * (157/50)) < 23/20", "theorem mass_bound : riemann / (20 * (157/50)) < 11/10")],
 "M20_readme_s_four": [("theorem s_five : 1 < s 5", "theorem s_five : 1 < s 4")],
 "M21_readme_minus_18_20": [("  -17/20 + ∑ n ∈ Finset.range 10,", "  -18/20 + ∑ n ∈ Finset.range 10,")],
 "M22_readme_final_9_10": [("theorem final_constant : (1 : ℚ) - (4/5) * (23/20) = 2/25", "theorem final_constant : (1 : ℚ) - (9/10) * (23/20) = 2/25")],
 "M23_readme_99_points": [("def riemann : ℚ := ∑ j ∈ Finset.range 100,", "def riemann : ℚ := ∑ j ∈ Finset.range 99,")],
 "M24_empty_riemann_sum": [("def riemann : ℚ := ∑ j ∈ Finset.range 100,", "def riemann : ℚ := ∑ j ∈ Finset.range 0,")],
}
for name, reps in M.items():
    t = src
    for a, b in reps:
        assert t.count(a) == 1, (name, a, t.count(a))
        t = t.replace(a, b)
    (out / (name + ".lean")).write_text(t); print("wrote", name)
