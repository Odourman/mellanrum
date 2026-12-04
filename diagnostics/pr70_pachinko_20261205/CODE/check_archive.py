#!/usr/bin/env python3
"""Validate complete original PR70 Pachinko ZIP. Requires Python stdlib only."""
import sys,zipfile,hashlib,pathlib
p=pathlib.Path(sys.argv[1])
expect='4fd2155f9382d0bf327c318b8874b7b88eb83a2663653488d7252d0e72070ef4'
sha=hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
assert sha==expect,(sha,expect)
with zipfile.ZipFile(p) as z:
    assert z.testzip() is None
    lines=z.read('SHA256SUMS.txt').decode().splitlines()
    assert len(lines)==2240
    for line in lines:
        hashvalue,path=line.split('  ',1)
        assert hashlib.sha256(z.read(path)).hexdigest()==hashvalue,path
    for name,value in [('ROMS/PR70_SHA_b30f6802_NTSC_F6.bin','b30f68027f3b3c52686fd83526f1967ef6492a63b8aff7976d020f5e0b50bec7'),('ROMS/PR69_SHA_7f3d5b5b_NTSC_F6.bin','7f3d5b5b1f9a3dbe23ad8e144350204175f74b07b66286c6f7335e878ad82068')]:
        data=z.read(name)
        assert len(data)==16384 and hashlib.sha256(data).hexdigest()==value
print('PASS CRC, 2240/2240 payloads, exact two immutable ROMs')