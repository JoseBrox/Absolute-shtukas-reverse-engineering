#!/usr/bin/env python3
"""Losslessly pack the equation-first PDF after manuscript/print/build.py.

Run from the repository root with PyMuPDF and libdeflate installed:
    python3 manuscript/print/compact-rebuild-pdf.py

Run the standard builder first, then this step, to reproduce the compact
release. This script checks the builder's PDF digest before changing bytes.
The navigation baseline, input pins and TeX output stay unchanged.
"""
import ctypes
import ctypes.util
import hashlib
import json
from pathlib import Path
import tempfile
import zlib

import fitz


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def encode(manifest):
    return (json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()


def compact(source, destination):
    lib = ctypes.CDLL(ctypes.util.find_library("deflate") or "libdeflate.so.0")
    alloc = lib.libdeflate_alloc_compressor
    alloc.argtypes = [ctypes.c_int]
    alloc.restype = ctypes.c_void_p
    bound = lib.libdeflate_zlib_compress_bound
    bound.argtypes = [ctypes.c_void_p, ctypes.c_size_t]
    bound.restype = ctypes.c_size_t
    compress = lib.libdeflate_zlib_compress
    compress.argtypes = [ctypes.c_void_p, ctypes.c_char_p, ctypes.c_size_t, ctypes.c_void_p, ctypes.c_size_t]
    compress.restype = ctypes.c_size_t
    free = lib.libdeflate_free_compressor
    free.argtypes = [ctypes.c_void_p]
    handle = alloc(12)
    if not handle:
        raise RuntimeError("Could not allocate the libdeflate compressor")
    try:
        with fitz.open(source) as document:
            for n in range(1, document.xref_length()):
                if not document.xref_is_stream(n):
                    continue
                if document.xref_get_key(n, "Filter") != ("name", "/FlateDecode"):
                    continue
                if document.xref_get_key(n, "DecodeParms")[0] != "null":
                    continue
                if document.xref_get_key(n, "Type") in (("name", "/XRef"), ("name", "/ObjStm")):
                    continue
                original = document.xref_stream_raw(n)
                raw = document.xref_stream(n)
                output = ctypes.create_string_buffer(bound(handle, len(raw)))
                size = compress(handle, raw, len(raw), output, len(output))
                if not size or size >= len(original):
                    continue
                data = output.raw[:size]
                if zlib.decompress(data) != raw:
                    raise RuntimeError(f"Compression changed the contents of stream {n}")
                document.update_stream(n, data, compress=0)
                document.xref_set_key(n, "Filter", "/FlateDecode")
                if document.xref_stream(n) != raw:
                    raise RuntimeError(f"PDF writer changed the contents of stream {n}")
            document.save(destination, garbage=2, deflate=True, no_new_id=True,
                          use_objstms=1, compression_effort=100)
    finally:
        free(handle)


def main():
    directory = Path(__file__).resolve().parent / "rebuild"
    pdf = directory / "manuscript.pdf"
    manifest_path = directory / "sources.json"
    manifest = json.loads(manifest_path.read_bytes())
    original_hash = sha(pdf)
    if original_hash != manifest["outputs"]["manuscript.pdf"]:
        raise RuntimeError("The PDF does not match the source manifest")
    if "pdf_compaction" in manifest:
        print("PDF is already compact and matches the source manifest.")
        return
    with tempfile.TemporaryDirectory(dir=directory) as tmp:
        packed = Path(tmp) / "packed.pdf"
        compact(pdf, packed)
        if packed.stat().st_size >= pdf.stat().st_size:
            raise RuntimeError("The packed PDF is not smaller")
        manifest["pdf_compaction"] = {
            "script": "manuscript/print/compact-rebuild-pdf.py",
            "script_sha256": sha(Path(__file__)),
            "pymupdf": fitz.VersionBind,
            "deflate_level": 12,
            "input_sha256": original_hash,
        }
        manifest["outputs"]["manuscript.pdf"] = sha(packed)
        packed.replace(pdf)
        manifest_path.write_bytes(encode(manifest))


if __name__ == "__main__":
    main()
