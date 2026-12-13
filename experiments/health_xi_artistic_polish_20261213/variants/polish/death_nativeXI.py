from gopher_harness import *
import sys
O=json.loads((R.parent/'oracle/results/witnesses.json').read_text());case=next(e for e in O['fatal'] if e['room']=='01');m=M[0];s=case['state'];di=dict(E='RIGHT',S='DOWN',W='LEFT',N='UP')[case['direction']];f=case['contact_frame']
# Actual accepted direction and fatal contact after diagnostic room-state setup.
d={0xa6:0,0x85:0,0x84:0,0x80:s[0],0x81:s[1],0x82:s[2],0x83:m['stone'],0x97:s[0],0x98:s[1],0x99:s[2],0x93:0,0x87:0,0xb1:1,0x8b:240,0x88:0,0x89:0,0xab:0,0xac:0,0xad:0,0xae:1,0xaf:0,0xb0:0,0x8a:0,0xb7:0,**{x:0xa5 for x in range(0xf6,0xfc)}}
cmd=['STEP FRAME']*4+poke(d)+['STEP FRAME']*2+['TRACE STRICT $00','ONTRACE TV',f'STICK LEFT {di}','STEP FRAME',f'STICK LEFT NO{di}']+['STEP FRAME']*(f-1)
for i in range(38):
 cmd += [f'BREAK PC ${S["BlankWait"]:04x} & BANK 3','RUN','RAM','CPU','RIOT TIMER','CLEAR BREAKS','STEP FRAME','TV FRAME']
z=go(cmd,'death_nativeXI');rr=re.findall(r'^000000[0-7][0]  (.*?)  \|',z,re.M);assert len(rr)==38*8,(len(rr),z[-3000:]);ram=[bytes.fromhex(' '.join(rr[j:j+8])) for j in range(0,len(rr),8)];ra=list(map(int,re.findall(r'total: (\d+)',z)));assert len(ra)==38,ra
rom=(R/'r3.bin').read_bytes();results=[];expected_count={};
for j,a in enumerate(ram):
 t=a[0x2b];y=a[0x20];hi=a[0x1c];p=a[0x44:0x4a];expected='OwlMask' if t>=29 or t==0 else 'DeathFragment' if t>=24 else 'DeathFragmentThin' if t>=20 else 'DeathFragmentVanish' if t>=17 else 'OwlMask';addr=S[expected];expected_count[t]=expected;mask=rom[0x3000+addr-0xf000:0x3000+addr-0xf000+30];
 # Reproduce all actual pointer lookups across 6 cell bands of 30 visible rows.
 actual=[];expect=[]
 for band in range(6):
  for yy in range(29,-1,-1):
   off=0x3000+((hi<<8)+p[band]+yy)-0xf000
   actual.append(rom[off]);
   # screen row index uses 32-line bands; byte at yy + mask_base + y_within_cell
   # This is exact algebra of bottom-up pointer assignment; expected independent direct indexing.
   idx=yy+y-band*32
   expect.append(mask[idx] if 0<=idx<30 and y<192 else 0)
 rec={'sample':j,'timer':t,'y':y,'high':hi,'rows':list(p),'expected':expected,'bits':sum(x.bit_count() for x in actual),'mask_match':actual==expect,'high_match':hi==addr>>8,'guard':a[0x76:0x7c]==bytes([0xa5]*6),'raster':ra[j]};results.append(rec)
print(json.dumps(results,indent=2));(R/'death_nativeXI.json').write_text(json.dumps({'rom_sha256':hashlib.sha256(rom).hexdigest(),'case':case,'samples':results,'raster_samples':dict(collections.Counter(int(y)+1 for f,y,x,v,n in re.findall(r'FR=(\d+) SL=(\d+) CL=([-\d]+)\nwrite 0x([\da-f]+) to 0x[\da-f]+ \((\w+)\)',z) if n=='VSYNC' and int(v,16)==0))},indent=2))
