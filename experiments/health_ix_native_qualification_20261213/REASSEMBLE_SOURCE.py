from pathlib import Path
import hashlib, zipfile
root=Path(__file__).resolve().parent
parts=sorted((root/'source_chunks').glob('*.part'))
assert len(parts)==7
data=b''.join(p.read_bytes() for p in parts)
assert len(data)==1773087
assert hashlib.sha256(data).hexdigest()=='a096ac8966ac4a52f70cc66af0ee4f019de39e023b0ae5e0bab7975dd8636a2f'
out=root/'MELLANRUM_HEALTH_IX_SOURCE.zip'
out.write_bytes(data)
with zipfile.ZipFile(out) as z:
    assert z.testzip() is None
    lines=z.read('MANIFEST.sha256').decode().splitlines()
    assert len(lines)==246
    for line in lines:
        h,n=line.split('  ',1)
        assert hashlib.sha256(z.read(n)).hexdigest()==h,n
print('SOURCE_SHA256_CRC_MANIFEST_PASS',out)
