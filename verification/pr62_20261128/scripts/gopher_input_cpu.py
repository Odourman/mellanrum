import pathlib,hashlib,zlib,json,subprocess,sys,re
root=pathlib.Path('/mnt/data/PR62_VERIFY');out=root/'GOPHER_CPU_INPUT';out.mkdir(exist_ok=True)
rom=root/'developer/SOURCE/FP2B/build/MELLANRUM_16K_NTSC_F6.bin';assert hashlib.sha256(rom.read_bytes()).hexdigest()=='4d48a19e81f4d50e86fbda406deacd081b6fb72e0f7a7da9cc9e547c3f7d1ace'
timeline=json.loads(zlib.decompress((root/'REPLAY_I01/pilot_0/trace.json.zlib').read_bytes()))['timeline'];fields=['mode','room','prevFire','cursorX','cursorY','moveWait','beatFrames']
syms={s[0]:int(s[1],16) for ln in (root/'BUILD_C/bank3.sym').read_text().splitlines() if len(s:=ln.split())>1 and all(c in '0123456789abcdefABCDEF' for c in s[1])}
watch={k:hex(syms[k]) for k in fields};print(watch)
names={'Fire':'FIRE','Up':'UP','Down':'DOWN','Left':'LEFT','Right':'RIGHT'};held=set();panel=set();cmd=['VERSION','CARTRIDGE HASH','PERIPHERAL LEFT STICK','PANEL SET P0AM']
for f,buttons in enumerate(timeline[:375]):
 now=set(buttons) & names.keys()
 for k in sorted(held-now):cmd.append('STICK LEFT NO'+names[k])
 for k in sorted(now-held):cmd.append('STICK LEFT '+names[k])
 held=now
 for k in ('Select','Reset'):
  if k in buttons and k not in panel:cmd.append('PANEL HOLD '+k.upper());panel.add(k)
  elif k not in buttons and k in panel:cmd.append('PANEL RELEASE '+k.upper());panel.remove(k)
 if f in (363,364,365):cmd+=['QUANTUM INSTRUCTION','ONSTEP TV,CPU,TIA','ONSTEP ON']
 cmd+=['STEP FRAME']
 if f in (363,364,365):
  cmd+=['ONSTEP OFF','PEEK '+' '.join(watch.values()),'TV FRAME']
cmd.append('QUIT');(out/'commands.txt').write_text('\n'.join(cmd)+'\n');g=root/'developer/SOURCE/base/work/tools/gopher2600';
with (out/'raw.log').open('w') as log:p=subprocess.run([str(g),'HEADLESS',str(rom)],input='\n'.join(cmd)+'\n',text=True,stdout=log,stderr=subprocess.STDOUT,timeout=100)
raw=(out/'raw.log').read_text();res={'returncode':p.returncode,'input_frames':375,'sampled_cpu_boundaries':len(re.findall('PC=',raw)),'readmovement_pc':hex(syms['ReadMovement']),'readinput_pc':hex(syms['ReadInput']),'readinput_hits':len(re.findall('PC='+format(syms['ReadInput'],'04x'),raw,re.I)),'readmovement_hits':len(re.findall('PC='+format(syms['ReadMovement'],'04x'),raw,re.I)),'full_frames':re.findall('total: (\d+)',raw),'log_sha256':hashlib.sha256(raw.encode()).hexdigest()};(out/'result.json').write_text(json.dumps(res,indent=2));print(res)