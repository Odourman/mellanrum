from gopher_harness import *
import sys
O=json.loads((R.parent/'oracle/results/oracle_states.json').read_text());out=[]
for i in map(int,sys.argv[1:]):
 m=M[i];mid=m['id'];cases=[(r['state'],e) for r in O[mid] for e in r['edges'] if e.get('shield') or e.get('uncover')];
 if not cases:continue
 # State injection at a known frame boundary; disable already-fired intrusion latch only for this isolated shield/uncover test.
 cmd=['STEP FRAME']*4+['TRACE STRICT $00','ONTRACE TV']
 for s,e in cases:
  d={0xa6:0,0x85:i,0x84:i,0x80:s[0],0x81:s[1],0x82:s[2],0x83:m['stone'],0x97:s[0],0x98:s[1],0x99:s[2],0x93:i*6,0x87:0,0xb1:1,0x8b:240,0x88:0,0x89:0,0xab:0,0xac:0,0xad:0,0xae:1,0xaf:0,0xb0:0,0x8a:0,**{x:0xa5 for x in range(0xf6,0xfc)}};di={'E':'RIGHT','S':'DOWN','W':'LEFT','N':'UP'}[e['direction']];cmd+=['STICK LEFT '+k for k in ('NOLEFT','NORIGHT','NOUP','NODOWN','NOFIRE')]+poke(d)+['STEP FRAME']*2+['RAM','STICK LEFT '+di,'STEP FRAME','RAM','STICK LEFT NO'+di]+['STEP FRAME']*(e['safe_settle_frames'] or 1)+['RAM','TV FRAME','CPU','RIOT TIMER']
 z=go(cmd,'shield_uncover_'+mid);rr=re.findall(r'^000000[0-7][0]  (.*?)  \|',z,re.M);assert len(rr)==len(cases)*3*8,(len(rr),len(cases));ram=[bytes.fromhex(' '.join(rr[j:j+8])) for j in range(0,len(rr),8)];ra=list(map(int,re.findall(r'total: (\d+)',z)));assert len(ra)==len(cases)
 ev=[(int(f),int(y),int(v,16)) for f,y,x,v,r in re.findall(r'FR=(\d+) SL=(\d+) CL=([-\d]+)\nwrite 0x([\da-f]+) to 0x[\da-f]+ \((\w+)\)',z) if r=='VSYNC' and int(v,16)==0];raster=collections.Counter(y+1 for f,y,v in ev);assert set(raster)=={262},(mid,raster)
 for j,(s,e) in enumerate(cases):
  a,b,c=ram[j*3:j*3+3];expect=e['to'] if e['kind']=='safe' else s;passed=list(a[:3])==s and list(c[:3])==expect and list(c[23:26])==expect and c[8]==0 and bool(c[7])==bool(e['win']) and c[0x2b]==0 and c[0x76:0x7c]==bytes([0xa5]*6) and ra[j]==262;rec={'room':mid,'state':s,'direction':e['direction'],'shield':e.get('shield',False),'uncover':e.get('uncover',False),'kind':e['kind'],'expected':expect,'actual':list(c[:3]),'settle_frames':e['safe_settle_frames'],'win':bool(c[7]),'pass':passed,'endpoint_raster':ra[j]};out.append(rec)
 print(mid,len(cases),sum(x['pass'] for x in out if x['room']==mid),dict(raster),flush=True);(R/f'shield_uncover_results_{sys.argv[1]}.json').write_text(json.dumps(out,indent=2));(R/f'shield_uncover_raster_{mid}.json').write_text(json.dumps(dict(raster)))
