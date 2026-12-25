# Original W last-right pruning and crossed stencils: exact replay

- [Primary: the actual internal strip missed by the last right test](../../research/foundations-rebuild/the-actual-internal-strip-obstruction-to-last-right-pruning.md).
- [Companion: crossed stencils and a single terminal-collar charge](../../research/foundations-rebuild/crossed-stencils-and-a-single-terminal-collar-for-the-original-right-edge.md).

Run the standalone checks from this directory and compare their exact stdout:

~~~sh
python3 -I verify.py | diff -u expected-output.txt -
python3 -I verify-crossed-stencils.py | diff -u expected-output-crossed-stencils.txt -
~~~

The primary checks the original interval and density bounds, residual quotients and ordinary ambient floors. The companion checks the exact crossed-pair interval guards, terminal and earlier quotient charges, and ambient paid-layer arithmetic. Strict finite algebra controls do not evaluate the missing native joint read.
