from pathlib import Path
src=Path(__file__).with_name('test_native.py').read_text();exec(src[:src.index('worst=')]);exec(src[src.index('def fire'):src.index('# Execute each exact code')]);
checks=0
for m in M:
 s=[m['owl'],m['hunter'],m['heading']]
 for prev in range(0,256,16):
  for cur in range(0,256,16):
   c=setup(m,s);c.r[11]=prev;c.io[0x280]=cur;c.run()
   isfresh=cur in keys and (prev|cur)==0xf0
   j=O[m['id']]['edges'][O[m['id']]['states'].index(s)][keys.index(cur)] if isfresh else None
   expected=O[m['id']]['states'][j] if isfresh else s
   assert list(c.r[:3])==expected,(m['id'],prev,cur,s,expected,list(c.r[:3]));assert c.r[11]==cur;checks+=1
 # reproduce reset held / release and held FIRE, no phantom start
 c=setup(m,s);c.io[0x282]=0xfe;c.io[0x280]=0x70;c.io[0xc]=0;c.run();assert c.r[0x26]==1 and c.r[0xa]==1 and c.r[0xb]==0x70
 c.io[0x282]=255;c.run();assert c.r[0x26]==1
 c.io[0xc]=128;c.run();assert c.r[0x26]==1
 c.io[0x280]=240;c.run();assert c.r[0x26]==1
 c.io[0xc]=0;c.run();assert c.r[0x26]==0
print(json.dumps({'rom_sha256':hashlib.sha256(rom).hexdigest(),'mask_transitions':checks,'reset_held_cases':23,'scope':'actual bank1 opcode diagnostic; no physical joystick proof'}))
