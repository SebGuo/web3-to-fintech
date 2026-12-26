"""Offline release checks. No agent or network calls."""
import hashlib
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
def require(test, error):
    if not test:
        raise SystemExit(str(error))

def read(path):
    return json.loads((root / path).read_text(encoding="utf-8"))

rows = read("tests/routes.json")
index = {row["skill"]: row for row in rows}
names = {p.name for p in (root / "skills").iterdir() if p.is_dir()}
require(len(rows) == len(names) == 4 and set(index) == names, "inventory mismatch")
for name, row in index.items():
    file = root / "skills" / name / "SKILL.md"
    head, body = file.read_text(encoding="utf-8").split("\n---\n", 1)
    first, key, desc = head.splitlines()
    require(first == "---" and key == "name: " + name, name)
    require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name), name)
    require(desc.startswith("description: ") and json.loads(desc[13:]).strip(), name)
    require(body.strip().startswith("# ") and len(body.split()) >= 80, name)
    digest = hashlib.sha256(file.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    require(digest == row["sha256"], "Review changed content and update fixture hash for " + name)
    alt = row["route_instead"]
    require(alt in names and alt != name, name)
    for suffix in ("", "_zh"):
        pos, neg = row["accept"+suffix], row["reject"+suffix]
        require(pos.strip() and neg != pos and neg == index[alt]["accept"+suffix], name)
    require(re.search("[一-鿿]", row["accept_zh"]), name)
    require(all(row[k].strip() for k in ("expected", "boundary", "boundary_expected")), name)
for path in root.rglob("*.md"):
    md = path.read_text(encoding="utf-8")
    if path.name.startswith("README"):
        for name in names:
            require(f"](skills/{name}/SKILL.md)" in md, name)
    for link in re.findall(r"\]\(([^)]+)\)", md):
        if not link.startswith(("https://", "#")):
            target = (path.parent / link.split("#")[0]).resolve()
            require(root in target.parents and target.is_file(), link)
print("OK", len(names), "skills, checksums, local links and routing sets")
