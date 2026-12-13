from pathlib import Path
import hashlib,zipfile,struct,json,re,subprocess
R=Path(__file__).parent;sha=lambda b:hashlib.sha256(b).hexdigest();git=lambda b:hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest();B=(R/'testsrc/r3.bin').read_bytes();H='82d793896fa7afd86d61ea72fbdd6e36a0af8c2706afb193b0628b28394c0fbe';assert len(B)==16384 and sha(B)==H
expected=dict(zip('bank3.inc liberation.inc logic.inc main.asm music_original.inc password_ui.inc prep.inc rupture.inc sprites_g.inc terrain_g.inc text_data_g.inc text_g.inc'.split(),'df146b6851163069e96e986794ef3a9b432901f0 480614e590e006f8c35bcb0ab2f2f61d522d56c7 f56b87a1cc66a06d3952fbadfb885eb5b454658b 96b2f9998dea84429d51c5c37621f94a013d7100 3c8acdbfcfffa9a0f0b1cd09f1448931be9d79a9 5a6603f3f4874a654684b3b1823693501c6ca14a 2cc016cc86fa9b2d3cf289af4e8be0383c4e034d 6285912187dd20e7a7cbcd96246981ad45c65e86 8ee316de26ce5c16cb0bca7b8a2eaa9cef1cd299 53c8f64622089ff140751b98e8b5ac0eafd15cb5 f948c6559dac26f278e134491dcdc9b6bcd36d60 6bbc7207eabf8d8fe209536e21725563cf564d8f'.split()));ref=dict(zip('art_g.json audio_expected.json event_audio_expected.json locked_maps.json motion_profiles.json music_b.inc password_table.json pulse_profiles.json width_profiles.json'.split(),'496b49e57e23bcf92c13afc3c980e3915a1c4c18 6318175cf31470096719c2e6590f7967fe04b6f7 b919a4a4bebded06ad2dcae21944e0f122773243 4fa02907432c874ae8550fa29bcc700ce4c52889 46c3efa2e823fd6f89aa1592abfef2a2b2a21770 17e483b8584ec20d3ea5487ec6fe3fe8dcf91940 6fd78d80b86a6ef0e534bc45e7117958c8b74ba0 69b7aa00dee73f46c7ac7faea742be604cda7a23 918f7cad6683dd340cc2ff02f9d548e6aecf7128'.split()));blobs={}
for d,files in [('src',expected),('reference',ref)]:
 for n,h in files.items():
  p=R/'source/rom'/d/n;b=p.read_bytes();assert git(b)==h;blobs[str(p.relative_to(R))]=dict(git=h,sha256=sha(b),size=len(b))
assert git(B)=='d6f5b554e4a181f9ddef8cb12cd65e621d1e7224';assert (R/'build1/MELLANRUM_NTSC_F6.bin').read_bytes()==(R/'build2/MELLANRUM_NTSC_F6.bin').read_bytes()==B
zpath=Path('/mnt/data/pr82-ci.zip');assert sha(zpath.read_bytes())=='423655c26b3a8779bea8982e65cd12b5c752bd1f1cc250fe94a8ac66363f1750'
with zipfile.ZipFile(zpath) as z:
 assert z.testzip() is None
 for d in ('native1','native2'):
  assert z.read(d+'/MELLANRUM_NTSC_F6.bin')==B
  for l in z.read(d+'/SHA256SUMS.txt').decode().splitlines():
   h,n=l.split(None,1);assert sha(z.read(d+'/'+n.strip()))==h
 # also require exact source-commit and source Git tree identities.
 assert z.read('source_commit.txt').decode().strip()=='601669c55f2293cfe6a2f33aba7720d787d0897b'
 for l in z.read('source_git_blobs.txt').decode().splitlines():
  pre,n=l.split('\t');h=pre.split()[1];assert git((R/'source'/n).read_bytes())==h
banks=[]
for i in range(4):
 b=B[i*4096:(i+1)*4096];vectors=struct.unpack('<HH',b[-4:]);assert vectors==(0xffe0,0xffe0);assert b[0xfe0:0xfe6]==bytes.fromhex('2cf9ff4c00f0');banks.append(dict(bank=i,sha256=sha(b),size=len(b),reset_irq=[hex(x) for x in vectors],gateway=b[0xfe0:0xfe6].hex(),nonFF=sum(x!=255 for x in b)))
# Independent exhaustive pointer-window oracle: choose expected byte by row coordinate, not by declared blank table.
S={k:int(v,16) for k,v in re.findall(r'^(\w+)\s+([0-9a-f]{4})\s',(R/'build1/MELLANRUM.sym').read_text(),re.M)};results={};total=0
for n in ['OwlMask','OwlMask1','OwlMask2','DeathFragment','DeathFragmentThin','DeathFragmentVanish','ShadeE','ShadeS','ShadeW','ShadeN','ShadeE1','ShadeS1','ShadeW1','ShadeN1']:
 a=S[n];page=a&0xff00;base=a&255;mask=B[0x3000+(a&4095):0x3000+(a&4095)+30];count=0
 for y in range(256):
  for band in range(6):
   # Source FillRowPointers uses a blank window except in containing and spill cell.
   offset=base-32
   if y<192 and band==y//32:offset=base+y%32
   elif y<192 and y%32 and band==y//32+1:offset=base+y%32-32
   for row in range(30):
    relative=row+y-band*32;expected_byte=mask[relative] if y<192 and 0<=relative<30 else 0
    assert 0<=offset+row<=255 and B[0x3000+((page+offset+row)&4095)]==expected_byte,(n,y,band,row)
    count+=1
 results[n]=dict(reads=count,mask_bits=sum(v.bit_count() for v in mask),address=hex(a));total+=count
assert total==645120
report={'ROM_SHA256':H,'git_blob':git(B),'source_commit':'2a4807612b193496eb534669199ce20634f63d70','fresh_local_builds':2,'CI_direct_sha256':sha(zpath.read_bytes()),'CI_exact_binaries':2,'source_blobs':blobs,'banks':banks,'pointer_reads':total,'mask_tables':results,'scope':'New byte/pointer calculation; not physical hardware proof'}
(R/'identity.json').write_text(json.dumps(report,indent=2));(R/'static/health_xi/delivery/static_audit_XI.json').write_text(json.dumps({'rom_sha256':H,'pointer_reads':total}));print('identity',len(blobs),'source blobs; four banks; pointer reads',total)
