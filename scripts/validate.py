import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]

def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")

market = json.loads(read(root / ".cursor-plugin/marketplace.json"))
seen = set()
for entry in market["plugins"]:
    name = entry["name"]
    assert name not in seen, f"Duplicate plugin: {name}"
    seen.add(name)
    directory = root / entry["source"]
    manifest = json.loads(read(directory / ".cursor-plugin/plugin.json"))
    assert manifest["name"] == name and manifest["version"], name
    for rule in (directory / "rules").glob("*.mdc"):
        assert read(rule).startswith("---\n"), rule
    for skill in (directory / "skills").glob("*/SKILL.md"):
        content = read(skill)
        assert content.startswith("---\n") and f"name: {skill.parent.name}\n" in content, skill
print(f"Validated {len(seen)} plugins")
