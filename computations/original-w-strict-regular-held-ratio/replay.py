#!/usr/bin/env python3
"""Replay AP28Y N=66 exact finite control using only its pinned original corpus."""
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
    "w": (23524, "23500ac643ad78f3c61a31a877abf1d0883812a22057a87634ac421b3f22a8b1",
           "4ec4ba21b29038f0eb9bf2f54962922378587d44", "git",
           "research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md",
           "a15c06d1d6b1f96e61b7942ed9d9d34381403875"),
    "n": (21001, "55c6ab5e648e0165fd0ad427c638642d57db93f37f6e05d26b58a1f5ec47b19c",
           "350950db286462504f5e585bf4d2b2e1741fd4e7", "git",
           "research/foundations-rebuild/strict-native-insertion-with-arbitrarily-many-moving-terminal-bands.md",
           "d5c3f025fb923c6b76d383b6bc1ee92f759e09e9"),
    "x": (30877, "b8a87c803714fdca5fd6cd2e0aa1681dd0d0543ddb274bbcc42eb1e3d48ec915",
           "4f78b9b697587add1dd64d147ed4f3983f0226dd", "git",
           "research/foundations-rebuild/one-crossed-pair-compresses-the-actual-moving-terminal-family.md",
           "e6446a668833882097dcb84ba7ac63ac50c7392a"),
    "d": (23432, "4c8f3a525459ba54e687c524b9ab3920cbaf9e98badddade9d66cce2c785da03",
           "8ee8b9a9f9e1b485e562ffd6a07a751a23c5f32e", "git",
           "research/foundations-rebuild/full-native-three-row-admission-through-zero-residual.md",
           "939594efba7480b2aed27796a641c0ae725cb700"),
    "q": (17843, "9b03f7be45098230efbc06e752b75e3d82fb5a445734b30a1e26245a9233dffe",
           "2ddc7acf4711a513482a2a86597f15a5721be35b", "prefix",
           "research/foundations-rebuild/right-exterior-cancellation-on-native-late-and-neutral-sectors.md",
           None),
    "g": (15475, "bf30c7deac484c73dec5a786315d05bb6652ee5f09e5caa24d4a138b667c1731",
           "2512f0c580c8038a67ffb5f7c5110c814fa68817", "prefix",
           "research/foundations-rebuild/actual-endpoint-compression-over-the-full-regular-w-drift.md",
           "a10e2d1efa290979c879d1e0886583852c5a39f7"),
    "v": (16358, "c768e25f0c9f5680862476e26526669b64a2198d5f2ce1bb6de74cb5908f50d5",
           "a881cd9c9adec5046071e181c4a7a2b241738424", "prefix",
           "research/foundations-rebuild/primitive-weighted-f-quotient-and-common-retraction-obstruction.md",
           None),
    "z": (18394, "8fa408374253eb806b27d5b6eec9b82c07c8c31e19a432a05191fd68b2d822a5",
           "daf48ea1243f8e6cd26c63a58e505ada9cc71d33", "historical-x",
           "research/foundations-rebuild/finite-strict-held-row-on-the-native-nonsilent-graph.md",
           None),
}
# Exact checked whole-document layout variants; unchanged scientific prefixes
# also pass directly. Edits use selected-document byte offsets, descending below.
INVERSES = {
    "g": (17738, "923a7effa1296af6abcb0e94a20d26a11c199a86481416f8f07b9114fbd33ce1",
             17713, "c0dfcf679f9a1e801a92d1efb78d354640ebea15068b7ce4558c8311099b1c61", (
        (5485, 5503, "5c626567696e7b67617468657265647d0a20", ""),
        (5559, 5560, "5c", "71756164"),
        (5623, 5639, "0a205c656e647b67617468657265647d", ""),
        (17641, 17641, "", "5b"),
        (17663, 17666, "3a2060", "5d282e2e2f2e2e2f"),
        (17735, 17736, "60", "29"),
    )),
    "q": (19274, "7b030210ab5b1e352e555c78f966e77db57d2b680963a5161bdf87a18b37b198",
             19270, "394edcb0fefde4a523c42656dddf6a3742223960924b1ee40b7d778180f4669c", (
        (6275, 6276, "7b", ""),
        (6286, 6287, "7d", ""),
        (8258, 8259, "7b", ""),
        (8269, 8270, "7d", ""),
    )),
}
# A fixed one-paragraph historical scientific predecessor, not a document layout
# guess. The known final science is retained in the public paper.
X_FINAL = (18574, "d5da350c4c2dba83fa140259dee85b4d4636b429ab56274c9eef832afce138f7", "4eb30924a78fbd044aa056f1494d0267109ef4c7")
X_INVERSE = (16054, 16366, "5468652061637475616c205c28575f5c656c6c5c292063726f70206b696c6c73205c287a5c292c207768696368206c69657320696e20746865206469736a6f696e742074727565207465726d696e616c205c28545c292c20616e64206669786573205c28775c292e205468757320626f7468205c28795f305c706d20795f775c2920686176652067656e75696e65206e6f6e7a65726f206c61746520636f6f7264696e617465205c285c706d20775c292e204174206c65617374206f6e65207369676e206769766573207374726963746e657373206f6e2074686520636f6d706c6574652068656c64206f757470757420776974682074686973206669786564206e6f6e7a65726f205c287a2c705c2920616e642074686174206e6f6e7a65726f206c61746520636f6f7264696e6174652c20776974686f", "4174206c65617374206f6e65207369676e206769766573207374726963746e657373206f6e2074686520636f6d706c6574652068656c64206f757470757420776974682074686973206669786564206e6f6e7a65726f205c287a2c705c2920616e64206e6f6e7a65726f205c28775c292c20616e64206e6f74206f6e20616e206f757470")


def recover_historical_x(document):
    final_size, final_hash, final_blob = X_FINAL
    current = document[:final_size]
    header = f"blob {len(current)}".encode("ascii") + b"\0"
    if (len(current) != final_size or sha(current) != final_hash
            or hashlib.sha1(header + current).hexdigest() != final_blob):
        raise RuntimeError("unrecognized final AP28X scientific prefix; refusing history edit")
    start, end, selected_hex, historical_hex = X_INVERSE
    if current[start:end] != bytes.fromhex(selected_hex):
        raise RuntimeError("AP28X exact history edit byte guard failed")
    return current[:start] + bytes.fromhex(historical_hex) + current[end:]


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
    elif kind == "historical-x":
        raw = recover_historical_x(raw)
    header = f"blob {len(raw)}".encode("ascii") + b"\0"
    if (len(raw) != size or sha(raw) != digest
            or hashlib.sha1(header + raw).hexdigest() != blob):
        raise RuntimeError(f"exact operand mismatch for {key}: {path}")
    return raw.decode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--document-revision", help="explicit full local commit containing the guarded Q, V, and X papers")
    args = parser.parse_args()
    if args.document_revision is not None and not re.fullmatch(r"[a-f0-9]{40}", args.document_revision):
        parser.error("--document-revision must be an exact 40-character commit")
    size, digest = 492, "e0b3e523e272917b3d2bae172542a20273b831a358e0e6e022960cce44594127"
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
        raise RuntimeError(f"N66 replay mismatch (return code {result.returncode}): "
                           + result.stderr.decode("utf-8", errors="replace"))
    print(f"AP28Y N66: exact {size}-byte transcript; empty stderr")


if __name__ == "__main__":
    main()
