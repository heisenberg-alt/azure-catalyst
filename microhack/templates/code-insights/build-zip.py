#!/usr/bin/env python3
"""Bundle every *.report.json in this folder into contoso-code-insights.zip.

Enforces the Azure Catalyst ZIP upload limits: JSON files only, fewer than 100 files,
under 50 MB compressed and 500 MB uncompressed, no nested ZIPs, no path traversal.
"""
import pathlib, sys, zipfile

here = pathlib.Path(__file__).parent
files = sorted(here.glob("*.report.json"))
if not files:
    sys.exit("no *.report.json files found")
out = here / "contoso-code-insights.zip"
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for f in files:
        z.write(f, f.name)
infos = zipfile.ZipFile(out).infolist()
assert len(infos) < 100 and all(i.filename.endswith(".json") for i in infos)
assert out.stat().st_size < 50 * 1024 * 1024 and sum(i.file_size for i in infos) < 500 * 1024 * 1024
print(f"{out.name}: {len(infos)} report(s), {out.stat().st_size} bytes compressed")
for i in infos:
    print(f"  {i.filename}  ({i.file_size} bytes)")
