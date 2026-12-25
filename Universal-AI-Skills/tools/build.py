#!/usr/bin/env python3
"""Build installable skill packages.

For each skill: run check.py rules, copy the skill to build/<name>/, inject the shared
files from tools/build_config.json, and write a reproducible zip to dist/<name>.zip.
Also writes dist/UNIVERSAL_AI_SKILLS-<version>.zip (README, CHANGELOG, LICENSE, NOTICE,
docs/OVERLAP_MAP.md and skills/<name>/ for all skills) and dist/SHA256SUMS.
Each dist/<name>.zip holds one skill folder: the form Claude and ChatGPT both upload
(ChatGPT rejects archives that contain several skills).

Zips are byte-for-byte reproducible: same sources give the same SHA-256, which is what
makes a release verifiable (tools/verify.py --rebuild).

Usage:
  python tools/build.py                          # all skills, version from VERSION
  python tools/build.py --version 2.0.0
"""
import argparse
import hashlib
import shutil
import sys
import zipfile
from pathlib import Path

from common import ROOT, SKILLS, injections, load_config, skill_names
import check

BUILD = ROOT / "build"
DIST = ROOT / "dist"
FIXED_TIME = (1980, 1, 1, 0, 0, 0)


def add_tree(zf, folder, prefix):
    for p in sorted(folder.rglob("*")):
        if p.is_symlink():
            raise SystemExit(f"symlink not allowed in package: {p}")
        if not p.is_file() or "__pycache__" in p.parts:
            continue
        info = zipfile.ZipInfo(f"{prefix}/{p.relative_to(folder).as_posix()}", FIXED_TIME)
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = (0o755 if p.suffix == ".py" else 0o644) << 16
        zf.writestr(info, p.read_bytes())


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--version", default=(ROOT / "VERSION").read_text().strip())
    a = ap.parse_args()
    config = load_config()
    names = skill_names()

    failed = False
    for name in names:
        errors, _, _ = check.check_skill(name, config)
        for e in errors:
            print(f"ERROR   {name}: {e}")
            failed = True
    for e in check.check_repo(names):
        print(f"ERROR   repository: {e}")
        failed = True
    if failed:
        print("Build stopped: fix the errors above.")
        return 1

    shutil.rmtree(BUILD, ignore_errors=True)
    shutil.rmtree(DIST, ignore_errors=True)
    BUILD.mkdir()
    DIST.mkdir()
    for name in names:
        out = BUILD / name
        shutil.copytree(SKILLS / name, out, ignore=shutil.ignore_patterns("__pycache__", ".DS_Store"))
        for inj in injections(config, name):
            dest = out / inj["dest"]
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / inj["src"], dest)
        with zipfile.ZipFile(DIST / f"{name}.zip", "w") as zf:
            add_tree(zf, out, name)

    bundle = DIST / f"UNIVERSAL_AI_SKILLS-{a.version}.zip"
    top = f"UNIVERSAL_AI_SKILLS-{a.version}"
    with zipfile.ZipFile(bundle, "w") as zf:
        for doc in check.ROOT_DOCS:  # README links point to skills/<name>/, as in the repository
            info = zipfile.ZipInfo(f"{top}/{doc}", FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            zf.writestr(info, (ROOT / doc).read_bytes())
        add_tree(zf, BUILD, f"{top}/skills")

    sums = []
    for z in sorted(DIST.rglob("*.zip")):
        sums.append(f"{hashlib.sha256(z.read_bytes()).hexdigest()}  {z.relative_to(DIST).as_posix()}")
    (DIST / "SHA256SUMS").write_text("\n".join(sums) + "\n", encoding="utf-8")
    print(f"Built {len(names)} skills + 1 bundle into dist/ (version {a.version})")
    print("Checksums: dist/SHA256SUMS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
