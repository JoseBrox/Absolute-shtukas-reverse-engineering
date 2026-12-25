#!/usr/bin/env python3
"""Losslessly deduplicate PDF objects after the secondary packing pass.

Run from the repository root with PyMuPDF installed:
    python3 manuscript/print/compact-rebuild-pdf-dedup.py
The rebuild source manifest records the input and final PDF digests.
"""
import hashlib
import json
from pathlib import Path
import tempfile

import fitz


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    directory = Path(__file__).resolve().parent / "rebuild"
    pdf = directory / "manuscript.pdf"
    mp = directory / "sources.json"
    manifest = json.loads(mp.read_text(encoding="utf-8"))
    input_hash = sha(pdf)
    if manifest["outputs"]["manuscript.pdf"] != input_hash:
        raise RuntimeError("The PDF does not match the source manifest")
    compaction = manifest.get("pdf_compaction", {})
    if "secondary" not in compaction:
        raise RuntimeError("Run compact-rebuild-pdf-strong.py first")
    if "deduplication" in compaction:
        print("PDF already deduplicated and matches the source manifest.")
        return
    with tempfile.TemporaryDirectory(dir=directory) as tmp:
        packed = Path(tmp) / "packed.pdf"
        with fitz.open(pdf) as doc:
            doc.save(packed, garbage=4, deflate=True, no_new_id=True,
                     use_objstms=1, compression_effort=100)
        if packed.stat().st_size >= pdf.stat().st_size:
            raise RuntimeError("The deduplicated PDF is not smaller")
        compaction["deduplication"] = {
            "script": "manuscript/print/compact-rebuild-pdf-dedup.py",
            "script_sha256": sha(Path(__file__)),
            "pymupdf": fitz.VersionBind,
            "input_sha256": input_hash,
        }
        manifest["outputs"]["manuscript.pdf"] = sha(packed)
        packed.replace(pdf)
        mp.write_text(json.dumps(manifest, ensure_ascii=False, sort_keys=True,
                                 indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
