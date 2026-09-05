"""Verify the frozen SmartWatch fixture without loading the GUI."""
import hashlib
import json
from pathlib import Path

fixture = Path(__file__).resolve().parent / "fixtures" / "twin-project"
manifest = json.loads((fixture / "fixture-manifest.json").read_text())
failures = []
for name, expected in manifest["files"].items():
    path = fixture / name
    if not path.is_file():
        failures.append(f"Missing: {name}")
    elif hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        failures.append(f"Changed: {name}")
if failures:
    raise SystemExit("\n".join(failures))
print(f"PASS: {len(manifest['files'])} fixture files match source {manifest['source_commit']}")
