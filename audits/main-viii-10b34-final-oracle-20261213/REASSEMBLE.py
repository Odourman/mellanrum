from pathlib import Path
import hashlib, zipfile
p=Path(__file__).resolve().parent
parts=[p/f'oracle.zip.part{i:02}' for i in range(1,5)]
data=b''.join(x.read_bytes() for x in parts)
assert len(data)==884725
assert hashlib.sha256(data).hexdigest()=='58d98ef91393e4475c6efafb329de735ef40afbdcec37852fd2eeffe79ac8002'
out=p/'MELLANRUM_PUSSEL_LOGIK_MAIN_VIII_10B34_FINAL_ORACLE_2026-12-13.zip'
out.write_bytes(data)
with zipfile.ZipFile(out) as z:
 assert z.testzip() is None
 for line in z.read('MANIFEST.sha256').decode().splitlines():
  h,n=line.split(maxsplit=1);assert hashlib.sha256(z.read(n)).hexdigest()==h,n
print(out,'SHA256/CRC/46 manifest PASS')
