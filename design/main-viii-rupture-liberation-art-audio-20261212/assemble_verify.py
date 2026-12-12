#!/usr/bin/env python3
"""Reassemble the exact 198-file SOURCE_ONLY art/audio archive from GitHub Git blobs."""
from pathlib import Path
import hashlib, zipfile
base=Path(__file__).parent
parts=sorted((base/'archive_parts').glob('art_audio.zip.part-*'))
assert len(parts)==15, f"Expected 15 ordered parts, got {len(parts)}"
out=base/'MELLANRUM_MAIN_VIII_RUPTURE_LIBERATION_GRAPHICS_AUDIO_SOURCE_ONLY_20261212.zip'
with out.open('wb') as dest:
    for part in parts: dest.write(part.read_bytes())
actual=hashlib.sha256(out.read_bytes()).hexdigest()
expected='43a94b89a4d47e821802c8087cb1e8aac2c1dff871e74e30857e1e605f4acc4b'
assert actual==expected, f'ZIP SHA256 mismatch: {actual}'
with zipfile.ZipFile(out) as z:
    assert z.testzip() is None, 'ZIP CRC failure'
    lines=z.read('MANIFEST.sha256').decode().splitlines()
    for line in lines:
        sha,p=line.split('  ',1)
        assert hashlib.sha256(z.read(p)).hexdigest()==sha,p
    assert len(lines)==197 and len(z.namelist())==198
print('GITHUB_REASSEMBLY_PASS',len(parts),'parts',out.stat().st_size,'bytes',len(lines),'manifest entries',actual)
