#!/usr/bin/env python3
"""Lint every skill (or the ones named). Errors fail the build; warnings track quality work.

Usage:
  python tools/check.py                 # all skills, summary of warnings
  python tools/check.py okf validate    # selected skills
  python tools/check.py -v              # print every warning
"""
import argparse
import difflib
import re
import sys
from collections import Counter
from pathlib import Path

import yaml

from common import SKILLS, ROOT, injections, load_config, read_frontmatter, skill_names

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\]\(([^)\s]+)\)")
SCRIPT_RE = re.compile(r"`python3? (scripts/[\w./-]+)")
MAX_LINES = 500
DUP_DESC_RATIO = 0.80
SHARED_LINE_MIN_SKILLS = 10      # a line in >= this many skills counts as boilerplate
OLD_LICENSE_MARKERS = ("Mandatory license integrity gate", "CC BY-NC", "Non-Commercial Protection Protocol")


def check_skill(name, config):
    errors, warnings = [], []
    d = SKILLS / name
    injected = {i["dest"] for i in injections(config, name)}

    for i in injections(config, name):
        if not (ROOT / i["src"]).is_file():
            errors.append(f"shared source missing: {i['src']}")
        if (d / i["dest"]).exists():
            errors.append(f"{i['dest']} exists in the skill folder but is injected at build; edit {i['src']} instead")

    skill_md = d / "SKILL.md"
    if not skill_md.is_file():
        return ["SKILL.md missing"], warnings, None
    text = skill_md.read_text(encoding="utf-8")
    try:
        meta, body = read_frontmatter(text)
    except (ValueError, yaml.YAMLError) as e:
        return [f"SKILL.md: {e}"], warnings, None

    n = meta.get("name")
    if n != name:
        errors.append(f"frontmatter name '{n}' does not match folder '{name}'")
    if not isinstance(n, str) or not NAME_RE.match(n or "") or len(n) > 64:
        errors.append("name must be kebab-case, max 64 chars")
    if isinstance(n, str) and ("claude" in n or "anthropic" in n):
        errors.append("name must not contain 'claude' or 'anthropic'")
    desc = meta.get("description")
    if not isinstance(desc, str) or not desc.strip():
        errors.append("description missing")
        desc = ""
    else:
        if len(desc) > 1024:
            errors.append(f"description is {len(desc)} chars (max 1024)")
        if "<" in desc or ">" in desc:
            errors.append("description must not contain angle brackets")

    oa = d / "agents" / "openai.yaml"
    if not oa.is_file():
        errors.append("agents/openai.yaml missing")
    else:
        try:
            y = yaml.safe_load(oa.read_text(encoding="utf-8"))
            if not isinstance(y, dict) or not isinstance((y.get("interface") or {}).get("display_name"), str):
                errors.append("agents/openai.yaml: interface.display_name missing")
        except yaml.YAMLError as e:
            errors.append(f"agents/openai.yaml: {e}")

    # Relative links and script references must resolve after build-time injection.
    for md in [skill_md] + sorted((d / "references").glob("*.md")) if (d / "references").is_dir() else [skill_md]:
        rel_dir = md.parent.relative_to(d)
        link_text = md.read_text(encoding="utf-8")
        # Example links inside fenced blocks or inline code are not real links.
        link_text = re.sub(r"```.*?```", "", link_text, flags=re.S)
        link_text = re.sub(r"`[^`\n]*`", "", link_text)
        for link in LINK_RE.findall(link_text):
            if re.match(r"^[a-z]+:", link) or link.startswith("#"):
                continue
            target = (rel_dir / link.split("#")[0]).as_posix()
            target = Path(target).as_posix()
            if not (d / target).exists() and target not in injected:
                errors.append(f"{md.relative_to(d)}: broken link {link}")
    for script in set(SCRIPT_RE.findall(text)):
        if not (d / script).exists() and script not in injected:
            errors.append(f"SKILL.md references {script}, which does not exist")

    lines = text.count("\n") + 1
    if lines > MAX_LINES:
        warnings.append(f"SKILL.md has {lines} lines (aim for <= {MAX_LINES}; move detail to references/)")
    for marker in OLD_LICENSE_MARKERS:
        if marker in text:
            errors.append(f"old license text present ('{marker}'); v2 is Apache 2.0 via the injected LICENSE and NOTICE")
    if re.search(r"^#+\s*When to use", body, re.M | re.I):
        warnings.append("body has a 'When to use' section (move it into the description; the body loads only after triggering)")
    if "Template note (delete)" in text:
        errors.append("template note left in SKILL.md")
    desc_words = len(desc.split())
    if desc_words > 130:
        warnings.append(f"description is {desc_words} words (aim for about 100)")
    if "references/standards.md" not in text:
        warnings.append("does not link references/standards.md yet (Phase 2-4 rewrite)")
    return errors, warnings, (desc, [l.strip() for l in body.splitlines() if l.strip()])



ROOT_DOCS = ("README.md", "CHANGELOG.md", "LICENSE", "NOTICE", "docs/OVERLAP_MAP.md")


def check_repo(names):
    """Repository-level checks: root docs exist, LICENSE/NOTICE match shared/, README lists every skill once and its links resolve."""
    from common import ROOT
    errors = []
    for f in ROOT_DOCS:
        if not (ROOT / f).is_file():
            errors.append(f"{f} missing at the repository root")
    for f in ("LICENSE", "NOTICE"):
        if (ROOT / f).is_file() and (ROOT / f).read_bytes() != (ROOT / "shared" / f).read_bytes():
            errors.append(f"{f} differs from shared/{f} (copy shared/{f} to the root)")
    readme = ROOT / "README.md"
    if readme.is_file():
        text = re.sub(r"```.*?```", "", readme.read_text(encoding="utf-8"), flags=re.S)
        listed = re.findall(r"\]\(skills/([a-z0-9-]+)/SKILL\.md\)", text)
        for n in sorted(set(names) - set(listed)):
            errors.append(f"README.md does not list skill {n}")
        for n in sorted(set(listed) - set(names)):
            errors.append(f"README.md lists unknown skill {n}")
        for n in sorted({n for n in listed if listed.count(n) > 1}):
            errors.append(f"README.md lists {n} more than once")
        for link in LINK_RE.findall(re.sub(r"`[^`\n]*`", "", text)):
            if re.match(r"^[a-z]+:", link) or link.startswith("#"):
                continue
            if not (ROOT / link.split("#")[0]).exists():
                errors.append(f"README.md: broken link {link}")
    return errors


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("skills", nargs="*")
    ap.add_argument("-v", "--verbose", action="store_true")
    a = ap.parse_args()
    config = load_config()
    all_names = skill_names()
    names = a.skills or all_names
    unknown = [s for s in names if s not in all_names]
    if unknown:
        print("unknown skill(s): " + ", ".join(unknown))
        return 2

    results, descs, bodies = {}, {}, {}
    for name in names:
        e, w, extra = check_skill(name, config)
        results[name] = (e, w)
        if extra:
            descs[name], bodies[name] = extra

    # Cross-skill checks (only meaningful when checking several skills).
    for x, y in ((x, y) for i, x in enumerate(descs) for y in list(descs)[i + 1:]):
        r = difflib.SequenceMatcher(None, descs[x].lower(), descs[y].lower()).ratio()
        if r >= DUP_DESC_RATIO:
            results[x][1].append(f"description {r:.0%} similar to {y}")
    counts = Counter(l for b in bodies.values() for l in set(b))
    shared_pct = {}
    if len(bodies) >= SHARED_LINE_MIN_SKILLS:
        for name, b in bodies.items():
            total = sum(len(l) for l in b) or 1
            shared_pct[name] = 100 * sum(len(l) for l in b if counts[l] >= SHARED_LINE_MIN_SKILLS) / total

    repo_errors = check_repo(all_names) if not a.skills else []
    for msg in repo_errors:
        print(f"ERROR   repository: {msg}")
    n_err = sum(len(e) for e, _ in results.values()) + len(repo_errors)
    n_warn = sum(len(w) for _, w in results.values())
    for name, (e, w) in results.items():
        for msg in e:
            print(f"ERROR   {name}: {msg}")
        if a.verbose:
            for msg in w:
                print(f"warning {name}: {msg}")
    if not a.verbose and n_warn:
        kinds = Counter(re.sub(r"\d+%? ?|similar to \S+|\(.*\)", "", m).strip() for _, w in results.values() for m in w)
        print("Warnings (run with -v for detail):")
        for k, c in kinds.most_common():
            print(f"  {c:3d} x {k}")
    if shared_pct:
        avg = sum(shared_pct.values()) / len(shared_pct)
        print(f"Boilerplate: {avg:.0f}% of SKILL.md body text is shared across >= {SHARED_LINE_MIN_SKILLS} skills (target: under 15%)")
    print(f"Checked {len(results)} skill(s): {n_err} error(s), {n_warn} warning(s)")
    return 1 if n_err else 0


if __name__ == "__main__":
    sys.exit(main())
