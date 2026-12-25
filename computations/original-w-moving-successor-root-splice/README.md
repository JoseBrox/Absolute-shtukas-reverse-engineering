# Exact controls for the moving-root splice and right-anchor companion

From the repository root with Python 3 and SymPy 1.14.0 for the main replay:

```sh
python3 -I -B computations/original-w-moving-successor-root-splice/verify.py | diff -u computations/original-w-moving-successor-root-splice/expected-output.txt -
python3 -I -B computations/original-w-moving-successor-root-splice/verify-anchor.py | diff -u computations/original-w-moving-successor-root-splice/expected-output-anchor.txt -
```

The main replay checks nested integer-lattice gates, capped roots and nuisance-lift obstruction, including an explicit outer read. The companion checks anchored ordinary coefficient cases, representative changes and the actual shape of the joint observation on finite fixtures. Neither computes the native W conditional rank nor an all-prime bound for its moving list.

- [Main article: actual neighboring windows](../../research/foundations-rebuild/joint-capped-root-splice-for-moving-successors.md#1-two-original-windows-with-their-full-common-overlap)
- [Companion: true narrower right neutral](../../research/foundations-rebuild/one-narrower-right-witness-and-the-entering-strip-credit.md#2-a-smaller-genuine-neutral-for-the-joint-pair)
