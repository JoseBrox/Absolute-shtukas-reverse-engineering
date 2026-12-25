#!/usr/bin/env python3
"""Replay the preserved AP28F lower and exact original-roster optimum."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
UPPER = "computations/original-paid-roster-two-exchange-optimum"
LOWER = "computations/original-paid-roster-one-exchange-lower"
STOCK = (
    "d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e:"
    "computations/three-original-pattern-blocks/verify.js"
)
OUT = {
    "lower": (902, "f34240a3c975dafc6e73ecca92e4d6c928d88922f0a05e344c1fafbb86b77895"),
    "optimum": (535, "4eb82a0e26bbc64b625315bdcaca2a6a3e6d1d4757f6e7fb0a63979553ce2b30"),
    "overcover": (351, "d460eaabfae703f6446534c8b5eb3ffcb0db90fb65d6c9485acaa50436c847f8"),
}


def read(root, rel):
    return (root / rel).read_bytes().decode("utf-8")


def compare(root, label, file, expect, payload, *flags):
    wanted = (root / expect).read_bytes()
    if (len(wanted), hashlib.sha256(wanted).hexdigest()) != OUT[label]:
        raise SystemExit(f"{label}: saved transcript is not the pinned payload")
    run = subprocess.run(
        [sys.executable, str(root / file), *flags],
        input=json.dumps(payload).encode("utf-8"),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        cwd=root,
    )
    if run.returncode or run.stderr or run.stdout != wanted:
        sys.stderr.buffer.write(run.stderr)
        raise SystemExit(f"{label}: replay did not match {expect}")
    print(f"{label}: exact {len(wanted)}-byte transcript", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--mode", choices=("canonical", "audit", "all"), default="canonical")
    args = parser.parse_args()
    root = args.root.resolve()
    data = {
        "stock": subprocess.check_output(["git", "-C", str(root), "show", STOCK]).decode("utf-8"),
        "fo": read(root, "computations/original-paid-roster-overlap/verify.py"),
        "fl": read(root, "computations/original-all-prime-name-reallocation/verify.py"),
        "fm": read(
            root,
            "computations/original-paid-all-prime-name-reallocation/"
            "ap27fm-explicit-paid-integral-basis-on-the-frozen-original-roster-coefficients.txt",
        ),
    }
    lower = {
        **data,
        "certificate": read(root, f"{LOWER}/certificate.json"),
    }
    lower_checker = read(root, f"{LOWER}/verify.py")
    closures = read(root, f"{UPPER}/profile-closures.json")
    closure_checker = read(root, f"{UPPER}/profile-closures.py")

    if args.mode in ("canonical", "all"):
        compare(root, "lower", f"{LOWER}/verify.py", f"{LOWER}/expected-output.txt", lower, "--stdin")
        exact = {
            **data,
            "lower_checker": lower_checker,
            "lower_certificate": lower["certificate"],
            "lower_transcript": read(root, f"{LOWER}/expected-output.txt"),
            "certificate": read(root, f"{UPPER}/certificate.json"),
            "closure_checker": closure_checker,
            "closure_certificate": closures,
        }
        compare(root, "optimum", f"{UPPER}/verify.py", f"{UPPER}/expected-output.txt", exact)

    if args.mode in ("audit", "all"):
        independent = {
            "lower_check": lower_checker,
            "lower_data": lower,
            "closure_check": closure_checker,
            "closures": closures,
        }
        compare(
            root, "overcover", f"{UPPER}/verify-overcover.py",
            f"{UPPER}/expected-output-overcover.txt", independent,
        )


if __name__ == "__main__":
    main()
