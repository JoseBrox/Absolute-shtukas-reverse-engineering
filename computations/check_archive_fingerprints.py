"""Machine-checkable facts about the statement-only Lean archive that are cited in
checkpoints/F0-5c-C-milnor-wood-template.md (claims A1-A9 there).

The archive is not redistributed in this repository. Supply your own copy:

    python3 computations/check_archive_fingerprints.py /path/to/statements_only.tar.gz
    python3 computations/check_archive_fingerprints.py /path/to/statements_only.tar.gz --tables

Standard library only. The tarball is hashed and read in memory; nothing is
extracted to disk and no Lean code is run. For a tarball the
exit status is 0 iff the SHA-256 matches and every assertion holds. An extracted
directory is also accepted; its hash is then not checked, so exit status 0 means
only that every textual assertion holds. With --tables the Markdown tables of the note are
printed as well, so that they can be regenerated rather than trusted.

These are textual checks of what the files say. They are not a Lean elaboration,
not a proof of any statement, and not evidence that any statement is true.
"""

import hashlib
import io
import os
import re
import sys
import tarfile
from fractions import Fraction

EXPECTED_SHA256 = "8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796"
EXPECTED_FILES = 41
EXPECTED_LINES = 7424

MILNOR_WOOD_DECLS = [
    "primeSum", "diffHeight", "IsPointedCurve", "IsDisc", "GoodReduction", "HeightLe",
    "PointHeightAt", "nestedBound", "PointHeightDiagonal", "IsPluriform", "IsIntegralForm",
    "HasUnitMass", "FormsLe", "extend", "regularOff", "IsMarkedDisc", "MarkedReduction",
    "MarkedHeightLe", "MarkedHeightAt", "IsDivisorDisc", "DivisorReduction", "DivisorHeightLe",
    "DivisorHeightAt", "PairHeightWith", "PairHeightDiagonal", "IsPolarForm", "PolarFormsLe",
    "SamePoints",
]

VOJTA_NAMESPACE_FILES = [
    "BombieriLangConjecture", "BombieriLangHeights", "BombieriLangHypersurface",
    "EffectiveFaltingsCosets", "SharpMordellConjecture", "UniformMordellCount", "VojtaConjecture",
]

# (claim id, file, literal). Whitespace is normalised before comparison.
LITERALS = [
    ("A2", "SharpMordellConjecture",
     "def Rings : Prop := Arithmetic.MilnorWood.PointHeightDiagonal ∧ Arithmetic.MilnorWood.PairHeightDiagonal"),
    ("A3", "SharpMordellConjecture",
     "def IsPointedCurve (g : ℕ) (A : Subalgebra F F⸨X⸩) : Prop := Algebra.Smooth F A ∧ "
     "(∀ f ∈ A, f.order ≤ 0) ∧ {k : ℕ | ∀ f ∈ A, f.order ≠ -k}.encard = g"),
    ("A3", "SharpMordellConjecture", "∀ k ∈ Set.Icc (2 * g) (4 * g), ∃ f ∈ Submodule.span E (Set.range ι),"),
    ("A3", "SharpMordellConjecture",
     "HeightLe g A ((1 + ε) * (primeSum (S : Set (FinitePlace F)) + Real.log |(NumberField.discr F : ℝ)|) + B)"),
    ("A3", "SharpMordellConjecture",
     "-(∑ v : InfinitePlace E, v.mult * Real.log (v (μ v)) + ∑ᶠ v : FinitePlace E, Real.log (v (ν v))) ≤ finrank F E * h"),
    ("A3", "SharpMordellConjecture",
     "∀ s g : ℕ, 0 < g → g ≤ s → PointHeightAt g s (1 / (s + 1)) (nestedBound 22 s)"),
    ("A4", "SharpMordellConjecture",
     "def SharpMordell : Prop := ∀ γ n r : ℕ, 1 ≤ n → 1 ≤ r → 3 < 2 * γ + n → ∀ ε > (0 : ℝ), ∀ h, IsPsiHeight γ n h →"),
    ("A4", "SharpMordellConjecture", "h F P ≤ (1 + ε) * P.conductor + C"),
    ("A4", "SharpMordellConjecture",
     "(∑ᶠ l ∈ P.bad, Real.log (Ideal.absNorm l.asIdeal) + Real.log |(discr F : ℝ)|) / finrank ℚ F"),
    ("A4", "SharpMordellConjecture", "def PsiFibre : Prop := ∃ h, IsPsiHeight 0 4 h"),
    ("A4", "SharpMordellConjecture",
     "def WeilOfDiscs : Prop := ∀ g n, 2 < 2 * g + n → ForHeights g n fun P w c => ∀ h, P.DiscLe h → w ≤ h + c"),
    ("A5", "HeightConjecture", "m.Regular → P K A m (((A.dim : ℝ) / 2 + 1 / (n + 1 : ℝ)) *"),
    ("A5", "HeightConjecture",
     "((∑ w ∈ S, Real.log (Ideal.absNorm w.asIdeal) + Real.log |(discr K : ℝ)|) / finrank ℚ K) + C A.dim n (finrank ℚ K))"),
    ("A5", "HeightConjecture", "0 < g → a < g / 2 → ∃ (A : AbelianVariety K) (S : Finset (HeightOneSpectrum (𝓞 K)))"),
    ("A6", "SzpiroConjecture", "6 * (K * (36 * (N : ℝ)) ^ (1 + ε)) ^ (1 / (2 * (1 - 5 * ε)))"),
    ("A6", "SzpiroConjecture",
     "B = sizeRoot (1 / ((n + 5 : ℕ) + 1)) (Arithmetic.ExplicitConstantsForm.integerConstant (n + 5))"),
    ("A6", "SzpiroConjecture", "((max (max (|W.c₄| ^ 3) (W.c₆ ^ 2)) (1728 * |W.Δ|) : ℤ) : ℝ) ≤ B ^ 12"),
    ("A7", "AbcInequalityRationals",
     "(c : ℝ) ≤ K * (naturalRadical (a * b * c) : ℝ) ^ (1 + ε)"),
    ("A7", "AbcInequalityRationals",
     "def AbcInequality : Prop := ∀ n : ℕ, NaturalInequalityAt (1 / (n + 1)) (tower 3 (12 * n + 90) : ℕ)"),
    ("A7", "VojtaConjecture",
     "lK.height P / finrank ℚ k + lD.height P / finrank ℚ k ≤ "
     "lD.truncatedCount P S / finrank ℚ k + ε * (lA.height P / finrank ℚ k) + err"),
    ("A8", "SharpMordellConjecture", "def jump (G : ℕ → ℕ) (b : ℕ) : ℕ := G^[G^[99] b] b"),
    ("A8", "SharpMordellConjecture",
     "def nestedBound (n : ℕ) : ℕ → ℕ := VojtaInequality.EffectiveForm.jump^[n] fun b => ack (4 * b + 21) (b + 5)"),
    ("A8", "SharpMordellConjecture",
     "(2 ≤ n → n ≤ s → DivisorFormsAt 0 n s (1 / (s + 1)) (MilnorWood.nestedBound 24 s + 4 * s)) ∧ "
     "∀ g, 0 < g → g + n ≤ s → DivisorFormsAt g n s (1 / (s + 1)) (MilnorWood.nestedBound 23 s + 4 * s)"),
    ("A8", "SharpMordellConjecture",
     "(2 ≤ n → n ≤ s → DivisorFormsAt 0 n s (1 / (s + 1)) (ack 16 (s + 5) + 4 * s)) ∧ "
     "∀ g, 0 < g → g + n ≤ s → DivisorFormsAt g n s (1 / (s + 1)) (ack 19 (s + 5) + 4 * s)"),
    ("A8", "SharpMordellConjecture",
     "def PairHeightDiagonal : Prop := Computable (nestedBound 23) ∧ PairHeightWith (nestedBound 23)"),
]

# Case-insensitive substrings that occur nowhere in the archive.
ABSENT = ["shtuk", "cyclotom", "habiro", "prism", "witt", "perfectoid", "drinfeld", "monodrom"]

# namespace suffix -> the exact set of files in which it is opened
NAMESPACE_LABELS = {
    "Arithmetic.MilnorWood": ["SharpMordellConjecture"],
    "Arithmetic.Parshin.SchemeSetting": ["BogomolovMiyaokaYau"],
    "Arithmetic.Brody": ["BombieriLangHeights"],
    "Arithmetic.Hyperbolic": ["BombieriLangConjecture", "BombieriLangHeights"],
    "Arithmetic.AmpleCotangent": ["EffectiveFaltingsCosets"],
    "Corollaries.GeneratedCotangent": ["EffectiveFaltingsCosets"],
    "Corollaries.LogCotangent": ["EffectiveFaltings", "EffectiveFaltingsCosets"],
    "Arithmetic.LevelSeven.NumberFieldForm": ["FourTermEquation"],
    "Arithmetic.PlaneOctic": ["FourTermEquation"],
}

SCOPE = re.compile(r"^\s*(?:noncomputable\s+)?(namespace|section|end)\b\s*([A-Za-z0-9_.']*)")
DECL = re.compile(
    r"^\s*(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|unsafe|partial)\s+)*"
    r"(def|abbrev|structure|inductive|class|theorem|lemma|instance)\b\s*([^\s:({\[]*)")


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def load(path):
    """Return (sha256 or None, {module name: text})."""
    files, digest = {}, None
    if os.path.isdir(path):
        for name in sorted(os.listdir(path)):
            if name.endswith(".lean"):
                with open(os.path.join(path, name), "rb") as fh:
                    files[name[:-5]] = fh.read().decode("utf-8")
        return digest, files
    with open(path, "rb") as fh:
        blob = fh.read()
    digest = hashlib.sha256(blob).hexdigest()
    with tarfile.open(fileobj=io.BytesIO(blob)) as tar:
        for member in tar.getmembers():
            if member.isfile() and member.name.endswith(".lean"):
                data = tar.extractfile(member).read()
                files[os.path.basename(member.name)[:-5]] = data.decode("utf-8")
    return digest, files


def declarations(module, text):
    """Yield (namespace relative to the module namespace, kind, name)."""
    stack = []
    for line in text.splitlines():
        m = SCOPE.match(line)
        if m:
            kind, name = m.group(1), m.group(2)
            if kind == "end":
                if stack:
                    stack.pop()
            else:
                stack.append((kind, name))
            continue
        d = DECL.match(line)
        if d:
            parts = [n for k, n in stack if k == "namespace" and n]
            if parts and parts[0] == module:
                parts = parts[1:]
            yield ".".join(parts), d.group(1), d.group(2)


def namespaces(module, text):
    """Namespaces opened in a file, as full dotted paths relative to the module namespace."""
    out, stack = set(), []
    for line in text.splitlines():
        m = SCOPE.match(line)
        if not m:
            continue
        kind, name = m.group(1), m.group(2)
        if kind == "end":
            if stack:
                stack.pop()
            continue
        stack.append((kind, name))
        if kind == "namespace":
            parts = [n for k, n in stack if k == "namespace" and n]
            if parts and parts[0] == module:
                parts = parts[1:]
            if parts:
                out.add(".".join(parts))
    return out


def main(argv):
    if len(argv) < 2 or argv[1].startswith("-"):
        print(__doc__)
        return 2
    tables = "--tables" in argv[2:]
    digest, files = load(argv[1])
    normed = {k: norm(v) for k, v in files.items()}
    results = []

    def check(claim, description, ok):
        results.append((claim, description, bool(ok)))

    # A1: identity and shape of the archive
    if digest is None:
        print("note: directory input, SHA-256 not checked")
    else:
        check("A1", "SHA-256 of the tarball is " + EXPECTED_SHA256, digest == EXPECTED_SHA256)
    check("A1", "%d Lean files" % EXPECTED_FILES, len(files) == EXPECTED_FILES)
    check("A1", "%d lines in total" % EXPECTED_LINES,
          sum(v.count("\n") for v in files.values()) == EXPECTED_LINES)
    check("A1", "every file has exactly one `sorry`, in `theorem statement : Statement := sorry`",
          all(len(re.findall(r"\bsorry\b", v)) == 1 and "theorem statement : Statement := sorry" in normed[k]
              for k, v in files.items()))
    check("A1", "no comments (`--` or `/-`) anywhere",
          not any("--" in v or "/-" in v for v in files.values()))
    check("A1", "every file opens a namespace named after itself",
          all(re.search(r"^namespace %s$" % re.escape(k), v, flags=re.M) for k, v in files.items()))

    # A2: the MilnorWood namespace
    hits = {k: v.count("MilnorWood") for k, v in files.items() if "MilnorWood" in v}
    check("A2", "`MilnorWood` occurs in SharpMordellConjecture only (29 times)",
          hits == {"SharpMordellConjecture": 29})
    sharp = files.get("SharpMordellConjecture", "")
    check("A2", "`namespace Arithmetic.MilnorWood` is opened 8 times",
          len(re.findall(r"^namespace Arithmetic\.MilnorWood$", sharp, flags=re.M)) == 8)
    mw = [name for ns, _, name in declarations("SharpMordellConjecture", sharp) if ns == "Arithmetic.MilnorWood"]
    check("A2", "its %d declarations are exactly the list MILNOR_WOOD_DECLS" % len(MILNOR_WOOD_DECLS),
          mw == MILNOR_WOOD_DECLS)

    # A2-A8: literal statements
    for claim, module, literal in LITERALS:
        check(claim, "%s contains: %s" % (module, literal), norm(literal) in normed.get(module, ""))

    # A6: the Szpiro exponent. B^12 carries N to the power 12 (1 + e) / (2 (1 - 5 e)), e = 1 / (n + 6).
    def szpiro_exponent(n):
        e = Fraction(1, n + 6)
        return 12 * (1 + e) / (2 * (1 - 5 * e))
    check("A6", "Szpiro exponent on the conductor equals 6 + 36/(n+1) for n = 0..2000",
          all(szpiro_exponent(n) == 6 + Fraction(36, n + 1) for n in range(2001)))

    # A9: vocabulary
    for word in ABSENT:
        check("A9", "no occurrence of /%s/i" % word,
              not any(re.search(word, v, flags=re.I) for v in files.values()))
    frob = {k: len(re.findall("frobenius", v, flags=re.I)) for k, v in files.items() if re.search("frobenius", v, flags=re.I)}
    check("A9", "/frobenius/i occurs in ArtinHolomorphy only (3 times)", frob == {"ArtinHolomorphy": 3})
    opened = {k: namespaces(k, v) for k, v in files.items()}
    for label, expected in NAMESPACE_LABELS.items():
        where = sorted(k for k, s in opened.items() if label in s)
        check("A9", "namespace %s is opened in exactly: %s" % (label, ", ".join(expected)), where == sorted(expected))
    vojta = sorted(k for k, s in opened.items() if any(x.startswith("Arithmetic.VojtaInequality") for x in s))
    check("A9", "namespaces under Arithmetic.VojtaInequality are opened in exactly 7 files",
          vojta == sorted(VOJTA_NAMESPACE_FILES))

    failed = [r for r in results if not r[2]]
    for claim, description, ok in results:
        print("%s %-3s %s" % ("ok  " if ok else "FAIL", claim, description))
    print("\n%d checks, %d failed" % (len(results), len(failed)))

    if tables:
        print("\n### Namespaces opened in two or more files\n")
        print("| Namespace (relative to the file's own) | Files |")
        print("| --- | --- |")
        index = {}
        for k, s in opened.items():
            for ns in s:
                index.setdefault(ns, []).append(k)
        for ns, where in sorted(index.items(), key=lambda kv: (-len(kv[1]), kv[0])):
            if len(where) > 1:
                print("| %s | %d: %s |" % (ns, len(where), ", ".join(sorted(where))))
        print("\n### Namespaces opened in exactly one file\n")
        print("| File | Namespaces |")
        print("| --- | --- |")
        for k in sorted(opened):
            single = sorted(ns for ns in opened[k] if len(index[ns]) == 1)
            if single:
                print("| %s | %s |" % (k, ", ".join(single)))
        print("\n### Declarations in Arithmetic.MilnorWood, in file order\n")
        print(", ".join(mw))
    return 1 if failed else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main(sys.argv))
