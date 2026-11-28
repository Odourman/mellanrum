#!/usr/bin/env python3
"""Verify original complete PR62 Pachinko ZIP, CRC, SHA256SUMS and three immutable ROMs."""
import argparse
import hashlib
import json
import pathlib
import sys
import zipfile

ap=argparse.ArgumentParser()
ap.add_argument("evidence_zip",help="Downloaded MELLANRUM_PR62_PACHINKO_DEEP_DIAGNOSTICS_EVIDENCE.zip")
args=ap.parse_args()
p=pathlib.Path(args.evidence_zip)
expected={
    "ROMS/PR62_NTSC_F6.bin":"4d48a19e81f4d50e86fbda406deacd081b6fb72e0f7a7da9cc9e547c3f7d1ace",
    "ROMS/PR61_NTSC_F6.bin":"ef23e846b6b5ed9ba120ffbced01670d1bd29cf7b8cb2d0dcce841820bb81bf8",
    "ROMS/PR58_NTSC_F6.bin":"4d14a6c8a886962f0ab5def14e69309676bc5dacb805c7aeca2ab1ff225cf7d5",
}
with zipfile.ZipFile(p) as z:
    assert z.testzip() is None,"ZIP CRC failed"
    lines=z.read("SHA256SUMS.txt").decode("utf-8").splitlines()
    for line in lines:
        sha,path=line.split("  ",1)
        assert hashlib.sha256(z.read(path)).hexdigest()==sha,("manifest mismatch",path)
    assert len(lines)==len(z.namelist())-1
    for path,sha in expected.items():
        data=z.read(path)
        assert len(data)==16384 and hashlib.sha256(data).hexdigest()==sha,("ROM mismatch",path)
    report={"zip_bytes":p.stat().st_size,"zip_sha256":hashlib.file_digest(p.open("rb"),"sha256").hexdigest(),
            "zip_entries":len(z.namelist()),"manifest_pass":len(lines),"roms_verified":sorted(expected),"CRC":"PASS"}
print(json.dumps(report,indent=2,ensure_ascii=False))
