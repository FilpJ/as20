#!/usr/bin/env python3
"""
Solve SSM-PIN2 style repeated-hash PIN challenges.

Discovered algorithm (from func.js served at the Pin2 challenge page):
    var sha1 = CryptoJS.MD5;   # variable name says sha1, but function is MD5
    var md5 = CryptoJS.SHA1;   # variable name says md5, but function is SHA1
    function verifyPin(pin) {
        return md5(sha1(pin)).toString() === correctHash;
    }

CryptoJS hashes return a WordArray (raw digest bytes), so md5(sha1(pin))
computes SHA1 over the 16 raw bytes of MD5(pin) - NOT over the 32-char hex
string. The page verifies the pin when input.length >= 6 on a 0-9 keypad,
so the input space is numeric PINs of 6 digits (000000-999999).

No PIN or flag is hardcoded: pass the target hash as an argument.
"""

from __future__ import annotations

import argparse
import hashlib
import sys
import time
import urllib.error
import urllib.request

EXIT_OK = 0
EXIT_NOT_FOUND = 1
EXIT_USAGE_ERROR = 2

# Endpoint prefix observed in func.js: fetch("CkEiORRyWcQZnJml9TFy_" + input)
DEFAULT_VERIFY_PREFIX = "CkEiORRyWcQZnJml9TFy_"


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Brute-force numeric PINs hashed as SHA1(MD5(pin).raw_digest())."
    )
    parser.add_argument("target_hash", help="40-character hex SHA-1 hash to match")
    parser.add_argument(
        "--min-length",
        type=int,
        default=6,
        help="minimum numeric PIN length to test (default: 6)",
    )
    parser.add_argument(
        "--max-length",
        type=int,
        default=6,
        help="maximum numeric PIN length to test (default: 6)",
    )
    parser.add_argument(
        "--verify-base",
        default=None,
        help="optional challenge base URL (e.g. http://host:port) to verify the found PIN",
    )
    parser.add_argument(
        "--verify-prefix",
        default=DEFAULT_VERIFY_PREFIX,
        help=f"URL path prefix used by the challenge to fetch the flag (default: {DEFAULT_VERIFY_PREFIX})",
    )
    args = parser.parse_args(argv)

    target = args.target_hash.strip().lower()
    if len(target) != 40 or any(c not in "0123456789abcdef" for c in target):
        parser.error("target_hash must be exactly 40 hexadecimal characters (SHA-1)")
    args.target_hash = target

    if args.min_length < 1 or args.max_length < 1:
        parser.error("PIN lengths must be >= 1")
    if args.max_length > 10:
        parser.error("max PIN length is capped at 10 for brute-force feasibility")
    if args.min_length > args.max_length:
        parser.error("--min-length cannot be greater than --max-length")
    return args


def candidate_pins(min_length: int, max_length: int):
    """Yield numeric PIN strings preserving leading zeros."""
    for length in range(min_length, max_length + 1):
        for value in range(10**length):
            yield f"{value:0{length}d}"


def hash_pin(pin: str) -> str:
    """Compute SHA1 over raw MD5 digest bytes, matching CryptoJS behavior."""
    inner_raw = hashlib.md5(pin.encode("utf-8")).digest()
    return hashlib.sha1(inner_raw).hexdigest()


def verify_remote(base_url: str, prefix: str, pin: str) -> tuple[int, str]:
    url = f"{base_url.rstrip('/')}/{prefix}{pin}"
    try:
        with urllib.request.urlopen(url, timeout=15) as resp:
            return resp.status, resp.read().decode("utf-8", "replace").strip()
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read().decode("utf-8", "replace").strip()


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    total_space = sum(10**length for length in range(args.min_length, args.max_length + 1))

    print(f"[*] Target hash : {args.target_hash}")
    print(f"[*] Algorithm   : SHA1(raw_MD5(pin))")
    print(f"[*] PIN lengths : {args.min_length}..{args.max_length} digits ({total_space} candidates)")

    start = time.perf_counter()
    found: str | None = None
    tested = 0
    for pin in candidate_pins(args.min_length, args.max_length):
        tested += 1
        if hash_pin(pin) == args.target_hash:
            found = pin
            break

    elapsed = time.perf_counter() - start
    rate = tested / elapsed if elapsed > 0 else 0.0
    print(f"[*] Tested {tested} candidates in {elapsed:.3f}s ({rate:,.0f} hashes/s)")

    if found is None:
        print("[-] PIN not found in the given search space.")
        return EXIT_NOT_FOUND

    print(f"[+] PIN found: {found}")

    if args.verify_base:
        status, body = verify_remote(args.verify_base, args.verify_prefix, found)
        print(f"[*] Remote verification GET {args.verify_base.rstrip('/')}/{args.verify_prefix}{found}")
        print(f"    HTTP {status}: {body}")
        if status != 200:
            print("[-] Server rejected the recovered PIN.")
            return EXIT_NOT_FOUND

    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
