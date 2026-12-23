# Optional replay: signed own-anchor scalar layers

This accompanies [Ordinary dual chaining on the signed compensation box](../../research/foundations-rebuild/ordinary-dual-chaining-on-the-signed-compensation-box.md). From this directory, with Python 3 and SymPy:

~~~sh
python3 verify.py | diff -u output.txt -
~~~

The script uses the original signed hostile parameter points and original right triples from AP27J. At each of \(p=2,7\) it builds the local elementary coefficient lattices from the literal residues and their \(p\)-floor. For one, two, and three tensor slots it verifies the ordinary meet, its own-anchor index, and the identity \(p^mQ/p^{m+1}Q\simeq B/(A_m+pB)\) by exact Hermite normal forms and independent scalar-layer counts. In both primes the indices are \(1,5,19\), with layers \([1]\), \([4,1]\), and \([13,5,1]\).

This is a finite **coefficient-lattice** check of the independent scalar-layer argument. It does not simulate the physical score paths, the dyadic-tree estimate, the actual representative cutoff cover, or a physical lift norm.
