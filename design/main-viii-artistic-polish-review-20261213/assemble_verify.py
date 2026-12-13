#!/usr/bin/env python3
"""Reassemble the exact CODA262 GRAPHICS/AUDIO II source-only decision ZIP from 5 GitHub blobs."""
from pathlib import Path
import hashlib,zipfile
base=Path(__file__).parent
files=sorted((base/'archive_parts').glob('art_polish.zip.part-*'))
assert len(files)==5, f'Expected 5 parts: {len(files)}'
expected_sizes=[144000]*4+[81037]
assert [f.stat().st_size for f in files]==expected_sizes
out=base/'MELLANRUM_MAIN_VIII_GRAPHICS_AUDIO_II_ARTISTIC_POLISH_SOURCE_ONLY_20261213.zip'
with out.open('wb') as fp:
    for f in files:fp.write(f.read_bytes())
assert out.stat().st_size==657037
sha=hashlib.sha256(out.read_bytes()).hexdigest()
expected='7c34a672a5d6dcc00231d96526d13b995be2ed2a42988e9b4502f953bbfa195d'
assert sha==expected,(sha,expected)
with zipfile.ZipFile(out) as z:
    assert z.testzip() is None
    sums=z.read('SHA256SUMS.txt').decode('utf-8').splitlines()
    for line in sums:
        digest,path=line.split('  ',1)
        assert hashlib.sha256(z.read(path)).hexdigest()==digest,path
    assert len(sums)==29
print('SOURCE_ONLY_GITHUB_ZIP_REASSEMBLY_PASS:',out.stat().st_size,'bytes',sha,'29/29 entries')
