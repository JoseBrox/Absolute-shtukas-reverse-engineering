#!/usr/bin/env python3
"""Pair a verified equation-first structural PDF with its reproducible manifest.

Without --outdir this runner is read-only. With --outdir it makes an entirely
new scratch directory outside --repo. It never writes to the source edition.
The PDF is not ready to land until the fresh output pair passes release QA.
"""
import argparse, ast, ctypes.util, hashlib, json, pathlib, re, subprocess, sys
import fitz

PROBE_SHA = "9e6ce685c9db87f197d0f327d30a41ffff0ef3de8cedd0464cc7f3d3318f46db"
PROBE_RELEASE_PATH = "manuscript/print/compact-rebuild-pdf-structural.py"
TYPES = ("original", "id", "raw", "shape", "keys", "keyshape")
digest = lambda b: hashlib.sha256(b).hexdigest()

def one(regex, lines):
    matched = [m for line in lines if (m := re.fullmatch(regex, line))]
    if len(matched) != 1:
        raise RuntimeError(f"Expected exactly one validated receipt line: {regex}")
    return matched[0].groups()

def main():
    if not __debug__:
        raise RuntimeError("Run without Python optimization")
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo", type=pathlib.Path, required=True)
    p.add_argument("--compactor", required=True, help="exact probe file, or '-' for exact bytes on stdin")
    p.add_argument("--expected-source-sha", required=True)
    p.add_argument("--expected-manifest-sha", required=True)
    p.add_argument("--outdir", type=pathlib.Path, help="fresh approved scratch outside repo; omit for read-only check")
    source = p.add_mutually_exclusive_group(required=True)
    source.add_argument("--source", type=pathlib.Path)
    source.add_argument("--git-file", help="full immutable commit:path to PDF")
    manifests = p.add_mutually_exclusive_group(required=True)
    manifests.add_argument("--source-manifest", type=pathlib.Path)
    manifests.add_argument("--git-manifest", help="full immutable commit:path to source manifest")
    a = p.parse_args()
    repo = a.repo.resolve(strict=True)
    probe = sys.stdin.buffer.read() if a.compactor == "-" else pathlib.Path(a.compactor).read_bytes()
    if digest(probe) != PROBE_SHA:
        raise RuntimeError("Compactor source pin mismatch")
    if a.git_file is not None:
        if a.git_manifest is None or any(re.fullmatch(r"[a-f0-9]{40}:[^\n]+", v) is None for v in (a.git_file, a.git_manifest)) or a.git_file.split(":",1)[0] != a.git_manifest.split(":",1)[0]:
            raise RuntimeError("Use the same full immutable commit for Git PDF and manifest")
        original_manifest = subprocess.check_output(["git", "-C", str(repo), "show", a.git_manifest])
        choice = ["--git-file", a.git_file]
    else:
        if a.source_manifest is None:
            raise RuntimeError("Use an explicit local manifest for a local PDF")
        original_manifest = a.source_manifest.read_bytes()
        choice = ["--source", str(a.source.resolve(strict=True))]
    if digest(original_manifest) != a.expected_manifest_sha:
        raise RuntimeError("Ancestor source manifest pin mismatch")
    old = json.loads(original_manifest)
    packed = old.get("pdf_compaction", {})
    if old.get("edition") != "rebuild" or old.get("outputs", {}).get("manuscript.pdf") != a.expected_source_sha or not {"secondary", "deduplication"} <= packed.keys() or "structural_object_streams" in packed:
        raise RuntimeError("Need the exact original equation-first manifest after the three already verified lossless passes")
    out = None
    if a.outdir is not None:
        out = a.outdir.resolve()
        if out.is_relative_to(repo) or a.outdir.is_symlink() or out.exists():
            raise RuntimeError("Use a fresh scratch directory outside the managed checkout")
        out.mkdir(exist_ok=False)
    args = [sys.executable, "-I", "-B", "-c", probe.decode("utf-8"), "--repo", str(repo), "--expected-sha", a.expected_source_sha, *choice]
    if out is not None:
        args += ["--output", str(out / "manuscript.pdf")]
    process = subprocess.run(args, stdin=subprocess.DEVNULL, capture_output=True, check=True)
    if process.stderr:
        raise RuntimeError(process.stderr.decode("utf-8","replace"))
    txt = process.stdout.decode("utf-8")
    print(txt, end="")
    lines = txt.splitlines()
    oldsize, oldsha, pages, body, groups = one(r"base (\d+) ([0-9a-f]{64}) (\d+) (\d+) (\d+) Counter\(.+", lines)
    mode, size, final = one(r"winner (\('[a-z]+', (?:True|False)\)) (\d+) ([0-9a-f]{64})", lines)
    order, predictor = ast.literal_eval(mode)
    dstbytes, dstsha = one(r"independent tool equality pdfinfo (\d+) ([0-9a-f]{64})", lines)
    textbytes, textsha = one(r"independent tool equality pdftotext (\d+) ([0-9a-f]{64})", lines)
    if oldsha != a.expected_source_sha or order not in TYPES or int(size) >= min(1<<24, int(oldsize)) or "Strict xref/trailer and ObjStm allowlists, direct lengths, source generation and no signature/association/trust markers passed" not in lines or "ALL nonstructural object definitions and encoded streams EXACT" not in lines or len([x for x in lines if x.startswith("Lossless exhaustively validated: ")]) != 1:
        raise RuntimeError("No compatible, independently validated, strictly smaller structural result")
    rider = {
        "format": 1,
        "method": "original-object-identities-and-body-bytes; structural-object-stream-and-xref-repacking-only",
        "script": PROBE_RELEASE_PATH, "script_sha256": PROBE_SHA,
        "input_sha256": oldsha, "input_bytes": int(oldsize),
        "input_source_manifest_sha256": a.expected_manifest_sha,
        "output_sha256": final, "output_bytes": int(size),
        "pymupdf": fitz.VersionBind, "libdeflate_library": ctypes.util.find_library("deflate"), "compression_level": 12,
        "config": {"object_order": order, "compressed_object_count": int(body), "object_stream_groups": int(groups), "highest_group_capacity": 256, "xref_widths": [1,3,1], "xref_predictor": 12 if predictor else 1},
        "verification": {"strict_xref_trailer_objstm_allowlists_and_no_trust_fields": True, "all_nonstructural_object_definitions_and_encoded_streams_exact": True, "page_count": int(pages), "poppler_names_bytes": int(dstbytes), "poppler_names_sha256": dstsha, "poppler_layout_bytes": int(textbytes), "poppler_layout_sha256": textsha}
    }
    packed["structural_object_streams"] = rider
    old["outputs"]["manuscript.pdf"] = final
    result = (json.dumps(old, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()
    if out is not None:
        pdf = out / "manuscript.pdf"
        if pdf.stat().st_size != int(size) or digest(pdf.read_bytes()) != final:
            raise RuntimeError("Written scratch PDF disagrees with exact validated receipt")
        with (out / "sources.json").open("xb") as f:
            f.write(result)
        if (out / "sources.json").read_bytes() != result:
            raise RuntimeError("Written scratch manifest disagrees")
    print("structural_receipt", json.dumps(rider, sort_keys=True))
    print("resulting_source_manifest", len(result), digest(result))

if __name__ == "__main__":
    main()
