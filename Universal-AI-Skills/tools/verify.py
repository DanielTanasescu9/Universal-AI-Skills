"""Check downloaded Universal AI Skills files against the official SHA256SUMS.

Standard library only (Python 3.9+). Two checks:

  python tools/verify.py FOLDER
      Every file in FOLDER that SHA256SUMS lists must match its checksum.
      SHA256SUMS is read from FOLDER unless --sums points elsewhere
      (use the copy from the official repo, not one that came with a download).

  python tools/verify.py --rebuild [--sums PATH]
      Rebuild every zip from this source tree (needs PyYAML) and compare with
      the official checksums. Builds are reproducible, so a match proves the
      published zips contain exactly this source.

Exit codes: 0 all checked files match, 1 a mismatch or a listed file missing
from a full check, 2 bad input.
"""
import argparse, hashlib, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def read_sums(path):
    sums = {}
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        digest, sep, name = line.partition("  ")
        if not sep or len(digest) != 64 or any(c not in "0123456789abcdef" for c in digest):
            raise ValueError(f"{path}: line {n} is not '<sha256>  <file>'")
        if name.startswith("/") or ".." in Path(name).parts:
            raise ValueError(f"{path}: line {n} has an unsafe path: {name}")
        sums[name] = digest
    if not sums:
        raise ValueError(f"{path}: no checksums found")
    return sums


def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def check(folder, sums, require_all):
    ok = bad = missing = 0
    for name, digest in sorted(sums.items()):
        f = folder / name
        if not f.is_file():
            missing += 1
            if require_all:
                print(f"MISSING   {name}")
            continue
        if sha256(f) == digest:
            ok += 1
        else:
            bad += 1
            print(f"MISMATCH  {name}  (not the official file: do not use it)")
    print(f"{ok} match, {bad} mismatch, {missing} listed but not present")
    if ok + bad == 0:
        print("No listed files found in this folder.")
        return 1
    return 1 if bad or (require_all and missing) else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder", nargs="?", type=Path, help="folder with downloaded files")
    ap.add_argument("--sums", type=Path, help="official SHA256SUMS (default: FOLDER/SHA256SUMS)")
    ap.add_argument("--rebuild", action="store_true", help="rebuild from this source tree and compare")
    a = ap.parse_args()
    try:
        if a.rebuild:
            sums = read_sums(a.sums) if a.sums else None
            r = subprocess.run([sys.executable, str(ROOT / "tools" / "build.py")], cwd=ROOT)
            if r.returncode:
                print("build failed"); return 1
            if sums is None:
                print("Rebuilt. Pass --sums with the official SHA256SUMS to compare."); return 0
            return check(ROOT / "dist", sums, require_all=True)
        if a.folder is None or not a.folder.is_dir():
            ap.error("give a folder, or use --rebuild")
        sums_path = a.sums or a.folder / "SHA256SUMS"
        if not sums_path.is_file():
            ap.error(f"{sums_path} not found")
        return check(a.folder, read_sums(sums_path), require_all=False)
    except ValueError as e:
        print("error:", e, file=sys.stderr); return 2


if __name__ == "__main__":
    raise SystemExit(main())
