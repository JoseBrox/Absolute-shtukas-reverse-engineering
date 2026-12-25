#!/usr/bin/env python3
"""Reproducibly pack the equation-first PDF more tightly, without changing page streams.

Run from the repository root after build.py and compact-rebuild-pdf.py:
    python3 manuscript/print/compact-rebuild-pdf-strong.py

Requires PyMuPDF and libzopfli. The source manifest records the intermediate
and final digests. Source pins, TeX, metadata, destinations and page content
stay unchanged.
"""
from concurrent.futures import ThreadPoolExecutor
import ctypes as C
import ctypes.util
import hashlib
import json
import tempfile
from pathlib import Path
import zlib
import fitz

class Options(C.Structure):
    _fields_ = [(x,C.c_int) for x in ('verbose','verbose_more','numiterations','blocksplitting','blocksplittinglast','blocksplittingmax')]

def compact(source, destination):
    lib = C.CDLL(ctypes.util.find_library("zopfli") or "libzopfli.so.1")
    libc = C.CDLL(None)
    free = libc.free
    free.argtypes = [C.c_void_p]
    free.restype = None
    opts = lib.ZopfliInitOptions
    opts.argtypes = [C.POINTER(Options)]
    opts.restype = None
    zf = lib.ZopfliCompress
    zf.argtypes = [C.POINTER(Options),C.c_int,C.c_char_p,C.c_size_t,C.POINTER(C.c_void_p),C.POINTER(C.c_size_t)]
    zf.restype = None

    def tighter(item):
        n, data, old_size = item
        output = C.c_void_p()
        size = C.c_size_t()
        option = Options()
        opts(C.byref(option))
        option.numiterations = 6
        zf(C.byref(option), 1, data, len(data), C.byref(output), C.byref(size))
        try:
            if not size.value or size.value >= old_size:
                return None
            b = C.string_at(output, size.value)
            if zlib.decompress(b) != data:
                raise RuntimeError(f"Original bytes changed at PDF stream {n}")
            return n, b, data, old_size
        finally:
            free(output)

    total = 0
    with fitz.open(source) as d, ThreadPoolExecutor(4) as executor:
        inputs = [(n, d.xref_stream(n), len(d.xref_stream_raw(n)))
                  for n in range(1, d.xref_length()) if d.xref_is_stream(n)
                  and d.xref_get_key(n, "Filter") == ("name", "/FlateDecode")
                  and d.xref_get_key(n, "DecodeParms")[0] == "null"
                  and d.xref_get_key(n, "Type") not in (("name", "/XRef"), ("name", "/ObjStm"))]
        for out in executor.map(tighter, inputs):
            if out is not None:
                n,b,old,old_size = out
                d.update_stream(n, b, compress=0)
                d.xref_set_key(n, "Filter", "/FlateDecode")
                if d.xref_stream(n) != old:
                    raise RuntimeError(f"PDF writer failed exact stream identity at stream {n}")
                total += old_size - len(b)
        d.save(destination, garbage=2, deflate=True, no_new_id=True, use_objstms=1, compression_effort=100)
    print(total, source.stat().st_size, destination.stat().st_size)

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    directory = Path(__file__).resolve().parent / "rebuild"
    pdf = directory / "manuscript.pdf"
    mp = directory / "sources.json"
    manifest = json.loads(mp.read_bytes())
    original_hash = sha(pdf)
    if manifest["outputs"]["manuscript.pdf"] != original_hash:
        raise RuntimeError("The PDF does not match the source manifest")
    compaction = manifest.get("pdf_compaction")
    if compaction is None:
        raise RuntimeError("Run compact-rebuild-pdf.py first")
    if "secondary" in compaction:
        print("PDF already has the secondary packing and matches the source manifest.")
        return
    with tempfile.TemporaryDirectory(dir=directory) as tmp:
        packed = Path(tmp) / "packed.pdf"
        compact(pdf, packed)
        if packed.stat().st_size >= pdf.stat().st_size:
            raise RuntimeError("The secondary packed PDF is not smaller")
        compaction["secondary"] = {
            "script": "manuscript/print/compact-rebuild-pdf-strong.py",
            "script_sha256": sha(Path(__file__)),
            "pymupdf": fitz.VersionBind,
            "zopfli_iterations": 6,
            "input_sha256": original_hash,
        }
        manifest["outputs"]["manuscript.pdf"] = sha(packed)
        packed.replace(pdf)
        mp.write_text(json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
