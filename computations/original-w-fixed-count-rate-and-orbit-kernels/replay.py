#!/usr/bin/env python3
"""Replay AP28AA exact finite controls using only its pinned original corpus."""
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
    "g": (15475, "bf30c7deac484c73dec5a786315d05bb6652ee5f09e5caa24d4a138b667c1731",
           "2512f0c580c8038a67ffb5f7c5110c814fa68817", "prefix",
           "research/foundations-rebuild/actual-endpoint-compression-over-the-full-regular-w-drift.md",
           "a10e2d1efa290979c879d1e0886583852c5a39f7"),
    "q": (17843, "9b03f7be45098230efbc06e752b75e3d82fb5a445734b30a1e26245a9233dffe",
           "2ddc7acf4711a513482a2a86597f15a5721be35b", "prefix",
           "research/foundations-rebuild/right-exterior-cancellation-on-native-late-and-neutral-sectors.md",
           None),
    "v": (16358, "c768e25f0c9f5680862476e26526669b64a2198d5f2ce1bb6de74cb5908f50d5",
           "a881cd9c9adec5046071e181c4a7a2b241738424", "prefix",
           "research/foundations-rebuild/primitive-weighted-f-quotient-and-common-retraction-obstruction.md",
           None),
    "y": (15117, "76666e38d0cd480c4d0aa75b61bd82afc607b4147b7b30d1a968d091206d6f71",
           "aff176614fb7ff3d11432995d6a45f907c98a806", "prefix",
           "research/foundations-rebuild/divergent-raw-angle-on-the-original-w-weighted-projection.md",
           None),
    "a": (8810, "ef8377d95b665cdfca4c5165635c15137e5a0fd0fb6dec373ab23f0b4a9ab568",
           "7af0c46f646331b19e7817b7728d5339e9c78de8", "prefix",
           "research/foundations-rebuild/conditioned-high-only-ratio-on-the-original-w-target.md",
           None),
    "t": (20207, "92534c8ed873a9f66e4724d1ea73197853206b656e30d298c364360c9cb476c9",
           "a265fd918050dcb7198e300a243f0c79e7c391fb", "prefix",
           "research/foundations-rebuild/strict-regular-w-held-ratio-in-a-fixed-primitive-count.md",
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
MODES = {
    "primary": ({"w":"w","n":"n","x":"x","g":"g","q":"q","v":"v","y":"t"},
                384, "95a1eea80df439ba1f0d4f648312202fba50e6bfe6d24f52fdbdeff8251964be"),
    "companion": ({"w":"w","x":"x","q":"q","g":"g","v":"v","y":"y","a":"a","t":"t"},
                281, "e90670b642b5011c2f77286bb59ea3cb66bc1de93c2e4ef22de674faf5cdf798"),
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


def replay(mode, document_revision):
    fields, size, digest = MODES[mode]
    expected = (HERE / f"expected-output-{mode}.txt").read_bytes()
    if len(expected) != size or sha(expected) != digest:
        raise RuntimeError(f"stored transcript identity mismatch for {mode}")
    payload = json.dumps({field: operand(key, document_revision)
                          for field, key in fields.items()}).encode("utf-8")
    result = subprocess.run(
        [sys.executable, "-B", str(HERE / f"verify-{mode}.py")],
        input=payload, check=False, capture_output=True,
    )
    if result.returncode or result.stderr or result.stdout != expected:
        raise RuntimeError(f"{mode} replay mismatch (return code {result.returncode}): "
                           + result.stderr.decode("utf-8", errors="replace"))
    print(f"AP28AA {mode}: exact {size}-byte transcript; empty stderr")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("both", "primary", "companion"), default="both")
    parser.add_argument("--document-revision", help="explicit full local commit containing the guarded Q, V and complete Y papers")
    args = parser.parse_args()
    if args.document_revision is not None and not re.fullmatch(r"[a-f0-9]{40}", args.document_revision):
        parser.error("--document-revision must be an exact 40-character commit")
    for mode in MODES if args.mode == "both" else (args.mode,):
        replay(mode, args.document_revision)


if __name__ == "__main__":
    main()
