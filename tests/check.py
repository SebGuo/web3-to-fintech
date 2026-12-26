"""Offline checks for this collection. Run with Python 3.9+."""
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise SystemExit(message)


skills = set()
for folder in (root / "skills").iterdir():
    if not folder.is_dir():
        continue
    file = folder / "SKILL.md"
    head, body = file.read_text(encoding="utf-8").split("\n---\n", 1)
    first, name, desc = head.splitlines()
    require(first == "---" and name == "name: " + folder.name, file)
    require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", folder.name), file)
    require(desc.startswith("description: ") and json.loads(desc[13:]).strip(), file)
    require(body.strip().startswith("# ") and len(body.split()) >= 80, file)
    skills.add(folder.name)

rows = json.loads((root / "tests/routes.json").read_text(encoding="utf-8"))
require(len(rows) == len(skills) == 4, "Unexpected collection size")
by_name = {r["skill"]: r for r in rows}
require(set(by_name) == skills, "Missing routing fixtures")
for r in rows:
    require(r["accept"].strip() and r["accept_zh"].strip(), r)
    require(r["skill"] != r["route_instead"], r)
    require(r["reject"] == by_name[r["route_instead"]]["accept"], r)

for file in root.rglob("*.md"):
    md = file.read_text(encoding="utf-8")
    if file.name.startswith("README"):
        for skill in skills:
            require(f"](skills/{skill}/SKILL.md)" in md, skill)
    for link in re.findall(r"\]\(([^)]+)\)", md):
        if not link.startswith(("https://", "#")):
            target = (file.parent / link.split("#")[0]).resolve()
            require(root in target.parents and target.is_file(), link)
print(f"OK: {len(skills)} skills, {len(rows)} routing sets, local Markdown links")
