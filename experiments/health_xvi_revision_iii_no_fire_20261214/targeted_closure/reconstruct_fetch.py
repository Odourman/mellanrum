#!/usr/bin/env python3
"""Read only existing raw records. Exact B1 and 6C fetch prefixes, no flag-zero inference."""
import gzip, json, sys, pathlib
import numpy as np
root=pathlib.Path(sys.argv[1]); domains=json.load(open(sys.argv[2])); output=pathlib.Path(sys.argv[3])
sites=domains['indirect_sites']; ids=np.array([int(s['physical'],16) for s in sites]); index=np.full(16384,-1,np.int16); index[ids]=np.arange(len(ids))
opc=np.array([int(s['opcode'][:2],16) for s in sites]); arg=np.array([int.from_bytes(bytes.fromhex(s['opcode'])[1:],'little') for s in sites]); n=len(sites)
assert set(opc)=={0xb1,0x6c}
assert all(int(s['cpu_pc'],16) not in s['allowed_addresses'] for s in sites)
dt=np.dtype([('cy','<u8'),('pc','<u2'),('addr','<u2'),('val','u1'),('flag','u1'),('kind','u1'),('before','u1'),('after','u1'),('sp','u1'),('x','u1'),('y','u1'),('sl','<i2'),('cl','<i2'),('seq','<u4')]); assert dt.itemsize==28
def key(a):return ((a['before'].astype('u2')&3)<<12)|(a['pc']&4095)
counts=np.zeros(n,np.int64); candidates=counts.copy(); pairs=counts.copy(); bad=counts.copy(); first=[]; total=0; carry=np.empty(0,dt)
with gzip.open(root/'campaign/bus.gz','rb') as f:
 while True:
  buf=f.read(28*500000)
  if not buf:break
  a=np.concatenate((carry,np.frombuffer(buf,dt))); total+=len(buf)//28
  # Each start once, keep four trailing rows for next chunk.
  N=len(a)-4
  if N<=0:carry=a;continue
  t=a[:N]; ix=index[key(t)]; j=np.flatnonzero((ix>=0)&(t['kind']==0)&(t['addr']==t['pc']))
  si=ix[j]; candidates+=np.bincount(si,minlength=n)
  # Exact sequential code byte(s), then consecutive pointer bytes. Dummy at PC cannot satisfy.
  m=(t['val'][j]==opc[si]); isjmp=opc[si]==0x6c
  for k in range(1,5):
   need=(k<=3)|isjmp
   u=a[j+k]; good=(u['seq']==t['seq'][j]+k)&(u['pc']==t['pc'][j])&(u['kind']==0)&(u['before']==t['before'][j])
   want=np.where(k==1,t['pc'][j]+1,np.where(isjmp,np.where(k==2,t['pc'][j]+2,arg[si]+k-3),arg[si]+k-2))
   good&=(u['addr']==want)
   if k==1:good&=(u['val']==(arg[si]&255))
   if k==2:good&=(~isjmp)|(u['val']==(arg[si]>>8))
   m&=(~need)|good
  counts+=np.bincount(si[m],minlength=n);bad+=np.bincount(si[~m],minlength=n)
  # Independently enumerate actual consecutive pointer pairs (not dependent on fetch candidates).
  q=a[1:N+1]; ss=np.maximum(ix,0); mask=(ix>=0)&(t['kind']==0)&(q['kind']==0)&(t['addr']==arg[ss])&(q['addr']==arg[ss]+1)&(q['seq']==t['seq']+1)&(key(t)==key(q));pairs+=np.bincount(ix[mask],minlength=n)
  carry=a[N:]
# terminal four records cannot silently contain an indirect prefix or pointer pair
assert not np.any(index[key(carry)]>=0), 'tail requires explicit handling'
rows=[dict(physical=s['physical'],opcode=s['opcode'],fetch_address_candidates=int(candidates[i]),exact_prefixes=int(counts[i]),pointer_pairs=int(pairs[i]),unmatched=int(bad[i]),equal=bool(counts[i]==pairs[i] and counts[i]>0 and bad[i]==0)) for i,s in enumerate(sites)]
result={'scope':'Offline exact instruction prefix reconstruction; not explicit IR-boundary instrumentation. Only the 69 sites; no global dummy count inferred from flags.','records':total,'rows':rows,'total_prefixes':int(counts.sum()),'total_pairs':int(pairs.sum()),'all_69_equal':all(r['equal'] for r in rows)}
output.write_text(json.dumps(result,indent=2));print(json.dumps({k:v for k,v in result.items() if k!='rows'}),flush=True);assert result['all_69_equal']
