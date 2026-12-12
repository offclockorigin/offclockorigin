"""Compare a local file with a SHA-256 hash from a trusted source."""
import argparse
import hashlib
import hmac
import re
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("expected", help="64 hexadecimal characters")
    args = parser.parse_args()
    if not re.fullmatch(r"[0-9a-fA-F]{64}", args.expected):
        parser.error("expected SHA-256 must be exactly 64 hexadecimal characters")
    digest = hashlib.sha256()
    try:
        with args.file.open("rb") as f:
            for chunk in iter(lambda: f.read(1024 * 1024), b""):
                digest.update(chunk)
    except OSError as error:
        parser.exit(2, f"Cannot read file: {error.strerror}\n")
    actual = digest.hexdigest()
    matches = hmac.compare_digest(actual, args.expected.lower())
    print(f"{'MATCH' if matches else 'MISMATCH'}: {actual}")
    return 0 if matches else 1

if __name__ == "__main__":
    raise SystemExit(main())
