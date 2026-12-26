#!/usr/bin/env python3
"""Replay AP28V exact finite controls using only its pinned original corpus."""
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
    "q": (17843, "9b03f7be45098230efbc06e752b75e3d82fb5a445734b30a1e26245a9233dffe",
           "2ddc7acf4711a513482a2a86597f15a5721be35b", "prefix",
           "research/foundations-rebuild/right-exterior-cancellation-on-native-late-and-neutral-sectors.md",
           None),
    "sp": (17312, "f0f5cfa2f17c2145c347d9cc461dbdac044ce896e5e0f294ad56c8ce15a7ebd6",
           "826daed919076bd7fae6db796c03a072abbd0870", "prefix",
           "research/foundations-rebuild/narrow-drifting-original-left-least-volume.md",
           None),
    "st": (3735, "a743dee2a5de9c337c40612e04cd49b67ec73f55158f75a631f475ab0fcff209",
           "37c99577297ebf3ee34f12c0435bb90575213c51", "prefix",
           "research/foundations-rebuild/negative-signed-occupancy-tail-at-the-original-end-carrier.md",
           None),
    "g": (15475, "bf30c7deac484c73dec5a786315d05bb6652ee5f09e5caa24d4a138b667c1731",
           "2512f0c580c8038a67ffb5f7c5110c814fa68817", "prefix",
           "research/foundations-rebuild/actual-endpoint-compression-over-the-full-regular-w-drift.md",
           "a10e2d1efa290979c879d1e0886583852c5a39f7"),
    "c": (12910, "c96abb8edf2f1547b604299a3de586a50ecdb58ff8fb0b19088aeebb1d97ced2",
           "85485c35b9fcebbc14a2b1fa8abb6ea36a9411e6", "git",
           "research/foundations-rebuild/strict-crossed-apertures.md",
           "ee42dd78971c4489cae327f85c8c9d49831609e8"),
    "sc": (20707, "99c085716776aa06dc308d3ad3cf7b1f7dd1537e1ce135623b6f051c45dfebca",
           "cd545f5fae167b0619e1863d85d4b49db9f28b1a", "prefix",
           "research/foundations-rebuild/actual-q7-left-quotients-and-held-trim-repair.md",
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
    "sp": (18592, "87bd4c90f3689206d12a366128271b4843fd8f935f7c1a5e7a2e47ddb6693740",
             18582, "529416cb79bb5b01878fa255484add35d8cdf1c119cd883c3b04b322459512b8", (
        (7568, 7569, "7b", ""),
        (7579, 7580, "7d", ""),
        (7593, 7594, "7b", ""),
        (7604, 7605, "7d", ""),
        (7622, 7623, "7b", ""),
        (7633, 7634, "7d", ""),
        (8573, 8574, "7b", ""),
        (8584, 8585, "7d", ""),
        (8609, 8610, "7b", ""),
        (8620, 8621, "7d", ""),
    )),
    "sc": (21902, "2b3b9f25743391c1d299caf1bcef145a7f49bb7d9a52bf5b00ecdfaf268ff250",
             21911, "b39acdf3e2074c982bea7f21378dfdbbfb5db68247bc4eedab90c11c2dd094a8", (
        (8434, 8439, "5c67655c20", "5c67655c200a20202020202020202020"),
        (19813, 19825, "7b5c6d61746863616c20507d", "5c6d61746863616c2050"),
    )),
}
MODES = {
    "main": ({"w":"w","n":"n","x":"x","q":"q","s":"sp","t":"st"},
                324, "a3a4dd621aaa886a082f1ea1b1e47286c225a4908e5d7c939d723dfabddeb0c0"),
    "comp": ({"w":"w","n":"n","x":"x","q":"q","g":"g","c":"c","s":"sc"},
                298, "96edaf5221df00a6b6d8f29dbcbc6bb2ae7fe20bcf96facd7671b098fa0d04ef"),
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
    print(f"AP28V {mode}: exact {size}-byte transcript; empty stderr")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("both", "main", "comp"), default="both")
    parser.add_argument("--document-revision", help="explicit full local commit containing the guarded Q and S papers")
    args = parser.parse_args()
    if args.document_revision is not None and not re.fullmatch(r"[a-f0-9]{40}", args.document_revision):
        parser.error("--document-revision must be an exact 40-character commit")
    for mode in MODES if args.mode == "both" else (args.mode,):
        replay(mode, args.document_revision)


if __name__ == "__main__":
    main()
