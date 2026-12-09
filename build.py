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
