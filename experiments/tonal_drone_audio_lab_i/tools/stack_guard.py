from pathlib import Path
import json,subprocess,hashlib,re,collections,csv
R=Path(__file__).parent; O=R/'B/stack_guard';O.mkdir(exist_ok=True);rom=R/'B/build1/MELLANRUM_16K_NTSC_F6.bin';ev=json.loads((R/'old/FRI12/main/controller_frame_events.json').read_text());base=['VERSION','CARTRIDGE HASH','CARTRIDGE MAPPER','PERIPHERAL LEFT STICK','PANEL SET P0AM']
def run(cmd,name):
 (O/(name+'.commands.txt')).write_text('\n'.join(cmd)+'\n')
 with (O/(name+'.log')).open('w') as f:return subprocess.run([str(R/'TOOLS/bin/gopher2600'),'HEADLESS',str(rom)],input='\n'.join(cmd)+'\n',text=True,stdout=f,stderr=subprocess.STDOUT,cwd=O).returncode
assert run(base+['BREAK SP 0xf9','BREAK FR 3','ONHALT CPU,TV','RUN','QUIT'],'positive')==0
assert 'break on SP->0xf9' in (O/'positive.log').read_text()
cmd=base+['BREAK SP 0xf6','BREAK SP 0xf5','ONHALT CPU,TV','BREAK FR 1','RUN','BREAK DROP FR 1','WATCH WRITE 0x00f6','WATCH WRITE 0x00f7'];cur=set();names={'Fire':'FIRE','Left':'LEFT','Right':'RIGHT','Up':'UP','Down':'DOWN'};ends=[]
# Split at expected winning callback+1 as additional independent Gopher state observation points.
rows=list(csv.DictReader(open(R/'B/main/frames.csv')));wins={int(x['f'])+1:int(x['room']) for i,x in enumerate(rows) if x['mode']=='2' and (i==0 or rows[i-1]['mode']!='2')};expected={}
for e in ev['events']:
 if e['end']<=1:continue
 now=set(e['buttons'])&names.keys()
 for b in sorted(cur-now):cmd.append('STICK LEFT NO'+names[b])
 for b in sorted(now-cur):cmd.append('STICK LEFT '+names[b])
 cur=now
 for end in sorted(set([e['end']]+[x for x in wins if e['start']<x<=e['end']])):
  cmd.extend([f'BREAK FR {end}','RUN',f'BREAK DROP FR {end}']);ends.append(end)
  if end in wins:cmd+=['PEEK 0x00b8 0x00b9'];expected[end]=wins[end]
cmd+=['PEEK 0x00b8 0x00b9 0x00f6 0x00f7','QUIT'];ret=run(cmd,'main');s=(O/'main.log').read_text(errors='replace');frames=[int(x) for x in re.findall(r'break on FRAMENUM->(?:0x)?(\d+)',s)];alerts=[l for l in s.splitlines() if 'break on SP->' in l or 'watch' in l.lower() and ('0x00f6' in l.lower() or '0x00f7' in l.lower())];vals=re.findall(r'0x00b8 \(RAM\) = 0x([0-9a-f]+)\s+0x00b9 \(RAM\) = 0x([0-9a-f]+)',s);z=dict(sha=hashlib.sha256(rom.read_bytes()).hexdigest(),returncode=ret,expected_ends=ends,breaks=frames,exact_stops=ends==frames,alerts=alerts,expected_wins=expected,observed_mode_room=[[int(x,16),int(y,16)] for x,y in vals],last_lines=s.splitlines()[-20:]);(O/'result.json').write_text(json.dumps(z,indent=2));print('complete',ret,len(ends),len(frames),alerts[:8],z['observed_mode_room'],flush=True)
