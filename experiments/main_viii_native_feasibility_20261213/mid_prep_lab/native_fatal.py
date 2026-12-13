from gopher_harness import *
W=json.loads((R.parent/'oracle/results/witnesses.json').read_text());chosen=[]
for d in 'ESWN':
 for k in ('passage','landing'):
  e=next((x for x in W['fatal'] if x['direction']==d and x['kind']==k),None)
  if e and e not in chosen:chosen.append(e)
for e in W['fatal']:
 if e['room']=='10B' and e['direction']=='N' and e['half_open_frame']!=e['contact_frame'] or e['would_win_if_no_rupture']:
  if e not in chosen:chosen.append(e)
results=[]
for i,m in enumerate(M):
 cc=[e for e in chosen if e['room']==m['id']];
 if not cc:continue
 cmd=['STEP FRAME']*4
 for e in cc:
  s=e['state'];d={0xa6:0,0x85:i,0x84:i,0x80:s[0],0x81:s[1],0x82:s[2],0x83:m['stone'],0x97:s[0],0x98:s[1],0x99:s[2],0x93:i*6,0x87:0,0xb1:1,0x8b:240,0x88:0,0x89:0,0xab:0,0xac:0,0xad:0,0xae:0,0x8a:0,**{x:0xa5 for x in range(0xf6,0xfc)}};dir={'E':'RIGHT','S':'DOWN','W':'LEFT','N':'UP'}[e['direction']];cmd+=['STICK LEFT NOLEFT NORIGHT NOUP NODOWN NOFIRE']+poke(d)+['STEP FRAME']*2+['STICK LEFT '+dir,'STEP FRAME','RAM','TV FRAME','STICK LEFT NO'+dir]+['STEP FRAME']*(e['contact_frame']-1)+['RAM','STEP FRAME','RAM','TV FRAME']+['STEP FRAME']*35+['RAM','STEP FRAME','RAM','TV FRAME']
 z=go(cmd,'fatal_'+m['id']);rr=re.findall(r'^000000[0-7][0]  (.*?)  \|',z,re.M);assert len(rr)==len(cc)*5*8,(len(rr),len(cc));ram=[bytes.fromhex(' '.join(rr[j:j+8])) for j in range(0,len(rr),8)];ra=list(map(int,re.findall(r'total: (\d+)',z)));assert len(ra)==len(cc)*3
 for j,e in enumerate(cc):
  a,b,c,d,f=ram[j*5:j*5+5];ras=ra[j*3:j*3+3];passed=(a[0x2c]==e['contact_frame'] and b[0x2b]==0 and c[0x2b]==36 and c[1:3]==bytes(e['state'][1:]) and d[0x2b]==1 and f[0x2b]==0 and list(f[:3])==[m['owl'],m['hunter'],m['heading']] and f[0x76:0x7c]==bytes([0xa5]*6) and ras==[262]*3);rec={'room':m['id'],'state':e['state'],'direction':e['direction'],'contact_frame':e['contact_frame'],'raster':ras,'timers':[a[0x2c],b[0x2b],c[0x2b],d[0x2b],f[0x2b]],'reload':list(f[:3]),'pass':passed};results.append(rec);print(json.dumps(rec),flush=True)
 (R/'native_fatal_results.json').write_text(json.dumps(results,indent=2))
