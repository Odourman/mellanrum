from pathlib import Path
# use exact shared interpreter and setup helper, excluding main test loop
src=Path(__file__).with_name('test_native.py').read_text();exec(src[:src.index('worst=')]);exec(src[src.index('def fire'):src.index('# Execute each exact code')]);
checks={};cycles=[];stack=255
for m in M:
 mid=m['id'];o=O[mid];s=[m['owl'],m['hunter'],m['heading']];c=setup(m,s);a='ESWN'.index(o['optimal'][0]);code=c.r[6];c.r[0x2d:0x2f]=bytes([0x34,0x12]);
 # 300 fresh valid moves canceled immediately, capped, same map/start/score/code.
 for n in range(300):
  c.io[0x280]=keys[a];cycles.append(c.run());stack=min(stack,c.minsp);assert c.r[8] and c.r[0x2b]==min(n+1,m['L']+20)
  c.io[0xc]=0;cycles.append(c.run());assert list(c.r[:3])==s and not c.r[8] and c.r[4]==idx[mid] and c.r[6]==code and c.r[0x2d:0x2f]==bytes([0x34,0x12]);c.io[0xc]=128;c.io[0x280]=240;c.run()
 for a0 in o['optimal']:move(c,'ESWN'.index(a0))
 assert c.r[7]==1 and int.from_bytes(c.r[0x36:0x38],'little')==500 and int.from_bytes(c.r[0x2d:0x2f],'little')==0x1234+500
 for n in range(60):c.run();assert c.r[7] and int.from_bytes(c.r[0x2d:0x2f],'little')==0x1234+500
 # raw joystick codes (invalid patterns are no-op) and simultaneous fresh FIRE priority.
 for v in range(0,256,16):
  c=setup(m,s);c.io[0x280]=v;c.run();
  if v not in keys:assert list(c.r[:3])==s and c.r[0x2b]==0
  c=setup(m,s);c.io[0x280]=v;c.io[0xc]=0;c.run();assert list(c.r[:3])==s and c.r[0x2b]==0 and c.r[8]==0
 # held direction and discarded new direction during animation, idle after initial settle
 c=setup(m,s);c.io[0x280]=keys[a];c.run();z=list(c.r[:3]);
 for n in range(70):c.run();assert list(c.r[:3])==z
 # 216000 idle per-map is opcode-only; use 600 to ensure exact state invariance but no physical timing claim
 c=setup(m,s);c.r[0x2b]=0
 for n in range(600):c.run();assert list(c.r[:3])==s and c.r[7]==0 and c.r[0x2b]==0
 checks[mid]={'cancel':300,'score_floor':500,'raw_patterns':16,'fire_priority':16,'held_frames':70,'idle_opcode_frames':600}
print(json.dumps({'rom_sha256':hashlib.sha256(rom).hexdigest(),'maps':checks,'cancel_count':23*300,'idle_opcode_frames':23*600,'raw_patterns':23*16,'fire_priority':23*16,'minimum_SP_accept':stack,'scope':'bank1 opcode diagnostic, no TIA'},indent=2));
