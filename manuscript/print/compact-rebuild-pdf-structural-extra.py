#!/usr/bin/env python3
"""Optional fifth pass for an exact, previously verified v2 structural PDF.

Run read-only by default. An optional output is a fresh disposable directory
outside the repository; the checkout, source bundle, and normal v2 are never
changed. The full stock v2 verification runs before any output is written.
"""
import argparse
import contextlib
import ctypes
import io
import json
import hashlib
from pathlib import Path
import re
import subprocess
import sys
import zlib

BASE = "manuscript/print/rebuild/"
V2_PATH = "manuscript/print/compact-rebuild-pdf-structural.py"
V2_SHA = "9e6ce685c9db87f197d0f327d30a41ffff0ef3de8cedd0464cc7f3d3318f46db"
SELF_PATH = "manuscript/print/compact-rebuild-pdf-structural-extra.py"
V2_KEY = "structural_object_streams"
EXTRA_KEY = "structural_object_streams_supplement"
V2_METHOD = "original-object-identities-and-body-bytes; structural-object-stream-and-xref-repacking-only"
DEFLATE = Path("/lib/x86_64-linux-gnu/libdeflate.so.0")
DEFLATE_SHA = "1f21f19cb8406b030cdf01b598ff399e084618e53164b56c813d8c2cd6e88aca"
ZOPFLI = Path("/lib/libzopfli.so.1")
ZOPFLI_SHA = "483923aa67eca6d68266bc4c4a81d0da3532a5ccee512511cc3c328548c6d510"
OUTPUTS = {"combined.md", "manuscript.tex", "manuscript.pdf"}
TOOLS = {"pdfinfo": "26.05.0", "pdftotext": "25.03.0"}
SHA = re.compile(r"[0-9a-f]{64}")
V2_CONFIG = {"object_order", "compressed_object_count", "object_stream_groups",
             "highest_group_capacity", "xref_widths", "xref_predictor"}
V2_VERIFICATION = {"strict_xref_trailer_objstm_allowlists_and_no_trust_fields",
                   "all_nonstructural_object_definitions_and_encoded_streams_exact",
                   "page_count", "poppler_names_bytes", "poppler_names_sha256",
                   "poppler_layout_bytes", "poppler_layout_sha256"}

def sha(b):
    return hashlib.sha256(b).hexdigest()

def encode(x):
    return (json.dumps(x, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()

def need(value, message):
    if not value:
        raise ValueError(message)

def git_file(repo, rev, filename):
    # The caller designates one immutable revision; document paths are fixed.
    return subprocess.check_output(["git", "--no-optional-locks", "-C", str(repo),
                                    "show", f"{rev}:{BASE}{filename}"])

def parse_manifest(manifest_bytes, data, text_files, expect_manifest, expect_pdf):
    need(SHA.fullmatch(expect_manifest) and sha(manifest_bytes) == expect_manifest,
         "Ancestor manifest digest differs")
    need(SHA.fullmatch(expect_pdf) and sha(data) == expect_pdf, "Ancestor PDF digest differs")
    m = json.loads(manifest_bytes)
    need(m["edition"] == "rebuild" and m["format"] == 1 and set(m["outputs"]) == OUTPUTS,
         "Input is not the exact equation-first format-1 build")
    need(m["outputs"]["manuscript.pdf"] == expect_pdf, "Manifest does not bind supplied PDF")
    need("manuscript.tex" in text_files and set(text_files) <= OUTPUTS - {"manuscript.pdf"} and
         all(SHA.fullmatch(m["outputs"][key]) for key in OUTPUTS) and
         all(sha(b) == m["outputs"][key] for key, b in text_files.items()),
         "Ancestor TeX or Markdown digest differs")
    chain = m["pdf_compaction"]
    need({"secondary", "deduplication", V2_KEY} <= chain.keys() and EXTRA_KEY not in chain,
         "Need exactly one existing v2 structural rider and no prior supplement")
    v2 = chain[V2_KEY]
    need(v2["format"] == 1 and v2["method"] == V2_METHOD and
         v2["script"] == V2_PATH and v2["script_sha256"] == V2_SHA and
         v2["libdeflate_library"] == "libdeflate.so.0" and
         v2["pymupdf"] == "1.26.6" and v2["compression_level"] == 12,
         "Unrecognized ancestor v2 script or configuration")
    need(v2["output_sha256"] == expect_pdf and v2["output_bytes"] == len(data) and
         len(data) < min(1 << 24, v2["input_bytes"]) and
         SHA.fullmatch(v2["input_sha256"]) and SHA.fullmatch(v2["input_source_manifest_sha256"]),
         "Unrecognized ancestor v2 bytes or predecessor identity")
    c, v = v2["config"], v2["verification"]
    need(set(c) == V2_CONFIG and c["xref_widths"] == [1,3,1] and c["xref_predictor"] in (1,12)
         and c["highest_group_capacity"] == 256 and c["object_stream_groups"] > 0
         and c["compressed_object_count"] > 0 and
         c["object_order"] in {"original","id","raw","shape","keys","keyshape"},
         "Unsupported v2 object-stream or xref encoding")
    need(set(v) == V2_VERIFICATION and v["strict_xref_trailer_objstm_allowlists_and_no_trust_fields"] is True
         and v["all_nonstructural_object_definitions_and_encoded_streams_exact"] is True
         and all(type(v[k]) is int and v[k] > 0 for k in ("page_count","poppler_names_bytes","poppler_layout_bytes"))
         and all(SHA.fullmatch(v[k]) for k in ("poppler_names_sha256","poppler_layout_sha256")),
         "Ancestor v2 verification receipt is incomplete")
    return m, v2

def dependencies():
    import fitz
    need((fitz.VersionBind, fitz.VersionFitz) == ("1.26.6", "1.26.11"), "PyMuPDF/MuPDF version differs")
    for path, want in ((DEFLATE, DEFLATE_SHA), (ZOPFLI, ZOPFLI_SHA)):
        need(sha(path.read_bytes()) == want, "Compression library digest differs: " + str(path))
    for name, want in TOOLS.items():
        p = subprocess.run([name, "-v"], capture_output=True, check=True)
        s = (p.stdout + p.stderr).decode().splitlines()[0]
        need(s == f"{name} version {want}", "Poppler program version differs: " + name)

def total_replacement(src, before, after):
    need(src.count(before) == 1, "Pinned core adapter could not identify one exact span")
    return src.replace(before, after, 1)

class Options(ctypes.Structure):
    _fields_ = [(k, ctypes.c_int) for k in ("verbose", "verbose_more", "numiterations",
                 "blocksplitting", "blocksplittinglast", "blocksplittingmax")]

def zopfli_encoder(ordinary, rounds):
    lib = ctypes.CDLL(str(ZOPFLI))
    init = lib.ZopfliInitOptions
    init.argtypes = [ctypes.POINTER(Options)]
    init.restype = None
    f = lib.ZopfliCompress
    f.argtypes = [ctypes.POINTER(Options), ctypes.c_int, ctypes.c_char_p, ctypes.c_size_t,
                  ctypes.POINTER(ctypes.c_void_p), ctypes.POINTER(ctypes.c_size_t)]
    f.restype = None
    free = ctypes.CDLL(None).free
    free.argtypes = [ctypes.c_void_p]
    free.restype = None
    def encode_z(data):
        best = ordinary(data)
        for it in rounds:
            buf, n, options = ctypes.c_void_p(), ctypes.c_size_t(), Options()
            init(ctypes.byref(options))
            options.numiterations = it
            f(ctypes.byref(options), 1, data, len(data), ctypes.byref(buf), ctypes.byref(n))
            try:
                need(buf.value is not None and n.value > 0, "Zopfli output is empty")
                got = ctypes.string_at(buf, n.value)
            finally:
                free(buf)
            need(zlib.decompress(got) == data, "Zopfli changed an original decoded sequence")
            if len(got) < len(best):
                best = got
        return best
    return encode_z

def adaptive_rows(data, cols):
    # PNG filter selection based solely on the number of literal zero deltas;
    # smallest filter number breaks ties.  Filter bytes carry exact inversion.
    need(len(data) % cols == 0, "Truncated PNG xref rows")
    prior = bytes(cols)
    output = bytearray()
    for i in range(0, len(data), cols):
        row = data[i:i+cols]
        left, toward = bytes(1) + row[:-1], bytes(1) + prior[:-1]
        sub, up, avg, paeth = [], [], [], []
        for v, a, b, c in zip(row, left, prior, toward, strict=True):
            guess = a+b-c
            pa, pb, pc = abs(guess-a), abs(guess-b), abs(guess-c)
            p = a if pa <= pb and pa <= pc else (b if pb <= pc else c)
            sub.append((v-a)&255)
            up.append((v-b)&255)
            avg.append((v-(a+b)//2)&255)
            paeth.append((v-p)&255)
        options = [row, bytes(sub), bytes(up), bytes(avg), bytes(paeth)]
        choice = max(range(5), key=lambda k: options[k].count(0))
        output.append(choice)
        output.extend(options[choice])
        prior = row
    return bytes(output)

def select(data, orders, objs, qr, build, z, rounds):
    # Prefer the stable inherited keys on ties. A candidate may reorder only
    # compressed object bodies, never IDs or their underlying literal bytes.
    fine = sorted(objs, key=lambda n: (qr(objs[n])[:2], n, qr(objs[n])))
    choices = {"keys": orders["keys"], "keys-2-by-id": fine, "original": orders["original"]}
    measured = []
    for order, seq in choices.items():
        for pred in (12,15):
            blob, packed, xr = build(seq, pred=pred)
            measured.append((len(blob), order, pred, blob, packed, xr))
    _, order, pred, blob, packed, xr = min(measured, key=lambda x: x[0])
    alt, apacked, axr = build(choices[order], compression=zopfli_encoder(z, rounds), pred=pred)
    if len(alt) < len(blob):
        blob, packed, xr, method = alt, apacked, axr, "min(libdeflate12,"+",".join(f"zopfli{it}" for it in rounds)+")"
    else:
        method = "libdeflate12"
    need(len(blob) < len(data), "No strictly smaller fifth-pass result; keep stock v2")
    return ((order,pred,method), blob), {"objstm_payload_bytes": packed, "xref_payload_bytes": xr}

def adapt_core(core):
    need(sha(core) == V2_SHA, "V2 core digest differs")
    s = core.decode()
    def change(a, b):
        nonlocal s
        s = total_replacement(s, a, b)
    start, end = s.index("if args.git_file:"), s.index("if sha(data)!=args.expected_sha:")
    change(s[start:end], "data=SOURCE_BYTES\n")
    change("rawlib=ct.CDLL(cu.find_library('deflate'))", "rawlib=ct.CDLL(DEFLATE_PATH)")
    change("assert d.xref_get_key(xref,'DecodeParms')==('null','null')",
           "dp=d.xref_get_key(xref,'DecodeParms')\n"
           "if INPUT_PRED==1: assert dp==('null','null')\n"
           "else: assert dp[0]=='dict' and re.sub(r'\\s+','',dp[1])=='<</Predictor12/Columns5>>'")
    change("ws=listints(key(xref,'W'));assert ws==[1,4,1],ws",
           "ws=listints(key(xref,'W'));assert ws==[1,3,1],ws")
    change("[(0,1),(1,5),(5,6)]", "[(0,1),(1,4),(4,5)]")
    change("tails.append(raw); tails.append(b'\\n');p0+=len(raw)+1",
           "assert raw[-1:] in b' \\r\\n\\t'; tails.append(raw);p0+=len(raw)")
    change(""" if pred:
  xc=compression(predictor(newraw,2+w2))
  dp=f'/DecodeParms<</Predictor 12/Columns {2+w2}>>'
 else: xc=compression(newraw);dp=''
""", """ assert w2==3 and pred in (12,15)
 source=(predictor(newraw,2+w2) if pred==12 else ADAPTIVE(newraw,2+w2))
 xc=compression(source)
 dp=f'/DecodeParms<</Predictor {pred}/Columns {2+w2}>>'
""")
    start=s.index("best=(None,data)\n")
    end=s.index("blob=best[1]; print",start)
    change(s[start:end], "best,selected=SELECT(data,orders,objs,qr,build,z)\n")
    # The absence of the core's --output is intentional: verify and return bytes
    # to this wrapper, which checks the ancestor receipt before writing a pair.
    return s

def run_core(core, pdf, v2, rounds):
    deps = {"SOURCE_BYTES": pdf, "DEFLATE_PATH": str(DEFLATE),
            "INPUT_PRED": v2["config"]["xref_predictor"],
            "ADAPTIVE": adaptive_rows, "SELECT": lambda *args: select(*args, rounds=rounds), "__name__": "__main__"}
    saved = sys.argv
    out = io.StringIO()
    try:
        # --source is a syntactic placeholder only; input was validated above.
        sys.argv = ["verified-v2-adapter", "--source", "unused", "--expected-sha", sha(pdf)]
        with contextlib.redirect_stdout(out):
            try:
                exec(compile(adapt_core(core), V2_PATH, "exec"), deps)
            except AssertionError as e:
                raise ValueError("Strict structural-object/xref validation failed: " +
                                 (str(e) or "stock-v2 assertion")) from e
    finally:
        sys.argv = saved
    lines = out.getvalue().splitlines()
    def unique(reg):
        found = [m for x in lines if (m := re.fullmatch(reg, x))]
        need(len(found) == 1, "Incomplete reproducible structural verification")
        return found[0].groups()
    _, _, pages, octet, groups = unique(r"base (\d+) ([0-9a-f]{64}) (\d+) (\d+) (\d+) Counter\(.+")
    nsize, nhash = unique(r"independent tool equality pdfinfo (\d+) ([0-9a-f]{64})")
    tsize, thash = unique(r"independent tool equality pdftotext (\d+) ([0-9a-f]{64})")
    required = ("Strict xref/trailer and ObjStm allowlists, direct lengths, source generation and no signature/association/trust markers passed",
                "ALL nonstructural object definitions and encoded streams EXACT")
    need(all(x in lines for x in required) and any(x.startswith("Lossless exhaustively validated: ") for x in lines),
         "Stock v2 independent verification was incomplete")
    verification = {"strict_xref_trailer_objstm_allowlists_and_no_trust_fields": True,
         "all_nonstructural_object_definitions_and_encoded_streams_exact": True,
         "page_count": int(pages), "poppler_names_bytes": int(nsize), "poppler_names_sha256": nhash,
         "poppler_layout_bytes": int(tsize), "poppler_layout_sha256": thash}
    need(verification == v2["verification"], "Ancestor independent page/destination/layout receipt differs")
    need((int(octet), int(groups)) == (v2["config"]["compressed_object_count"],v2["config"]["object_stream_groups"]),
         "Ancestor object-stream counts differ")
    (order,predictor,method), blob = deps["best"]
    need(isinstance(blob, bytes) and len(blob) < min(len(pdf),1<<24),
         "Final PDF is not strictly smaller than exact stock v2 PDF")
    info = {"object_order": order, "compressed_object_count": int(octet), "object_stream_groups": int(groups),
            "highest_group_capacity": 256, "xref_widths": [1,3,1], "xref_predictor": predictor,
            "compressor": method, **deps["selected"]}
    return blob, info, verification

def main():
    if not __debug__:
        raise RuntimeError("Run without Python optimization")
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo", type=Path, required=True)
    s = p.add_mutually_exclusive_group(required=True)
    s.add_argument("--git-commit", help="full locally available immutable commit")
    s.add_argument("--source-dir", type=Path, help="directory holding exact v2 PDF, TeX, sources.json, and optional combined.md")
    p.add_argument("--expected-source-sha", required=True)
    p.add_argument("--expected-manifest-sha", required=True)
    p.add_argument("--outdir", type=Path, help="optional fresh approved scratch directory outside source/checkout")
    p.add_argument("--zopfli-rounds", type=int, choices=(6, 18), default=6,
                   help="optionally try 18 iterations in addition to the verified default 6")
    a = p.parse_args()
    repo = a.repo.resolve(strict=True)
    need((repo/V2_PATH).is_file(), "Supply the checkout with the byte-pinned normal v2 writer")
    core = (repo/V2_PATH).read_bytes()
    need(sha(core) == V2_SHA and len(core) == 11267, "V2 core code pin does not match")
    if a.git_commit is not None:
        need(re.fullmatch(r"[a-f0-9]{40}", a.git_commit), "Use a full immutable commit")
        fetch = lambda f: git_file(repo,a.git_commit,f)
        has_combined = subprocess.run(["git","--no-optional-locks","-C",str(repo),"cat-file","-e",
                                      f"{a.git_commit}:{BASE}combined.md"],capture_output=True).returncode == 0
    else:
        root = a.source_dir.resolve(strict=True)
        fetch = lambda f: (root/f).read_bytes()
        has_combined = (root/"combined.md").is_file()
    data, original = fetch("manuscript.pdf"), fetch("sources.json")
    text_files = {"manuscript.tex":fetch("manuscript.tex")}
    if has_combined:
        text_files["combined.md"] = fetch("combined.md")
    m, v2 = parse_manifest(original,data,text_files,a.expected_manifest_sha,a.expected_source_sha)
    target = None
    if a.outdir is not None:
        target = a.outdir.resolve()
        need(not target.is_relative_to(repo) and not a.outdir.is_symlink() and not target.exists() and
             (a.source_dir is None or not target.is_relative_to(a.source_dir.resolve(strict=True))),
             "Use new scratch output outside the checkout/input bundle")
    dependencies()
    packed, info, verification = run_core(core,data,v2, (6,) if a.zopfli_rounds == 6 else (6, 18))
    rider = {"format": 1, "method": V2_METHOD, "script": SELF_PATH,
             "script_sha256": sha(Path(__file__).read_bytes()), "base_v2_script": V2_PATH,
             "base_v2_script_sha256": V2_SHA, "input_sha256": sha(data), "input_bytes": len(data),
             "input_source_manifest_sha256": sha(original), "output_sha256": sha(packed),
             "output_bytes": len(packed), "pymupdf": "1.26.6", "mupdf": "1.26.11",
             "libdeflate_sha256": DEFLATE_SHA, "libzopfli_sha256": ZOPFLI_SHA,
             "poppler": TOOLS, "config": info, "verification": verification,
             "unchanged_text_outputs": {f:("bytes_checked" if f in text_files else "manifest_pin_preserved")
                                        for f in sorted(OUTPUTS-{"manuscript.pdf"})}}
    m["pdf_compaction"][EXTRA_KEY] = rider
    m["outputs"]["manuscript.pdf"] = rider["output_sha256"]
    result = encode(m)
    back = json.loads(result)
    need(back["pdf_compaction"].pop(EXTRA_KEY) == rider, "Rider fails exact write/read roundtrip")
    back["outputs"]["manuscript.pdf"] = rider["input_sha256"]
    need(back == json.loads(original), "Non-PDF source manifest field changed")
    if target is not None:
        target.mkdir(exist_ok=False)
        for f, b in (("manuscript.pdf",packed),("sources.json",result)):
            path = target/f
            with path.open("xb") as stream:
                stream.write(b)
            need(path.read_bytes() == b, "Scratch pair does not match exact verified bytes")
    print("supplement_receipt", json.dumps(rider, sort_keys=True))
    print("resulting_source_manifest", len(result), sha(result))

if __name__ == "__main__":
    main()
