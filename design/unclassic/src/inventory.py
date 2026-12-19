"""Static DASM listing inventory for frozen Rebalance II (not an assembler)."""
import re,sys,pathlib,collections,json,hashlib
lst=pathlib.Path(sys.argv[1]); rom=pathlib.Path(sys.argv[2]).read_bytes()
assert len(rom)==16384 and hashlib.sha256(rom).hexdigest()=='d9f851101a209e43ee71cb5c898920d5eca860219b013eed75a95f787077c925'
file=None; allrows=[]
f=re.compile(r'^------- FILE (\S+)'); l=re.compile(r'^\s*\d+\s+([0-9a-f]{4})(.*)$')
for line in lst.read_text().splitlines():
 if m:=f.match(line):file=m[1];continue
 if m:=l.match(line):allrows.append((int(m[1],16),file,m[2]))
owners={};bad=[]
allrows.append((0x4000,None,''))
for i,(a,filename,tail) in enumerate(allrows[:-1]):
 if a>=0x4000:continue
 blob=tail.split('\t')
 if len(blob)<4 or blob[:2]!=['','']:continue
 tokens=blob[2].strip()
 q=re.match(r'((?:[0-9a-f]{2} )*[0-9a-f]{2})(\*)?(?:[A-Za-z_][A-Za-z0-9_ ]*)?',tokens)
 if not q:continue
 raw=bytes.fromhex(q[1])
 suffix=' '.join(blob[3:]).strip()
 if '=' in suffix:continue
 if re.match(r'^align\b',suffix):
  start=a
  while start>0 and start//4096==a//4096 and start-1 not in owners and not rom[start-1]:start-=1
  for z in range(start,a):owners[z]='explicit_padding',filename
  continue
 if not rom[a:a+len(raw)]==raw:
  bad.append([hex(a),filename,tokens,rom[a:a+len(raw)].hex()]);continue
 n=allrows[i+1][0]-a if q[2] else len(raw)
 if not 0<n<=4096:raise ValueError((n,hex(a),tail))
 suffix=' '.join(blob[3:]).strip()
 if '=' in suffix:continue
 tag='explicit_padding' if re.match(r'^(?:align|ds(?:\.\w+)?)\b',suffix) else ('fri_file' if filename.startswith('fri_') else 'other')
 for z in range(a,a+n):
  if z in owners: raise ValueError(('overlap',hex(z),filename,owners[z]))
  owners[z]=tag,filename
assert not bad,bad[:10]
def ranges(positions):
 for a in range(4096):
  if a in positions and (a==0 or a-1 not in positions):
   b=a+1
   while b in positions:b+=1
   yield [f'${a+0xf000:04X}',f'${b-1+0xf000:04X}',b-a]
res=[]
for j in range(4):
 rm={x&4095 for x,(tag,_) in owners.items() if x>>12==j and tag=='fri_file'}
 holes={x for x in range(4096) if j*4096+x not in owners}
 pads={x&4095 for x,(tag,_) in owners.items() if x>>12==j and tag=='explicit_padding'}
 rr=list(ranges(rm));ho=list(ranges(holes))
 res.append(dict(bank=j,listing_bytes=4096-len(holes),explicit_padding=len(pads),unattributed=len(holes),nonzero_unattributed=sum(rom[j*4096+x]!=0 for x in holes),fri_includes=len(rm),fri_ranges=rr,unattributed_ranges=ho))
print(json.dumps(res,indent=2))
