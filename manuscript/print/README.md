# The two foundations manuscripts

These are separate, evolving research editions. Each has an introduction, an ordered body of full proof modules, a bibliography, and a compiled PDF. The common research ledger specifies the status and dependencies of individual results. Neither edition claims a finished foundation.

| Edition | Editable Markdown | Compilable LaTeX | Compiled paper |
| --- | --- | --- | --- |
| **Original marked geometry and Witt coefficients** | [Introduction](native/intro.md), [proof order](native/proofs.tsv), [bibliography](native/bibliography.md) | [TeX](native/manuscript.tex) | [PDF](native/manuscript.pdf) |
| **Equation-first foundations (AP-007)** | [Introduction](rebuild/intro.md), [proof order](rebuild/proofs.tsv), [bibliography](rebuild/bibliography.md) | [TeX](rebuild/manuscript.tex) | [PDF](rebuild/manuscript.pdf) |

The proof order lists the repository Markdown modules included in full, in reading order. Those modules remain editable where they are first published. Their statements, proofs, attribution and scope are the text used to build the papers, not links substituted for proofs. Imported results are cited as inputs; examples, conditional deductions and open questions are marked as such. Superseded attempts stay in the research record, not in the active proof chain.

## Updating an edition

1. Edit the canonical Markdown proof, or add a new module and list it in the appropriate edition's `proofs.tsv` (path, tab, section title).
2. Update the introduction, bibliography and status ledger if the dependency, scope or reading order changes. Keep the two foundations separate. A comparison belongs in both editions only when its common objects and preserved data have been proved.
3. Build from the repository root with Pandoc and XeLaTeX, and verify the resulting TeX and PDF. Commit affected Markdown, the manifest, TeX, and PDF **together**. Never hand-edit generated files.

```sh
python3 manuscript/print/build.py --edition all --engine xelatex --strict-links --no-combined
python3 manuscript/print/build.py --edition all --engine xelatex --strict-links --check
```

Use Pandoc 3.1.11.1 and XeLaTeX (TeX Live 2025) to reproduce this edition. The check regenerates the outputs in a temporary directory, validates the canonical source digests, and does not change the tracked copies. See each edition’s `sources.json` for exact tool versions and source inputs.

For introductory examples without the proofs, use the [original guide](../../GUIDE.md) and [equation-first guide](../../research/foundations-rebuild/GUIDE.md). See the [manuscript index](../README.md) for historical chapters and the [claim and proof ledger](../STATUS.md) for the limits of each claim.
