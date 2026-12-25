"""Shared helpers for build.py and check.py."""
import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
CONFIG = ROOT / "tools" / "build_config.json"
TEXT_SUFFIXES = {".md", ".txt", ".yaml", ".yml", ".json", ".py", ".html"}


def load_config():
    return json.loads(CONFIG.read_text(encoding="utf-8"))


def skill_names():
    return sorted(p.name for p in SKILLS.iterdir() if p.is_dir() and not p.name.startswith("."))


def injections(config, name):
    """List of {src, dest} copied into this skill at build time."""
    return list(config["all"]) + list(config.get("per_skill", {}).get(name, []))


def read_frontmatter(text):
    """Return (metadata dict, body). Raises ValueError on malformed frontmatter."""
    m = re.match(r"\A---\n(.*?)\n---(?:\n|$)", text, re.S)
    if not m:
        raise ValueError("missing or malformed YAML frontmatter")
    data = yaml.safe_load(m.group(1))
    if not isinstance(data, dict):
        raise ValueError("frontmatter is not a mapping")
    return data, text[m.end():]


def normalize(text):
    """Lowercase and collapse whitespace, for tolerant phrase matching."""
    return re.sub(r"\s+", " ", text).strip().lower()
