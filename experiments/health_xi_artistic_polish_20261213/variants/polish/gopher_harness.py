from pathlib import Path
import subprocess as sp,re,json,os,hashlib,collections,time
R=Path(__file__).resolve().parent;K=Path(os.environ['ATARI_KIT']).resolve();exe=str(K/'bin/gopher2600');env={**os.environ,'HOME':str(R/'timinghome'),'LD_LIBRARY_PATH':str(K/'lib')};Path(env['HOME']).mkdir(exist_ok=True)
M=json.loads((R/'locked_maps.json').read_text());S={k:int(v,16) for k,v in re.findall(r'^(\w+)\s+([0-9a-f]{4})\s',(R/'r3.sym').read_text(),re.M)}
def go(cmds,name,bank=None,script=True):
 args=[exe,'DEBUG','-fpscap=false','-term','plain','-mapping','F6','-tv','NTSC'];args+=['-bank',str(bank)] if bank is not None else [];args+=[str(R/'r3.bin')];p=R/(name+'.script');p.write_text('\n'.join(cmds+['QUIT'])+'\n')
 if script:out=sp.run(args,input=f'SCRIPT {p}\n'.encode(),stdout=sp.PIPE,stderr=sp.STDOUT,env=env,timeout=int(os.getenv("GOPHER_TIMEOUT","120")));s=out.stdout.decode(errors='replace');assert out.returncode==0
 else:
  with (R/(name+'.log')).open('wb') as out:
   pr=sp.Popen(args,stdin=sp.PIPE,stdout=out,stderr=sp.STDOUT,env=env)
   for cmd in cmds+['QUIT']:pr.stdin.write((cmd+'\n').encode());pr.stdin.flush();time.sleep(.045)
   pr.stdin.close();pr.wait(timeout=45)
  s=(R/(name+'.log')).read_text(errors='replace');assert pr.returncode==0
 (R/(name+'.log')).write_text(s);return s
def poke(d):return [f'POKE ${k:02x} ${v:02x}' for k,v in d.items()]
