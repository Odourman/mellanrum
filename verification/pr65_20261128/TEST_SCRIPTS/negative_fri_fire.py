from pathlib import Path
import subprocess, re, json,hashlib
R=Path('/mnt/data/PR65_INDEPENDENT');dev=R/'developer_original';p=dev/'TOOLS/lab/profiles/fri3_12000.mask';original=[int(x,16) for x in p.read_text().splitlines()[:85]];negative=original.copy();negative[33]=negative[34]=0
results={}
for variant,masks in [('original',original),('without_fire_33_34',negative)]:
 for version,rom in [('PR62',dev/'REFERENCE/FP2B/build/MELLANRUM_16K_NTSC_F6.bin'),('PR65',R/'newbuild/clean1/MELLANRUM_16K_NTSC_F6.bin')]:
  o=R/'newtests'/('fri_negative_oracle_'+variant+'_'+version);o.mkdir(parents=True,exist_ok=True)
  cmd=['CARTRIDGE HASH','PERIPHERAL LEFT STICK','PANEL SET P0PRO']+[f'TRACE STRICT 0x{x:02x}' for x in range(0x15,0x1b)]+['ONTRACE TV,CPU','ONTRACE ON']
  fire=False
  for i,mask in enumerate(masks):
   b=bool(mask&1)
   if b!=fire:cmd.append('STICK LEFT FIRE' if b else 'STICK LEFT NOFIRE');fire=b
   cmd.append('STEP FRAME')
  cmd+=['ONTRACE OFF','QUIT'];(o/'commands.txt').write_text('\n'.join(cmd)+'\n')
  with (o/'stdout.log').open('w') as f:r=subprocess.run([str(dev/'TOOLS/bin/gopher2600'),'HEADLESS',str(rom)],input='\n'.join(cmd)+'\n',text=True,stdout=f,stderr=subprocess.STDOUT,cwd=str(o),timeout=40)
  log=(o/'stdout.log').read_text(errors='replace');last=None;ev=[]
  for line in log.splitlines():
   a=re.search(r'FR=(\d+) SL=(\d+) CL=([-\d]+)',line)
   if a:last=list(map(int,a.groups()))
   b=re.search(r'write 0x([0-9a-f]{2}) to 0x00(1[5-9a]) \(([^)]+)\)',line)
   if b and last:ev.append(dict(fr=last[0],sl=last[1],cl=last[2],v=b.group(1),reg=b.group(3)))
  results[variant,version]=ev;(o/'events.json').write_text(json.dumps(ev,indent=2))
  print(variant,version,'exit',r.returncode,'events',len(ev),'log_sha',hashlib.sha256((o/'stdout.log').read_bytes()).hexdigest(),flush=True)
for variant in ('original','without_fire_33_34'):
 a=results[(variant,'PR62')];b=results[(variant,'PR65')];diffs=[(i,x,y) for i,(x,y) in enumerate(zip(a,b)) if x!=y];print('DIFF',variant,len(diffs),'first',diffs[:10])
(R/'newtests'/'negative_fire_diff_summary.json').write_text(json.dumps({v: {'event_count_PR62':len(results[(v,'PR62')]),'event_count_PR65':len(results[(v,'PR65')]),'diff_event_count':sum(x!=y for x,y in zip(results[(v,'PR62')],results[(v,'PR65')]))} for v in ('original','without_fire_33_34')},indent=2))