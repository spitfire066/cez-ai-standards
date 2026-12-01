import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
market = json.loads((root / ".cursor-plugin/marketplace.json").read_text())
seen = set()
for entry in market["plugins"]:
    name = entry["name"]
    assert name not in seen, f"Duplicate plugin: {name}"
    seen.add(name)
    directory = root / entry["source"]
    manifest = json.loads((directory / ".cursor-plugin/plugin.json").read_text())
    assert manifest["name"] == name and manifest["version"], name
    for rule in (directory / "rules").glob("*.mdc"):
        assert rule.read_text().startswith("---\n"), rule
    for skill in (directory / "skills").glob("*/SKILL.md"):
        content = skill.read_text()
        assert content.startswith("---\n") and f"name: {skill.parent.name}\n" in content, skill
print(f"Validated {len(seen)} plugins")
