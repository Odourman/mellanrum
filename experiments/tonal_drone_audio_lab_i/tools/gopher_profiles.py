from pathlib import Path
import subprocess,json,hashlib,re,collections,sys,csv
R=Path(__file__).parent;v,profile=sys.argv[1:3];O=R/v/('gopher_'+profile);O.mkdir(exist_ok=True);rom=R/v/'build1/MELLANRUM_16K_NTSC_F6.bin';ev=json.loads((R/'old/FRI12/main/controller_frame_events.json').read_text());
cmd=['VERSION','CARTRIDGE HASH','CARTRIDGE MAPPER','PERIPHERAL LEFT STICK','PANEL SET '+('P0PRO' if profile.startswith('fri') else 'P0AM')]+[f'TRACE STRICT 0x{x:04x}' for x in [0xfff6,0xfff7,0xfff8,0xfff9,0x15,0x16,0x17,0x18,0x19,0x1a,0x296]]+[f'TRACE 0x{x:04x}' for x in range(0xf6,0xf8)]+['ONTRACE CPU,TV']
buttons={'Fire':'FIRE','Left':'LEFT','Right':'RIGHT','Up':'UP','Down':'DOWN'};cur=set();n=0
if profile=='main': events=ev['events']
elif profile=='title':events=[{'start':0,'end':800,'buttons':[]}]
elif profile.startswith('fri'):
 rows=list(csv.DictReader(open(R/'ref'/profile/'frames.csv')));events=[{'start':i,'end':i+1,'buttons':r['input'].split('+') if r['input'] else []} for i,r in enumerate(rows)]
else: raise Exception(profile)
for e in events:
 now=set(e['buttons'])&buttons.keys()
 for b in sorted(cur-now):cmd.append('STICK LEFT NO'+buttons[b])
 for b in sorted(now-cur):cmd.append('STICK LEFT '+buttons[b])
 cur=now
 for _ in range(e['start'],e['end']):cmd+=['STEP FRAME','TV FRAME'];n+=1
cmd+=['PEEK 0x00b8 0x00b9','QUIT'];(O/'commands.txt').write_text('\n'.join(cmd)+'\n')
with (O/'stdout.log').open('w') as f: p=subprocess.run([str(R/'TOOLS/bin/gopher2600'),'HEADLESS',str(rom)],input='\n'.join(cmd)+'\n',text=True,stdout=f,stderr=subprocess.STDOUT,cwd=O)
(O/'exit.json').write_text(json.dumps(dict(returncode=p.returncode,requested=n,sha=hashlib.sha256(rom.read_bytes()).hexdigest())))
s=(O/'stdout.log').read_text(errors='replace');rb=rom.read_bytes();bank=3;fr=pc=sp=x=sl=cl=None;sc=collections.Counter();hot=[];bad=[];timer=[];reserve=[];audio=[];stack_samples=collections.Counter()
for l in s.splitlines():
 m=re.search(r'PC=([0-9a-f]+).* X=([0-9a-f]+).* SP=([0-9a-f]+)',l)
 if m:pc,x,sp=map(lambda x:int(x,16),m.groups());stack_samples[sp]+=1;continue
 m=re.search(r'FR=(\d+) SL=(\d+) CL=(-?\d+)',l)
 if m:fr,sl,cl=map(int,m.groups());continue
 m=re.search(r'(read|write) 0x([0-9a-f]{2}) (?:to|from) 0x([0-9a-f]{4})',l)
 if not m:continue
 op,val,ad=m.groups();ad=int(ad,16);val=int(val,16)
 if 'Cartridge' in l and 0xfff6<=ad<=0xfff9 and pc is not None:
  to=ad-0xfff6;pc0=pc-3;code=rb[bank*4096+(pc0&0xfff):bank*4096+(pc0&0xfff)+3];legal=len(code)==3 and code[0] in (0xad,0xbd) and (int.from_bytes(code[1:3],'little')+(x if code[0]==0xbd else 0))==ad and op=='read';row=[fr,sl,cl,bank,to,hex(pc0),code.hex(),sp,x,legal];hot.append(row);sc[(bank,to,hex(pc0),code.hex())]+=1
  if not legal:bad.append(row)
  bank=to
 if op=='write' and ad in range(0x15,0x1b):audio.append([fr,sl,cl,bank,hex(pc-2),hex(ad),val]);
 if op=='write' and ad==0x296:timer.append([fr,sl,cl,bank,hex(pc-3),val])
 if ad&0xff in (0xf6,0xf7) and '(RAM)' in l:reserve.append([fr,sl,cl,bank,hex(pc),op,hex(ad),val])
counts=collections.Counter(map(int,re.findall(r'total: (\d+)',s)))
result={'sha':hashlib.sha256(rb).hexdigest(),'raster':dict(counts),'bank_switches':len(hot),'bank_paths':[{'from':b,'to':t,'pc':p,'opcode':c,'count':n} for (b,t,p,c),n in sorted(sc.items())],'illegal':bad,'end_bank':bank,'min_sampled_sp':hex(min(stack_samples)) if stack_samples else None,'reserve_accesses':reserve,'timer_writes':len(timer),'audio_writes':len(audio),'trace_scope':'Gopher TRACE events, not every instruction'}
for name,head,rows in [('bank_transitions',['frame','scanline','color_clock','bank_from','bank_to','pc','opcode','sp','x','legal'],hot),('timer_writes',['frame','scanline','color_clock','bank','pc','value'],timer),('audio_writes',['frame','scanline','color_clock','bank','pc','addr','value'],audio)]:
 with (O/(name+'.csv')).open('w') as f:w=csv.writer(f);w.writerow(head);w.writerows(rows)
(O/'audit.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
