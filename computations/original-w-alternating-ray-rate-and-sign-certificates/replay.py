#!/usr/bin/env python3
"""Replay AP28AC exact finite controls using only its pinned original corpus."""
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
    "a": [
        20663,
        "bb00043362dea1f5d1c4c7eac7a03d1b8edaa7c1af4f83c6f790189a87ceee70",
        "bd4e452b7ba9c8953119d1e7b76104909f7ae0e6",
        "prefix",
        "research/foundations-rebuild/fixed-count-length-rates-on-the-original-w-target.md",
        None
    ],
    "s": [
        12685,
        "3fae56563cbdfae71f1d68f4749160dbb1c30bc75be126b402dcb9333d8d539c",
        "de73ac35cdb27e31b83c8e6631dc920ca65dc863",
        "prefix",
        "research/foundations-rebuild/all-held-schur-blocks-in-the-same-fixed-count.md",
        None
    ],
    "w": [
        23524,
        "23500ac643ad78f3c61a31a877abf1d0883812a22057a87634ac421b3f22a8b1",
        "4ec4ba21b29038f0eb9bf2f54962922378587d44",
        "git",
        "research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md",
        "a15c06d1d6b1f96e61b7942ed9d9d34381403875"
    ],
    "g": [
        15475,
        "bf30c7deac484c73dec5a786315d05bb6652ee5f09e5caa24d4a138b667c1731",
        "2512f0c580c8038a67ffb5f7c5110c814fa68817",
        "prefix",
        "research/foundations-rebuild/actual-endpoint-compression-over-the-full-regular-w-drift.md",
        "a10e2d1efa290979c879d1e0886583852c5a39f7"
    ],
    "q": [
        17843,
        "9b03f7be45098230efbc06e752b75e3d82fb5a445734b30a1e26245a9233dffe",
        "2ddc7acf4711a513482a2a86597f15a5721be35b",
        "prefix",
        "research/foundations-rebuild/right-exterior-cancellation-on-native-late-and-neutral-sectors.md",
        None
    ],
    "v": [
        16358,
        "c768e25f0c9f5680862476e26526669b64a2198d5f2ce1bb6de74cb5908f50d5",
        "a881cd9c9adec5046071e181c4a7a2b241738424",
        "prefix",
        "research/foundations-rebuild/primitive-weighted-f-quotient-and-common-retraction-obstruction.md",
        None
    ],
    "y": [
        8810,
        "ef8377d95b665cdfca4c5165635c15137e5a0fd0fb6dec373ab23f0b4a9ab568",
        "7af0c46f646331b19e7817b7728d5339e9c78de8",
        "prefix",
        "research/foundations-rebuild/conditioned-high-only-ratio-on-the-original-w-target.md",
        None
    ]
}

# Exact full document editions only; checked unchanged raw prefixes also pass.
INVERSES = {
    "a": [
        21880,
        "e4f5dfd6e375389ab348fe053a135d5007748a31ad56391516aced8440390966",
        21853,
        "815e1f119a6add0b483f23f08df987c085e1b085f14d435da73271d620e9c5f0",
        [
            [
                3566,
                3566,
                "",
                "20"
            ],
            [
                9495,
                9508,
                "5f7b5c6d61746863616c20417d",
                "5f5c6d61746863616c2041"
            ],
            [
                10050,
                10063,
                "5f7b5c6d61746863616c20417d",
                "5f5c6d61746863616c2041"
            ],
            [
                12298,
                12311,
                "5f7b5c6d61746863616c20417d",
                "5f5c6d61746863616c2041"
            ],
            [
                12347,
                12360,
                "5f7b5c6d61746863616c20417d",
                "5f5c6d61746863616c2041"
            ],
            [
                12408,
                12421,
                "5f7b5c6d61746863616c20417d",
                "5f5c6d61746863616c2041"
            ],
            [
                15161,
                15174,
                "5f7b5c6d61746863616c20417d",
                "5f5c6d61746863616c2041"
            ],
            [
                15213,
                15226,
                "5f7b5c6d61746863616c20417d",
                "5f5c6d61746863616c2041"
            ],
            [
                18487,
                18500,
                "5f7b5c6d61746863616c20507d",
                "5f5c6d61746863616c2050"
            ],
            [
                18514,
                18527,
                "5f7b5c6d61746873637220527d",
                "5f5c6d6174687363722052"
            ],
            [
                18541,
                18554,
                "5f7b5c6d61746863616c20507d",
                "5f5c6d61746863616c2050"
            ],
            [
                18837,
                18850,
                "5f7b5c6d61746873637220527d",
                "5f5c6d6174687363722052"
            ],
            [
                18904,
                18917,
                "5f7b5c6d61746863616c20507d",
                "5f5c6d61746863616c2050"
            ],
            [
                18947,
                18960,
                "5f7b5c6d61746873637220527d",
                "5f5c6d6174687363722052"
            ],
            [
                18968,
                18981,
                "5f7b5c6d61746863616c20507d",
                "5f5c6d61746863616c2050"
            ]
        ]
    ],
    "s": [
        13793,
        "281b540e7b4e24cb22869021b26d711cc28f1b0ae3ac1716bfefb50aed56bceb",
        13791,
        "04cb37ad33db9077625f276dbe14e2cd3c251638dd3e52ecedf23ff93cd497e1",
        [
            [
                5910,
                5923,
                "5f7b5c6d61746863616c20417d",
                "5f5c6d61746863616c2041"
            ]
        ]
    ],
    "g": [
        17738,
        "923a7effa1296af6abcb0e94a20d26a11c199a86481416f8f07b9114fbd33ce1",
        17713,
        "c0dfcf679f9a1e801a92d1efb78d354640ebea15068b7ce4558c8311099b1c61",
        [
            [
                5485,
                5503,
                "5c626567696e7b67617468657265647d0a20",
                ""
            ],
            [
                5559,
                5560,
                "5c",
                "71756164"
            ],
            [
                5623,
                5639,
                "0a205c656e647b67617468657265647d",
                ""
            ],
            [
                17641,
                17641,
                "",
                "5b"
            ],
            [
                17663,
                17666,
                "3a2060",
                "5d282e2e2f2e2e2f"
            ],
            [
                17735,
                17736,
                "60",
                "29"
            ]
        ]
    ],
    "q": [
        19274,
        "7b030210ab5b1e352e555c78f966e77db57d2b680963a5161bdf87a18b37b198",
        19270,
        "394edcb0fefde4a523c42656dddf6a3742223960924b1ee40b7d778180f4669c",
        [
            [
                6275,
                6276,
                "7b",
                ""
            ],
            [
                6286,
                6287,
                "7d",
                ""
            ],
            [
                8258,
                8259,
                "7b",
                ""
            ],
            [
                8269,
                8270,
                "7d",
                ""
            ]
        ]
    ]
}

MODES = {
    "primary": [
        {
            "r": "a",
            "b": "s",
            "y": "y"
        },
        295,
        "afb606e9a688d993684087ab95b50bebd928dadd85766a9b13e317740c192373"
    ],
    "companion": [
        {
            "w": "w",
            "g": "g",
            "q": "q",
            "v": "v",
            "y": "y",
            "a": "a",
            "s": "s"
        },
        308,
        "abbe37abe6e7085012d5979d0497a7682558af5ffa810f05ebefc482e9c15507"
    ]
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
    print(f"AP28AC {mode}: exact {size}-byte transcript; empty stderr")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("both", "primary", "companion"), default="both")
    parser.add_argument("--document-revision", help="explicit full local commit with guarded Q, V, Y and AA papers")
    args = parser.parse_args()
    if args.document_revision is not None and not re.fullmatch(r"[a-f0-9]{40}", args.document_revision):
        parser.error("--document-revision must be an exact 40-character commit")
    for mode in MODES if args.mode == "both" else (args.mode,):
        replay(mode, args.document_revision)


if __name__ == "__main__":
    main()
