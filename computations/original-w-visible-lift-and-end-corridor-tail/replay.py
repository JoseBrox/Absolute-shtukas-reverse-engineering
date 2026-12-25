#!/usr/bin/env python3
"""Replay both AP28O exact finite checkers against their published operands."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
# Revision is None only for exact accepted sidecars in the checked-out tree.
INPUTS = {
    "w": ("a15c06d1d6b1f96e61b7942ed9d9d34381403875",
           "research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md",
           23524, "23500ac643ad78f3c61a31a877abf1d0883812a22057a87634ac421b3f22a8b1",
           "4ec4ba21b29038f0eb9bf2f54962922378587d44"),
    "x": ("e6446a668833882097dcb84ba7ac63ac50c7392a",
           "research/foundations-rebuild/one-crossed-pair-compresses-the-actual-moving-terminal-family.md",
           30877, "b8a87c803714fdca5fd6cd2e0aa1681dd0d0543ddb274bbcc42eb1e3d48ec915",
           "4f78b9b697587add1dd64d147ed4f3983f0226dd"),
    "j": ("939594efba7480b2aed27796a641c0ae725cb700",
           "research/foundations-rebuild/full-native-three-row-admission-through-zero-residual.md",
           23432, "4c8f3a525459ba54e687c524b9ab3920cbaf9e98badddade9d66cce2c785da03",
           "8ee8b9a9f9e1b485e562ffd6a07a751a23c5f32e"),
    "b": (None,
           "computations/original-w-late-angle-transport-and-observer-credit/inputs/accepted-ap28b-companion.md",
           13691, "616802c68ad15c2f4091ea829930055231bd1447c78c94a2ee015f3c8e4bbd49",
           "78064d77c4760c61693714009f54b8ee18339be4"),
    "e": (None,
           "computations/original-w-late-angle-transport-and-observer-credit/inputs/accepted-ap28e-primary.md",
           16293, "e3ad3278e6dfb9a78d746ab3e24b53144e1d761e61faafb040c2dce1e4c0c4b2",
           "615bf539dc3e7812a0eb2a3cb833b3d700e686f1"),
    "h": (None,
           "computations/original-w-active-refinement-terminal-observer/inputs/accepted-ap28h-primary.md",
           16632, "2e842d2565c04fe78bbd36e1189faf8e63e26b27bdc569e61d62fa02dd1a5d92",
           "e7b311ab04acea168e458637440c67b07c398458"),
    "o": (None,
           "computations/original-w-active-refinement-terminal-observer/inputs/accepted-ap28h-observer-companion.md",
           15383, "1cd606bebc1a2b1da795d1c3ed8c468416e550e17a6e70f9a991ed9a7260314c",
           "401b2a29d33681546d0630bef4fb6613ff6071a7"),
}
MODES = {
    "core": ("wbeho", 418, "d6b352a5624fcaad7393294aef75eb907ef5059866a914a755b1fec6aa645236"),
    "end": ("wxjbhe", 281, "b7df37c929ca726c3fdeb5feacf01ff33510e2463ea686445e821fa89713f1f7"),
}


def read_operand(key):
    revision, path, size, digest, blob = INPUTS[key]
    if revision is None:
        raw = (REPO / path).read_bytes()
    else:
        result = subprocess.run(
            ["git", "--no-optional-locks", "-C", str(REPO), "show", f"{revision}:{path}"],
            check=False, capture_output=True,
        )
        if result.returncode or result.stderr:
            raise RuntimeError(f"cannot read locally pinned Git object {revision}:{path}: "
                               + result.stderr.decode("utf-8", errors="replace"))
        raw = result.stdout
    header = f"blob {len(raw)}".encode("ascii") + b"\0"
    if (len(raw) != size or hashlib.sha256(raw).hexdigest() != digest
            or hashlib.sha1(header + raw).hexdigest() != blob):
        raise RuntimeError(f"exact operand mismatch for {key}: {path}")
    return raw.decode("utf-8")


def replay(mode):
    keys, size, digest = MODES[mode]
    expected = (HERE / f"expected-output-{mode}.txt").read_bytes()
    if len(expected) != size or hashlib.sha256(expected).hexdigest() != digest:
        raise RuntimeError(f"stored transcript identity mismatch for {mode}")
    payload = json.dumps({key: read_operand(key) for key in keys}).encode("utf-8")
    result = subprocess.run(
        [sys.executable, "-B", str(HERE / f"verify-{mode}.py")],
        input=payload, check=False, capture_output=True,
    )
    if result.returncode or result.stderr or result.stdout != expected:
        raise RuntimeError(f"{mode} replay mismatch (return code {result.returncode}): "
                           + result.stderr.decode("utf-8", errors="replace"))
    print(f"AP28O {mode}: exact {size}-byte transcript; empty stderr")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("both", "core", "end"), default="both")
    args = parser.parse_args()
    for mode in MODES if args.mode == "both" else (args.mode,):
        replay(mode)


if __name__ == "__main__":
    main()
