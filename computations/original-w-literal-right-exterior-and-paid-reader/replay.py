#!/usr/bin/env python3
"""Replay the two AP28Q exact checkers with pinned original corpus operands."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
# size, SHA-256, Git blob, retrieval kind, repository path, historic revision
INPUTS = {
    "w": (23524, "23500ac643ad78f3c61a31a877abf1d0883812a22057a87634ac421b3f22a8b1",
           "4ec4ba21b29038f0eb9bf2f54962922378587d44", "git",
           "research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md",
           "a15c06d1d6b1f96e61b7942ed9d9d34381403875"),
    "x": (30877, "b8a87c803714fdca5fd6cd2e0aa1681dd0d0543ddb274bbcc42eb1e3d48ec915",
           "4f78b9b697587add1dd64d147ed4f3983f0226dd", "git",
           "research/foundations-rebuild/one-crossed-pair-compresses-the-actual-moving-terminal-family.md",
           "e6446a668833882097dcb84ba7ac63ac50c7392a"),
    "dj": (23432, "4c8f3a525459ba54e687c524b9ab3920cbaf9e98badddade9d66cce2c785da03",
           "8ee8b9a9f9e1b485e562ffd6a07a751a23c5f32e", "git",
           "research/foundations-rebuild/full-native-three-row-admission-through-zero-residual.md",
           "939594efba7480b2aed27796a641c0ae725cb700"),
    "dc": (20853, "c4abeadd0426a00c46233ca5712f9c36b1042642a8f61aa0f33cb00cc68d284e",
           "bace639de0a7af59ab0ab5008c2c4dfcab889cb7", "git",
           "research/foundations-rebuild/two-original-active-totals-and-a-coupled-compensation-gate.md",
           "eca3dc955a3d26883c16226d57fa93db5bcd9604"),
    "en": (21001, "55c6ab5e648e0165fd0ad427c638642d57db93f37f6e05d26b58a1f5ec47b19c",
           "350950db286462504f5e585bf4d2b2e1741fd4e7", "git",
           "research/foundations-rebuild/strict-native-insertion-with-arbitrarily-many-moving-terminal-bands.md",
           "d5c3f025fb923c6b76d383b6bc1ee92f759e09e9"),
    "fa": (27614, "16eeb38db305201dc6f9dca7faade9303cd3340f2752d66269cfe5b2308cca09",
           "b17304eba9873330bf397d35b7eaacc0879f2600", "git",
           "research/foundations-rebuild/a-full-word-least-gap-beyond-the-actual-thin-terminal-spill.md",
           "e6446a668833882097dcb84ba7ac63ac50c7392a"),
    "h": (16632, "2e842d2565c04fe78bbd36e1189faf8e63e26b27bdc569e61d62fa02dd1a5d92",
           "e7b311ab04acea168e458637440c67b07c398458", "sidecar",
           "computations/original-w-active-refinement-terminal-observer/inputs/accepted-ap28h-primary.md",
           None),
    "ho": (15383, "1cd606bebc1a2b1da795d1c3ed8c468416e550e17a6e70f9a991ed9a7260314c",
           "401b2a29d33681546d0630bef4fb6613ff6071a7", "sidecar",
           "computations/original-w-active-refinement-terminal-observer/inputs/accepted-ap28h-observer-companion.md",
           None),
    "oc": (17077, "ba6fa7d2cc4f3a8c4e1210062b8570729866b6aef18fa7a94890ab7a7f6c77cc",
           "e84cc41170d656f2ad33b7ca3e6c0906d0307d7b", "prefix",
           "research/foundations-rebuild/invisible-angle-cancellation-on-the-complete-original-lift.md",
           None),
    "oe": (13968, "b8b0750bb6c445c09f38b811f1317492173124c3fb8e0e45f6e0301330a28b3e",
           "80d8ae371d136ad33443a7bae0810f566e2cebef", "prefix",
           "research/foundations-rebuild/matched-end-carrier-and-original-corridor-least-lift-tail.md",
           None),
    "e": (4906, "a0f87a69f733532ee1e908051f3263ca9acdf6d6f95c96fc7bcf7f767b9c59de",
           "265e6bb081458597e89026fc01b93e69e1e4452e", "prefix",
           "research/foundations-rebuild/full-held-coefficient-tensor-comparison-addendum.md",
           None),
    "q": (20868, "31c8bba111f88f5725ba766a448d9e22177fe91667e1f70fd69aa8441aceaae1",
           "14dec04b0e4a2270409650a9e16eb7b02af6db23", "prefix",
           "research/foundations-rebuild/scored-exterior-reader-sharpness-and-polynomial-paid-row.md",
           None),
}
# Exact previously verified whole-document layout variants only.
# Each (start, end, selected-hex, original-hex) uses selected-byte offsets.
INVERSES = {
    "oe": (15230, "87e5966139f4a4a47e520ae8091fbb1f3bb956bd98845d70558b048654e25518",
             15182, "e6daf98e876aa5a2d1cb5a6fb2457e4014280d188be5f40f67396bff0aae58ee", (
        (3407, 3408, "7b", ""),
        (3418, 3419, "7d", ""),
        (3422, 3423, "7b", ""),
        (3433, 3434, "7d", ""),
        (5497, 5498, "7b", ""),
        (5508, 5509, "7d", ""),
        (5563, 5564, "7b", ""),
        (5574, 5575, "7d", ""),
        (5639, 5640, "7b", ""),
        (5650, 5651, "7d", ""),
        (5682, 5683, "7b", ""),
        (5693, 5694, "7d", ""),
        (6931, 6932, "7b", ""),
        (6942, 6943, "7d", ""),
        (6946, 6947, "7b", ""),
        (6957, 6958, "7d", ""),
        (7814, 7815, "7b", ""),
        (7825, 7826, "7d", ""),
        (7852, 7853, "7b", ""),
        (7863, 7864, "7d", ""),
        (8058, 8059, "7b", ""),
        (8069, 8070, "7d", ""),
        (8084, 8085, "7b", ""),
        (8095, 8096, "7d", ""),
        (10155, 10156, "7b", ""),
        (10166, 10167, "7d", ""),
        (10655, 10656, "7b", ""),
        (10666, 10667, "7d", ""),
        (10691, 10692, "7b", ""),
        (10702, 10703, "7d", ""),
        (11704, 11705, "7b", ""),
        (11715, 11716, "7d", ""),
        (11728, 11729, "7b", ""),
        (11739, 11740, "7d", ""),
        (11833, 11834, "7b", ""),
        (11844, 11845, "7d", ""),
        (11848, 11849, "7b", ""),
        (11859, 11860, "7d", ""),
        (11942, 11943, "7b", ""),
        (11953, 11954, "7d", ""),
        (12005, 12006, "7b", ""),
        (12016, 12017, "7d", ""),
        (12056, 12057, "7b", ""),
        (12067, 12068, "7d", ""),
        (12071, 12072, "7b", ""),
        (12082, 12083, "7d", ""),
        (12150, 12151, "7b", ""),
        (12161, 12162, "7d", ""),
    )),
    "e": (6555, "f73f20c454b6152e46686099d03ea48d1453d2242bdc582466b616126e9aba51",
             6522, "a0fe0b3f46f13ee6e815340f427cf9d142e49b5177b3a4a74b6e1b850cc02692", (
        (2807, 2825, "5c626567696e7b67617468657265647d0a20", ""),
        (2890, 2891, "5c", "71756164"),
        (2999, 3015, "0a205c656e647b67617468657265647d", ""),
        (3666, 3667, "7b", ""),
        (3677, 3678, "7d", ""),
    )),
}
MODES = {
    "primary": ({"w":"w","x":"x","d":"dj","n":"en","f":"fa","h":"h","o":"oe","c":"oc","q":"q"},
                392, "0cf963e91373bd6f1d5737ee99b60af9a25a735952885806dfac780cf1cf9754"),
    "companion": ({"w":"w","d":"dc","j":"dj","x":"x","e":"e","h":"h","o":"ho","p":"oc"},
                353, "702da1622780c4710e29c6b1473b554772166891c0c5a768d5da02f56684c471"),
}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def read_repo_path(path, revision):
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
    raw = read_repo_path(path, revision if kind == "git" else document_revision)
    if kind == "prefix":
        raw = recover_prefix(key, raw, size, digest)
    header = f"blob {len(raw)}".encode("ascii") + b"\0"
    if (len(raw) != size or sha(raw) != digest
            or hashlib.sha1(header + raw).hexdigest() != blob):
        raise RuntimeError(f"exact operand mismatch for {key}: {path}")
    return raw.decode("utf-8")


def replay(which, document_revision):
    slots, size, digest = MODES[which]
    expected = (HERE / f"expected-output-{which}.txt").read_bytes()
    if len(expected) != size or sha(expected) != digest:
        raise RuntimeError(f"stored transcript identity mismatch for {which}")
    payload = json.dumps({field: operand(key, document_revision)
                          for field, key in slots.items()}).encode("utf-8")
    result = subprocess.run(
        [sys.executable, "-B", str(HERE / f"verify-{which}.py")],
        input=payload, check=False, capture_output=True,
    )
    if result.returncode or result.stderr or result.stdout != expected:
        raise RuntimeError(f"{which} replay mismatch (return code {result.returncode}): "
                           + result.stderr.decode("utf-8", errors="replace"))
    print(f"AP28Q {which}: exact {size}-byte transcript; empty stderr")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("both", "primary", "companion"), default="both")
    parser.add_argument("--document-revision", help="explicit full local commit containing the prior papers and sidecars")
    args = parser.parse_args()
    if args.document_revision is not None and not re.fullmatch(r"[a-f0-9]{40}", args.document_revision):
        parser.error("--document-revision must be an exact 40-character commit")
    for which in MODES if args.mode == "both" else (args.mode,):
        replay(which, args.document_revision)


if __name__ == "__main__":
    main()
