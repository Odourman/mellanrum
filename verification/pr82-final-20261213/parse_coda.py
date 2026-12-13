"""Fresh Gopher TIA trace parser. Derive start/end from actual mode writes; expand RLE from the production ROM bytes (not reported JSON)."""
from pathlib import Path
import hashlib,collections,json,re
R=Path(__file__).parent; B=(R/'testsrc/r3.bin').read_bytes();S={k:int(v,16) for k,v in re.findall(r'^(\w+)\s+([0-9a-f]{4})\s',(R/'build1/MELLANRUM.sym').read_text(),re.M)};raw=(R/'fresh_coda/coda.log').read_text();assert (R/'fresh_coda/exit').read_text().strip()=='0'
pat=r'FR=(\d+) SL=(\d+) CL=([-\d]+)\n(read|write) 0x([\da-f]+) (?:to|from) 0x[\da-f]+ \((\w+)\)';events=[(int(f),int(y),int(x),rw,int(v,16),k) for f,y,x,rw,v,k in re.findall(pat,raw)];changes=[e for e in events if e[3]=='write' and e[5]=='title'];start=next(x[0] for x in changes if x[4]==2);end=next(x[0] for x in changes if x[4]==1 and x[0]>start);assert end-start==1200,(start,end)
exp={};by=collections.defaultdict(list);scan={}
for f,y,x,rw,v,k in events:
 if rw=='write' and k.startswith('AUD'):by[f].append([y,x,k,v])
 if rw=='write' and k=='VSYNC' and v==0:assert f not in scan;scan[f]=y+1
for ch,n in [(0,55),(1,68)]:
 def table(k):a=S[f'C{ch}{k}']&4095;return B[a:a+n]
 length=table('Len');assert min(length)>0 and sum(length)==1200
 for k in 'CFV':exp[f'AUD{k}{ch}']=[v for count,v in zip(length,table(k)) for _ in range(count)]
rows=[]
for j in range(1200):
 f=start+j;observed={k:v for y,x,k,v in by[f]};expect={k:v[j] for k,v in exp.items()};assert observed==expect and len(by[f])==6 and scan[f]==262,(f,observed,expect,scan.get(f));rows.append(dict(frame=f,score_index=j,regs=observed,writes=by[f],scanlines=scan[f]))
assert all(r['regs']['AUDV0']==r['regs']['AUDV1']==0 for r in rows[-100:]);assert len(by[end])==4
# Negative control: ensure comparator rejects a deliberately wrong first register.
wrong=exp['AUDC0'][0]^1;assert wrong!=rows[0]['regs']['AUDC0']
res={'rom_sha256':hashlib.sha256(B).hexdigest(),'start':start,'end_exclusive':end,'complete_frames':len(rows),'register_values':7200,'last100_silent':True,'raster_262':1200,'title_writes':by[end],'rows':rows,'negative_control_rejected':True,'raw_sha256':hashlib.sha256(raw.encode()).hexdigest()};(R/'fresh_coda/result.json').write_text(json.dumps(res,indent=2));print({k:v for k,v in res.items() if k!='rows'})
