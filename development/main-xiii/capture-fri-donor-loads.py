"""Read-only native PR70 cold title→FRI in all four historical seeds, no POKEs."""
import sys,json,pathlib,subprocess,hashlib
P=pathlib.Path
if len(sys.argv)==4:
 frontend,core_path,bin_path=sys.argv[1:]
 assert hashlib.sha256(P(bin_path).read_bytes()).hexdigest()=='b30f68027f3b3c52686fd83526f1967ef6492a63b8aff7976d020f5e0b50bec7'
 states=[]
 for t in (20,21,22,23):
  q=subprocess.run([sys.executable,__file__,frontend,core_path,bin_path,str(t)],check=True,capture_output=True,text=True)
  states.append(json.loads(q.stdout.splitlines()[-1]))
 assert sorted(x['room'] for x in states)==[10,11,12,13],states
 print(json.dumps(sorted(states,key=lambda x:x['room']),indent=2))
else:
 frontend,core_path,bin_path,at=sys.argv[1:]; t=int(at)
 text=P(frontend).read_text().split('pcm=wave.open',1)[0].replace('out=pathlib.Path(sys.argv[5]);out.mkdir(parents=True,exist_ok=True)','out=None')
 text=text.replace("  buf=C.string_at(data,pitch*h)\n  last=b''.join(buf[y*pitch:y*pitch+w*4] for y in range(h))",'  last=True').replace(" pcm.writeframesraw(struct.pack('<hh',l,r));pcm_samples+=1",' pcm_samples+=1').replace(' pcm.writeframesraw(C.string_at(data,n*4));pcm_samples+=n',' pcm_samples+=n')
 sys.argv=['replay',core_path,bin_path,'unused','1','unused'];exec(text)
 core.retro_get_memory_data.restype=C.c_void_p
 core.retro_health_scanlines.restype=C.c_uint
 ram=core.retro_get_memory_data(2);assert ram
 for i in range(60):
  keys={10:1} if i<t else ({0:1} if i==t else {})
  core.retro_run();r=C.string_at(ram,128)
  if r[0x38]==4:
   get=lambda a:r[a-128]
   print(json.dumps(dict(frame=i,room=get(0xb9),rows=list(r[0x30:0x38]),pf=list(r[:32]),owl=[get(0xbc),get(0xbd),get(0xbe)],stone=[get(0xbf),get(0xc0)],cursor=[get(0xcc),get(0xcd)],polarity=get(0xc3),intro=get(0xc8),beat_countdown=get(0xc7),raster=core.retro_health_scanlines(),ram=r.hex())))
   break
 else:raise ValueError(('no FRI',t,r.hex()))
