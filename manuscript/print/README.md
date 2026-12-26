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

### AP28N header links

For AP28N only, apply the [header-link correction](repair-ap28n-header-links.py)
before packing when the manifest records `pdf_header_link_cleanup`. The
script checks the exact stock .60in PDF and manifest and the exact verified
.70in comparison of the same AP28N source build, not an earlier release.
It removes eleven unintended running-header click targets. It leaves the
TeX, printed page content, and authored body links unchanged.

```sh
python3 manuscript/print/repair-ap28n-header-links.py   --input "$stock60/manuscript.pdf" --manifest "$stock60/sources.json"   --reference "$verified70/manuscript.pdf" --output "$tmp/ap28n-header-clean"
```

Use PyMuPDF 1.26.6 (MuPDF 1.26.11), retain the AP28N .60in TeX, and run the
ordinary packing steps on the corrected scratch PDF and its new manifest
together. The correction does not apply to other releases.

### AP28O fixed-width A4 PDF

The equation-first AP28O edition uses A4 while retaining the stock 6.5in
text measure and 1in right margin. The original foundations edition is
unchanged. To recover the checked AP28O navigation, apply its
[link correction](repair-ap28o-a4-navigation-links.py) before packing when
the source manifest names that script. It accepts only the exact unpacked
A4 PDF and its original build manifest. The seven removed rectangles cover
only running headers or the printed footer, with both pieces of each authored
body link retained. The source, TeX, printed content, and logical destinations
are unchanged by the correction.

```sh
python3 manuscript/print/repair-ap28o-a4-navigation-links.py \
  --input "$stock/manuscript.pdf" --manifest "$stock/sources.json" \
  --output "$tmp/ap28o-a4-links-clean"
```

Use PyMuPDF 1.26.6 (MuPDF 1.26.11), then pack the corrected PDF and its
manifest together. Do not apply a revision-specific link correction to a
different build or geometry.

### AP28P fixed-width A4 PDF

For the exact unpacked AP28P PDF and source manifest, use the
[AP28P link correction](repair-ap28p-a4-navigation-links.py) before
packing. The correction retains every authored action and removes only
seven verified running-header or footer continuation rectangles.
Then use the ordinary and structural packing steps below, followed by
the extra pass with `--zopfli-rounds 18` for the published AP28P artifact.

### AP28Q fixed-width A4 PDF

AP28Q keeps the A4 text width and right measure used in AP28P. A smaller
vertical margin reduces the page count without changing the manuscript
text or its Guide. For the exact unpacked AP28Q PDF and source manifest, use
[the AP28Q navigation correction](repair-ap28q-a4-vertical-navigation-links.py)
before packing. It preserves all authored links and removes seven verified
running-header continuation rectangles. Then run the ordinary and structural
packing steps below. Keep the unmodified structural output as the fourth
pass and the usual extra pass with `--zopfli-rounds 18` as the comparison
artifact. Finish with the [AP28Q structural ordering search](compact-ap28q-verified-structural-ordering.py),
pointing `--fourth` and `--ordinary-fifth` at those exact artifact directories.
This final step changes only structural object-stream ordering and compression,
not the rendered or authored contents.

## Optional lossless PDF packing

For the equation-first PDF only, the three existing packing passes retain the
same page layout. If a smaller single PDF is needed after those passes, the
[structural packer](compact-rebuild-pdf-structural.py) rewrites only PDF object
streams and the cross-reference table. It retains the original object IDs and
content streams. It refuses documents outside its supported unsigned,
unencrypted layout and verifies the result before creating any output. It does
not change an edition’s TeX, source proofs, layout, fonts, or bookmarks.

Run these commands from the repository root after building the rebuild edition.
The structural check uses Python without optimization, PyMuPDF, libdeflate,
and Poppler’s `pdfinfo` and `pdftotext`. The checked release toolchain
uses PyMuPDF 1.26.6, libdeflate 1.23, `pdfinfo` 26.05.0 and
`pdftotext` 25.03.0.

```sh
python3 manuscript/print/compact-rebuild-pdf.py
python3 manuscript/print/compact-rebuild-pdf-strong.py
python3 manuscript/print/compact-rebuild-pdf-dedup.py
pdf=manuscript/print/rebuild/manuscript.pdf
manifest=manuscript/print/rebuild/sources.json
tmp="$(mktemp -d)"
python3 manuscript/print/record-rebuild-pdf-structural.py \
  --repo . --compactor manuscript/print/compact-rebuild-pdf-structural.py \
  --source "$pdf" --source-manifest "$manifest" \
  --expected-source-sha "$(sha256sum "$pdf" | cut -d' ' -f1)" \
  --expected-manifest-sha "$(sha256sum "$manifest" | cut -d' ' -f1)" \
  --outdir "$tmp/verified"
```

This last command leaves the edition alone. It writes the verified PDF and
matching manifest to the new scratch directory. After checking both, adopt
them together; do not adopt a packed PDF with the old manifest. The new
manifest records the precise input and script digests, packing options, and
independent output checks.

If the verified structural edition still needs a smaller file, an optional
[fifth lossless pass](compact-rebuild-pdf-structural-extra.py) accepts only
an exact verified structural PDF and its source manifest. It keeps the normal
build and structural verifier unchanged, and checks all page resources, fonts,
layout text, links, named destinations, and bookmarks before writing a separate
PDF and manifest. It is not a general PDF converter. Use the same tool versions
as above with the pinned libdeflate and Zopfli builds checked by the script.

From the repository root, copy the exact generated `manuscript.tex` into the
verified temporary directory from the preceding example. Run the supplement:

```sh
cp manuscript/print/rebuild/manuscript.tex "$tmp/verified/"
python3 manuscript/print/compact-rebuild-pdf-structural-extra.py \
  --repo . --source-dir "$tmp/verified" \
  --expected-source-sha "$(sha256sum "$tmp/verified/manuscript.pdf" | cut -d' ' -f1)" \
  --expected-manifest-sha "$(sha256sum "$tmp/verified/sources.json" | cut -d' ' -f1)" \
  --outdir "$tmp/verified-extra"
```

If the manifest records `zopfli18` in the fifth pass, add
`--zopfli-rounds 18` to reproduce that verified packing. The default still
uses six iterations. The optional pass keeps the smaller exact encoding
for each structural stream.

As with the previous pass, adopt both outputs together only after verification.

For introductory examples without the proofs, use the [original guide](../../GUIDE.md) and [equation-first guide](../../research/foundations-rebuild/GUIDE.md). See the [manuscript index](../README.md) for historical chapters and the [claim and proof ledger](../STATUS.md) for the limits of each claim.
