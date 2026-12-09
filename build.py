"""Build the self-contained web demo from the template and sample data."""

import base64
import json
import re
import os
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parent
template = (root / "index.template.html").read_text(encoding="utf-8")
records = json.loads((root / "data/candidates.json").read_text(encoding="utf-8"))
if not isinstance(records, list) or any(not isinstance(row, dict) for row in records):
    raise ValueError("Candidates must be a list of objects")
ids = [row.get("id") for row in records]
if any(not isinstance(value, str) or not value.strip() for value in ids) or len(set(ids)) != len(ids):
    raise ValueError("Candidate identifiers must be nonempty and unique")
for row in records:
    if not isinstance(row.get("screened"), bool) or not isinstance(row.get("interviewed"), bool):
        raise ValueError(f"Invalid funnel flags for {row['id']}")
    if row["interviewed"] and not row["screened"]:
        raise ValueError(f"Interview without screening for {row['id']}")
dataset = json.dumps(records, separators=(",", ":")).replace("<", "\\u003c")
workbook = base64.b64encode(
    (root / "data/recruitment-pipeline-tracker.xlsx").read_bytes()
).decode("ascii")
for marker in ("%%APPLICANTS%%", "%%WORKBOOK%%"):
    if template.count(marker) != 1:
        raise ValueError(f"Expected exactly one {marker} placeholder in template")
replacements = {"%%APPLICANTS%%": dataset, "%%WORKBOOK%%": workbook}
html = re.sub(r"%%(?:APPLICANTS|WORKBOOK)%%", lambda match: replacements[match.group()], template)

output = root / "dist/index.html"
output.parent.mkdir(exist_ok=True)
with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=output.parent, delete=False) as temp:
    temp_path = Path(temp.name)
    try:
        temp.write(html)
        temp.close()
        os.chmod(temp_path, 0o644)
        os.replace(temp_path, output)
    finally:
        temp_path.unlink(missing_ok=True)
