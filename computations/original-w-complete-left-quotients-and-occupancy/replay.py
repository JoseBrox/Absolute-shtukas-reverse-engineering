#!/usr/bin/env python3
"""Replay AP28S exact finite controls using only its pinned original corpus."""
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
    "v": (16225, "e849bacdad3a6511a4dd3f25b1c6e02c8f19ed1eacaf92565f453892e1d92f87",
           "27245d4e7cb0d6580210e0f23d8c380a095a98f8", "git",
           "research/foundations-rebuild/exact-zero-loss-drift-chamber-for-simultaneous-original-w-cuts.md",
           "f58eaf80751e8b683bc0815390a874b71a8f0e8c"),
    "h": (16632, "2e842d2565c04fe78bbd36e1189faf8e63e26b27bdc569e61d62fa02dd1a5d92",
           "e7b311ab04acea168e458637440c67b07c398458", "exact",
           "computations/original-w-active-refinement-terminal-observer/inputs/accepted-ap28h-primary.md",
           None),
    "q": (17843, "9b03f7be45098230efbc06e752b75e3d82fb5a445734b30a1e26245a9233dffe",
           "2ddc7acf4711a513482a2a86597f15a5721be35b", "prefix",
           "research/foundations-rebuild/right-exterior-cancellation-on-native-late-and-neutral-sectors.md",
           None),
    "a": (28523, "01966c98e9d0ca3c69cb9c0e685e92dd90e4f00a3356dede5c0a3ef8a35931ce",
           "9a1b8b2dac412b77a3a70fbe80ad8bec275ca1bd", "git",
           "research/intrinsic-comparison/one-filtration-and-three-bit-changes.md",
           "580adc44e59386bdc8b4db82a63a86278c6b7659"),
    "sp": (17312, "f0f5cfa2f17c2145c347d9cc461dbdac044ce896e5e0f294ad56c8ce15a7ebd6",
           "826daed919076bd7fae6db796c03a072abbd0870", "prefix",
           "research/foundations-rebuild/narrow-drifting-original-left-least-volume.md",
           None),
    "sv": (6272, "7d092fb450a4fc0f4ce23de4a5cd82bc12e42ea585014ce2069f81028febd86a",
           "70efefe2af01b19717f669e4f89b017837f3c885", "exact",
           "computations/original-w-complete-left-quotients-and-occupancy/verify-primary.py",
           None),
}
# Exact checked whole-document layout variants; unchanged scientific prefixes
# also pass directly. Edits use selected-document byte offsets, descending below.
INVERSES = {
    "q": (19274, "7b030210ab5b1e352e555c78f966e77db57d2b680963a5161bdf87a18b37b198",
             19270, "394edcb0fefde4a523c42656dddf6a3742223960924b1ee40b7d778180f4669c", (
        (6275, 6276, "7b", ""),
        (6286, 6287, "7d", ""),
        (8258, 8259, "7b", ""),
        (8269, 8270, "7d", ""),
    )),
    "sp": (18592, "87bd4c90f3689206d12a366128271b4843fd8f935f7c1a5e7a2e47ddb6693740",
             18582, "529416cb79bb5b01878fa255484add35d8cdf1c119cd883c3b04b322459512b8", (
        (7567, 7580, "5f7b5c6d61746863616c20507d", "5f5c6d61746863616c2050"),
        (7592, 7605, "5f7b5c6d61746873637220527d", "5f5c6d6174687363722052"),
        (7621, 7634, "5f7b5c6d61746863616c20507d", "5f5c6d61746863616c2050"),
        (8572, 8585, "5f7b5c6d61746873637220527d", "5f5c6d6174687363722052"),
        (8608, 8621, "5f7b5c6d61746863616c20507d", "5f5c6d61746863616c2050"),
    )),
}
PRIMARY = ["w","n","x","v","h","q"]
COMPANION = ["w","a","n","x","v","h","q"]
OUTPUTS = {
    "primary": (306, "6b42f3241d81b6b631fc6e21e2b4c3ca44e435200cb0cb5ebae351aa614564c2"),
    "companion": (315, "0d9522803b4df84d42d4ffb05bd73771dbc0f5d8ba4f56d54f8477d8f658aca1"),
    "tail": (185, "8c636eca71dd1da6d0a1af8108e62f57724822de6293f3d79f9c322025cbb950"),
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
    raw = read_path(path, revision if kind == "git" else document_revision)
    if kind == "prefix":
        raw = recover_prefix(key, raw, size, digest)
    header = f"blob {len(raw)}".encode("ascii") + b"\0"
    if (len(raw) != size or sha(raw) != digest
            or hashlib.sha1(header + raw).hexdigest() != blob):
        raise RuntimeError(f"exact operand mismatch for {key}: {path}")
    return raw.decode("utf-8")


def payload(mode, document_revision):
    fields = COMPANION if mode == "companion" else PRIMARY
    originals = {key: operand(key, document_revision) for key in fields}
    if mode == "tail":
        return {"a": operand("sp", document_revision),
                "p": operand("sv", document_revision), "s": originals}
    return originals


def replay(mode, document_revision):
    size, digest = OUTPUTS[mode]
    expected = (HERE / f"expected-output-{mode}.txt").read_bytes()
    if len(expected) != size or sha(expected) != digest:
        raise RuntimeError(f"stored transcript identity mismatch for {mode}")
    encoded = json.dumps(payload(mode, document_revision)).encode("utf-8")
    result = subprocess.run(
        [sys.executable, "-B", str(HERE / f"verify-{mode}.py")],
        input=encoded, check=False, capture_output=True,
    )
    if result.returncode or result.stderr or result.stdout != expected:
        raise RuntimeError(f"{mode} replay mismatch (return code {result.returncode}): "
                           + result.stderr.decode("utf-8", errors="replace"))
    print(f"AP28S {mode}: exact {size}-byte transcript; empty stderr")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("all", "primary", "companion", "tail"), default="all")
    parser.add_argument("--document-revision", help="explicit full local commit containing the prior papers and sidecar, plus AP28S")
    args = parser.parse_args()
    if args.document_revision is not None and not re.fullmatch(r"[a-f0-9]{40}", args.document_revision):
        parser.error("--document-revision must be an exact 40-character commit")
    for mode in OUTPUTS if args.mode == "all" else (args.mode,):
        replay(mode, args.document_revision)


if __name__ == "__main__":
    main()
