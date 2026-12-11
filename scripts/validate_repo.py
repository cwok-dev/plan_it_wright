"""Validate the shareable skill package using only the Python standard library."""

from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"(?<!!)\[[^\]\n]+\]\(([^)\n]+)\)")


def validate(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    skill_dirs = sorted(p.parent for p in (root / "skills").glob("*/SKILL.md"))
    if not skill_dirs:
        errors.append("No skills/*/SKILL.md found")
    for skill in skill_dirs:
        entry = skill / "SKILL.md"
        content = entry.read_text(encoding="utf-8-sig")
        match = re.match(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|$)", content, re.S)
        if not match:
            errors.append(f"{entry.relative_to(root)}: missing frontmatter")
            continue
        # This package uses single-line plain strings; this is not a general YAML parser.
        fields = dict(re.findall(r"^([a-z-]+):[ \t]*(.+)$", match[1], re.M))
        if fields.get("name") != skill.name:
            errors.append(f"{entry.relative_to(root)}: name must match folder")
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", skill.name) or len(skill.name) >= 64:
            errors.append(f"{skill.name}: invalid skill name")
        if not fields.get("description", "").strip():
            errors.append(f"{entry.relative_to(root)}: missing description")
        metadata = skill / "agents" / "openai.yaml"
        if not metadata.is_file():
            errors.append(f"{skill.name}: missing agents/openai.yaml")
        elif f"${skill.name}" not in metadata.read_text(encoding="utf-8-sig"):
            errors.append(f"{skill.name}: default prompt must mention skill")

    for document in root.rglob("*.md"):
        if any(part in {".git", ".venv", "node_modules", "outputs"} for part in document.relative_to(root).parts):
            continue
        content = document.read_text(encoding="utf-8-sig")
        for target in LINK.findall(content):
            target = target.strip().removeprefix("<").removesuffix(">")
            parsed = urlsplit(target)
            if parsed.scheme or target.startswith("#"):
                continue
            path = (document.parent / unquote(parsed.path)).resolve()
            if not path.is_relative_to(root.resolve()):
                errors.append(f"{document.relative_to(root)}: link outside repository: {target}")
            elif not path.exists():
                errors.append(f"{document.relative_to(root)}: broken link: {target}")
            # A distributed skill must remain usable after copying only its folder.
            for skill in skill_dirs:
                if document.is_relative_to(skill) and not path.is_relative_to(skill.resolve()):
                    errors.append(f"{document.relative_to(root)}: link outside skill package: {target}")

    return errors


if __name__ == "__main__":
    problems = validate()
    if problems:
        print("Validation failed:")
        for problem in problems:
            print(f"- {problem}")
        sys.exit(1)
    print("PASS: skill metadata, local Markdown links, and portable package references")
    print("Content quality, rendered layouts, and prototype behavior require separate review.")
