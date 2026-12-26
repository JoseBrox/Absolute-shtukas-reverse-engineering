#!/usr/bin/env python3
"""Replay AP28AA exact finite all-held Schur control using only its pinned original corpus."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
# size, SHA-256, Git blob, retrieval kind, repository path, historical revision
INPUTS = {
    "o": (16350, "9499d81eeda0f330a24f9d1a24eef7cffeb056e85547dc64429439f8dc7f7837",
           "2b15def2f2c23d0cb0a7a3a55ebea707d5978bac", "prefix",
           "research/foundations-rebuild/fixed-count-orbit-certificate-and-native-off-line-kernels.md",
           None),
    "a": (8810, "ef8377d95b665cdfca4c5165635c15137e5a0fd0fb6dec373ab23f0b4a9ab568",
           "7af0c46f646331b19e7817b7728d5339e9c78de8", "prefix",
           "research/foundations-rebuild/conditioned-high-only-ratio-on-the-original-w-target.md",
           None),
    "q": (17843, "9b03f7be45098230efbc06e752b75e3d82fb5a445734b30a1e26245a9233dffe",
           "2ddc7acf4711a513482a2a86597f15a5721be35b", "prefix",
           "research/foundations-rebuild/right-exterior-cancellation-on-native-late-and-neutral-sectors.md",
           None),
}
# Exact checked whole-document layout variants; unchanged scientific prefixes
# also pass directly. Edits use selected-document byte offsets, descending below.
INVERSES = {
    "o": (17534, "897c6af12fa691aa443c49deaaf17f1e584ed9458c845d02442d0cbb923dd36d",
             17520, "111fa80326879e47fde752ab189b6744b5a9935c6b5d28bd66aacbfa0ad9f6fa", (
        (9957, 9970, "5f7b5c6d61746863616c20417d", "5f5c6d61746863616c2041"),
        (10049, 10062, "5f7b5c6d61746863616c20417d", "5f5c6d61746863616c2041"),
        (10351, 10364, "5f7b5c6d61746863616c20417d", "5f5c6d61746863616c2041"),
        (10381, 10394, "5f7b5c6d61746863616c20417d", "5f5c6d61746863616c2041"),
        (10396, 10409, "5f7b5c6d61746863616c20417d", "5f5c6d61746863616c2041"),
        (10448, 10461, "5f7b5c6d61746863616c20417d", "5f5c6d61746863616c2041"),
        (10655, 10668, "5f7b5c6d61746863616c20417d", "5f5c6d61746863616c2041"),
    )),
    "q": (19274, "7b030210ab5b1e352e555c78f966e77db57d2b680963a5161bdf87a18b37b198",
             19270, "394edcb0fefde4a523c42656dddf6a3742223960924b1ee40b7d778180f4669c", (
        (6275, 6276, "7b", ""),
        (6286, 6287, "7d", ""),
        (8258, 8259, "7b", ""),
        (8269, 8270, "7d", ""),
    )),
}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def read_path(path, revision):
    if revision is None:
        return (REPO / path).read_bytes()
    result = subprocess.run(
        ["git", "--no-optional-locks", "-C", str(REPO), "show", f"{revision}:{path}"],
        check=False, capture_output=True,
    )
    if result.returncode or result.stderr:
        raise RuntimeError(f"cannot read locally pinned Git object {revision}:{path}: "
                           + result.stderr.decode("utf-8", errors="replace"))
    return result.stdout


def recover_prefix(key, document, size, digest):
    if sha(document[:size]) == digest:
        return document[:size]
    if key not in INVERSES:
        raise RuntimeError(f"exact scientific prefix unavailable for {key}")
    layout_size, layout_hash, canonical_size, canonical_hash, edits = INVERSES[key]
    if len(document) != layout_size or sha(document) != layout_hash:
        raise RuntimeError(f"unrecognized document edition for {key}; refusing inverse")
    for start, end, newer, older in reversed(edits):
        if document[start:end] != bytes.fromhex(newer):
            raise RuntimeError(f"inverse byte guard failed for {key}")
        document = document[:start] + bytes.fromhex(older) + document[end:]
    if len(document) != canonical_size or sha(document) != canonical_hash:
        raise RuntimeError(f"canonical inverse mismatch for {key}")
    return document[:size]


def operand(key, document_revision):
    size, digest, blob, kind, path, revision = INPUTS[key]
    raw = read_path(path, revision if revision is not None else document_revision)
    if kind == "prefix":
        raw = recover_prefix(key, raw, size, digest)
    header = f"blob {len(raw)}".encode("ascii") + b"\0"
    if (len(raw) != size or sha(raw) != digest
            or hashlib.sha1(header + raw).hexdigest() != blob):
        raise RuntimeError(f"exact operand mismatch for {key}: {path}")
    return raw.decode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--document-revision", help="explicit full local commit containing the guarded Q, Y and AA orbit papers")
    args = parser.parse_args()
    if args.document_revision is not None and not re.fullmatch(r"[a-f0-9]{40}", args.document_revision):
        parser.error("--document-revision must be an exact 40-character commit")
    size, digest = 291, "d706a8a787407aa876034a1b99f6d11eb4f7d56720f6c1e01541868469bb18db"
    expected = (HERE / "expected-output.txt").read_bytes()
    if len(expected) != size or sha(expected) != digest:
        raise RuntimeError("stored transcript identity mismatch")
    payload = json.dumps({key: operand(key, args.document_revision)
                          for key in INPUTS}).encode("utf-8")
    result = subprocess.run(
        [sys.executable, "-B", str(HERE / "verify.py")],
        input=payload, check=False, capture_output=True,
    )
    if result.returncode or result.stderr or result.stdout != expected:
        raise RuntimeError(f"Schur replay mismatch (return code {result.returncode}): "
                           + result.stderr.decode("utf-8", errors="replace"))
    print(f"AP28AA Schur: exact {size}-byte transcript; empty stderr")


if __name__ == "__main__":
    main()
