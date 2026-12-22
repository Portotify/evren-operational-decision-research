"""Verify this release's byte manifests and its original signed effect evidence."""
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
VERIFIER = "verifier/verify_portotify_capsule.py"
PUBLIC_KEY = "evidence/research-test-key.pub"
EXPORTS = tuple(f"evidence/exports/export-{i:02d}.json" for i in range(1, 25))
PIN = "935b0efcbbe9fee666066833830eac2361f761d38d1e232eda7574d341f1f980"
MANIFEST_ROW = re.compile(r"([0-9a-f]{64}) \*([A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*)")


def verify_manifest(name):
    entries = {}
    for line in (ROOT / name).read_text(encoding="utf-8").splitlines():
        match = MANIFEST_ROW.fullmatch(line)
        if not match:
            raise ValueError(f"Invalid manifest line in {name}")
        expected, relative = match.groups()
        hidden = any(part.startswith(".") for part in relative.split("/"))
        allowed_attributes = name == "SHA256SUMS" and relative == ".gitattributes"
        if relative == name or relative in entries or (hidden and not allowed_attributes):
            raise ValueError(f"Invalid manifest path in {name}")
        path = ROOT / relative
        if path.is_symlink() or path.is_junction() or path.resolve() != path or not path.is_file():
            raise ValueError(f"Missing or linked file: {relative}")
        if sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError(f"SHA-256 mismatch: {relative}")
        entries[relative] = expected
    return entries


def check_inventory(expected):
    directories = {parent for name in expected for parent in Path(name).parents}
    remaining = set(expected)
    pending = [ROOT]
    while pending:
        directory = pending.pop()
        for path in directory.iterdir():
            relative = path.relative_to(ROOT)
            name = relative.as_posix()
            if path.is_symlink() or path.is_junction():
                raise ValueError(f"Linked package entry: {name}")
            if name == ".git":
                # Skip only the real metadata directory of a normal checkout.
                files = (path / "HEAD", path / "config")
                dirs = (path / "objects", path / "refs")
                if (
                    not path.is_dir()
                    or not all(p.is_file() and p.resolve() == p for p in files)
                    or not all(p.is_dir() and p.resolve() == p for p in dirs)
                ):
                    raise ValueError("Invalid repository-root Git metadata")
                continue
            if path.is_dir() and relative in directories:
                pending.append(path)
            elif path.is_file() and name in remaining:
                remaining.remove(name)
            else:
                raise ValueError(f"Unexpected package entry: {name}")
    if remaining:
        raise ValueError(f"Missing package entry: {min(remaining)}")


def main():
    release = verify_manifest("SHA256SUMS")
    if ".gitattributes" not in release:
        raise ValueError("Package manifest is missing .gitattributes")
    check_inventory(set(release) | {"SHA256SUMS"})

    evidence = verify_manifest("evidence/SHA256SUMS")
    if set(evidence) != {VERIFIER, PUBLIC_KEY, *EXPORTS} or evidence[VERIFIER] != PIN:
        raise ValueError("Unexpected evidence inventory or verifier")
    if any(release.get(path) != digest for path, digest in evidence.items()):
        raise ValueError("Evidence and package manifests disagree")

    signed = 0
    for path in EXPORTS:
        result = subprocess.run(
            [sys.executable, "-I", "-B", str(ROOT / VERIFIER), str(ROOT / path), str(ROOT / PUBLIC_KEY)],
            cwd=ROOT, capture_output=True, text=True, encoding="utf-8", timeout=20,
        )
        lines = result.stdout.splitlines()
        match = re.fullmatch(r"SIGNATURES: VERIFIED \(([1-9][0-9]*)\)", lines[0]) if lines else None
        if (
            result.returncode != 0 or result.stderr or match is None
            or lines[1:] != ["CHAIN: COMPLETE", "AUTHORITY: NOT_EVALUATED"]
        ):
            raise ValueError(f"Verification failed: {path}")
        signed += int(match[1])
    if signed != 47:
        raise ValueError(f"Unexpected signature count: {signed}")
    print("Verified 24 exports and 47 signatures. Authority, commitment and target effect were not evaluated.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        raise SystemExit(f"Verification stopped: {error}") from None
