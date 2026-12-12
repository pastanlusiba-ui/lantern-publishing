#!/usr/bin/env python3
"""Generate one company's 10 agent files from roles/*.md and companies/<slug>/profile.yaml.

Usage: python3 tools/make_company.py <slug>
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIELDS = ("company", "slug", "category", "ages", "formats", "markets")


def read_profile(slug):
    path = ROOT / "companies" / slug / "profile.yaml"
    profile = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.lstrip().startswith("#") and ":" in line:
            key, value = line.split(":", 1)
            profile[key.strip()] = value.strip()
    missing = [f for f in FIELDS if not profile.get(f)]
    if missing:
        sys.exit(f"{path}: missing {', '.join(missing)}")
    if profile["slug"] != slug:
        sys.exit(f"{path}: slug is {profile['slug']!r}, expected {slug!r}")
    return profile


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    slug = sys.argv[1]
    profile = read_profile(slug)
    out_dir = ROOT / ".claude" / "agents"
    for template in sorted((ROOT / "roles").glob("*.md")):
        text = template.read_text(encoding="utf-8")
        for field in FIELDS:
            text = text.replace("{" + field + "}", profile[field])
        out = out_dir / f"lantern-{slug}-{template.stem}.md"
        out.write_text(text, encoding="utf-8")
        print(f"wrote {out.relative_to(ROOT)}")
    for sub in ("lessons", "skill-drafts", "titles"):
        (ROOT / "companies" / slug / sub).mkdir(parents=True, exist_ok=True)


if __name__ == "__main__":
    main()
