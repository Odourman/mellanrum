#!/usr/bin/env python3
"""Issue #26: reproducible standard F6 4x4096 native DASM build, never copy PR23 4K.
Each bank is native assembled as a cartridge window $F000-$FFFF. Bank 0/2 use 3840 raw control bytes each; bank1 encodes 3840 logical
control bytes in 1504 bytes, with dictionary decoding in overscan.
Bank 3 contains real 15-room game, F6 shared return/reset trampolines.
Concatenate as 0,1,2,3 in canonical F6 order.
"""
from pathlib import Path
import argparse,subprocess,hashlib,json,sys,re
p=argparse.ArgumentParser();p.add_argument("--out",default="build/issue26");a=p.parse_args()
root=Path(__file__).resolve().parents[2];out=(root/a.out).resolve();out.mkdir(parents=True,exist_ok=True)
src=[root/f"rom/f6/bank{i}_score.asm" for i in range(3)]+[root/"rom/src/main.asm"]
paths=[]
for i,file in enumerate(src):
    b=out/f"bank{i}.bin";sym=out/f"bank{i}.sym";lst=out/f"bank{i}.lst"
    cmd=["dasm",str(file.relative_to(root)),"-f3","-o"+str(b),"-l"+str(lst),"-s"+str(sym)]
    subprocess.run(cmd,cwd=root,check=True)
    actual=b.read_bytes()
    if len(actual)!=4096:raise RuntimeError(f"BAD_BANK_SIZE_{i}={len(actual)}")
    paths.append(b)
raw=b"".join(x.read_bytes() for x in paths)
assert len(raw)==16384
# F6 vectors in bank3, all earlier banks must recover to FF9A.
for i in range(3):
    b=paths[i].read_bytes()
    assert b[4092:4094]==b"\x9a\xff",(i,b[-4:].hex())
    assert b[0xF90:0xF93]==b"\xbd\xf6\xff",f"bank{i}: trampoline does not mirror LDA $FFF6,X"
    assert b[0xF96:0xF99]==b"\xad\xf9\xff",f"bank{i}: return LDA $FFF9 missing"
assert raw[-4:-2]==b"\x00\xf0",raw[-4:].hex()
assert raw[0x3000+0xF90:0x3000+0xF93]==b"\xbd\xf6\xff"
# All addresses $FFF6-$FFF9 are real F6 bank-switch hotspots, including
# instruction fetches. The coda must finish before those addresses.
m=re.search(r"(?m)^CodaPaletteEnd\s+([0-9a-fA-F]{4})\b",(out/"bank3.sym").read_text())
assert m and int(m.group(1),16)<=0xFFF6,("F6_CODA_CODE_CROSSES_HOTSPOT",m.group(1) if m else "MISSING_SYMBOL")
product=out/"MELLANRUM_16K_NTSC_F6.bin";product.write_bytes(raw)
report={"mapper":"F6","size":len(raw),"banks":[{"bank":i,"offset":4096*i,"size":4096,"sha256":hashlib.sha256(x.read_bytes()).hexdigest(),"src":str(src[i].relative_to(root))}for i,x in enumerate(paths)],"rom_sha256":hashlib.sha256(raw).hexdigest(),"startup_bank":3,"cartridge_ram":0,"coprocessor":"NONE","music_architecture":"Tonal drone lab C; legacy palette data retained; previous score parity intentionally not claimed","bank1_codec":"4-byte dictionary, transposed 136x4+960 indices","music_frames_per_beat":50,"beats_per_phrase":64,"driver":"actual native DASM 6507"}
(out/"ROM_16K_BUILD.json").write_text(json.dumps(report,indent=2)+"\n")
(out/"SHA256SUMS").write_text(hashlib.sha256(raw).hexdigest()+"  MELLANRUM_16K_NTSC_F6.bin\n")
print(json.dumps(report,indent=2))
