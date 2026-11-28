from pathlib import Path
import subprocess,re,json,hashlib
r=Path('/mnt/data/PR65_INDEPENDENT');dev=r/'developer_original';base=dev/'TOOLS/lab/profiles/fri3_12000.mask';masks=[int(x,16) for x in base.read_text().splitlines()[:85]]
roms={'P62':dev/'REFERENCE/FP2B/build/MELLANRUM_16K_NTSC_F6.bin','P65':r/'newbuild/clean1/MELLANRUM_16K_NTSC_F6.bin','P64':dev/'REFERENCE/FLY/build/MELLANRUM_16K_NTSC_F6.bin'}
allEvents={}
for name,rom in roms.items():
 o=r/'newtests'/f'gopher_audio_start_{name}';o.mkdir(exist_ok=True);cmd=['VERSION','CARTRIDGE HASH','CARTRIDGE MAPPER','PERIPHERAL LEFT STICK','PANEL SET P0PRO']
 cmd += ['TRACE STRICT 0x15','TRACE STRICT 0x16','TRACE STRICT 0x17','TRACE STRICT 0x18','TRACE STRICT 0x19','TRACE STRICT 0x1a','ONTRACE TV,CPU','ONTRACE ON']
 cur=0
 for i,mask in enumerate(masks):
  f=(mask&1)
  if f!=cur:
   cmd.append('STICK LEFT FIRE' if f else 'STICK LEFT NOFIRE');cur=f
  cmd.append('STEP FRAME')
  if i in (33,34,43,65):cmd.append('TV FRAME')
 cmd += ['ONTRACE OFF','PEEK 0x00b8 0x00b9','QUIT'];(o/'commands.txt').write_text('\n'.join(cmd)+'\n')
 with (o/'stdout.log').open('w') as f:
  p=subprocess.run([str(dev/'TOOLS/bin/gopher2600'),'HEADLESS',str(rom)],input='\n'.join(cmd)+'\n',stdout=f,stderr=subprocess.STDOUT,text=True,timeout=35,cwd=str(o))
 log=(o/'stdout.log').read_text(errors='replace');ev=[];lastpos=lastpc=None
 for line in log.splitlines():
  m=re.search(r'FR=(\d+) SL=(\d+) CL=([-\d]+)',line)
  if m:lastpos=tuple(map(int,m.groups()))
  m=re.search(r'PC=([0-9a-f]{4})',line)
  if m:lastpc=m.group(1)
  m=re.search(r'write 0x([0-9a-f]{2}) to 0x00(1[5-9a]) \(([^)]+)\)',line)
  if m and lastpos:ev.append({'frame':lastpos[0],'scanline':lastpos[1],'clock_relative':lastpos[2],'reg':m.group(3),'addr':m.group(2),'val':m.group(1),'PC':lastpc})
 allEvents[name]=ev;(o/'events.json').write_text(json.dumps(ev,indent=2));print(name,'exit',p.returncode,'audio_writes',len(ev),'first',ev[:3])
for name in ('P65','P64'):
 aa=allEvents['P62'];bb=allEvents[name]
 print('Compare PR62 vs',name,'events',len(aa),len(bb));a=[(x['frame'],x['scanline'],x['clock_relative'],x['reg'],x['val'])for x in aa];b=[(x['frame'],x['scanline'],x['clock_relative'],x['reg'],x['val'])for x in bb];d=[i for i,(x,y) in enumerate(zip(a,b)) if x!=y];print(' mismatched',len(d),'first',[(i,a[i],b[i])for i in d[:10]])
(r/'newtests/gopher_audio_start_comparison.json').write_text(json.dumps({n:{'count':len(v),'events':v}for n,v in allEvents.items()},indent=2))