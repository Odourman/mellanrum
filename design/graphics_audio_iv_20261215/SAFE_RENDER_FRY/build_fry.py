#!/usr/bin/env python3
# Offline model only; reads exact archived R3 helper and DF frames, no ROM execution.
from pathlib import Path
import sys,hashlib,zipfile,json,csv,io,subprocess as sp,wave
import numpy as np
from PIL import Image,ImageDraw
root=Path(sys.argv[1]);out=root/'GA_IV_FRY';out.mkdir(exist_ok=True)
z3=root/'MELLANRUM_GRAPHICS_AUDIO_IV_R3_SOURCE_ONLY.zip';assert hashlib.sha256(z3.read_bytes()).hexdigest()=='e592ed2a05d8cd4aab43b607006864d007ebbb487fb7691227046e296671ce2b'
source=zipfile.ZipFile(z3).read('build_r3.py').decode();prefix=source.split("names=['STRATA','FRACTURE'];enc=")[0].replace("out=root/'GA_IV_R3'","out=root/'GA_IV_FRY'").replace('[(2,300),(7,360),(13,360)]','[(2,300),(7,360),(12,360),(13,360)]')
exec(compile(prefix,'R3_archived_reference','exec'));r3render=render
oracle=json.loads((out/'fry_mask_oracle.json').read_text());A=oracle['A'];B=oracle['B'];haz=data(3,'HazardRows',15);map_pf=data(3,'MapPF',16);packed=json.loads(r2.read('packed_page_and_pointer_oracle.json'));er=json.loads(r2.read('EARTH_LOCKED.json'));normal=packed['page_design_values'];reverse=list(rom[0x3400:0x3500])
for n,v in er['original_table_sketches'].items():
 if n.startswith('TerrainReverse'):
  off=addr[n]&255;reverse[off:off+30]=v['new']
labels=['PFLeft1Lo','PFLeft2Lo','PFRight1Lo','PFRight2Lo'];pages=[normal,reverse,normal,reverse];low=[packed['pointer_table_substitutions'][lab]['new'] for lab in labels];alt=[A['alt_pointer_tables'][lab] for lab in labels];bd={(d['slot'],d['stage'],d['row'],d['group']):d['data'] for d in B['windows']}
def grid(vals,q):return np.repeat(np.array([[bool(v&((128>>b) if q%2==0 else (1<<b))) for b in range(8)] for v in reversed(vals)],bool),4,axis=1)
ng={};ag={};bgm={}
for i in range(15):
 for r in range(6):
  idx=map_pf[i]+r
  for q in range(4):
   orig=pages[q][low[q][idx]:low[q][idx]+30];ng[i,r,q]=grid(orig,q);dst=96+(i-12)*6+r if i>=12 else idx;a=pages[q][alt[q][dst]:alt[q][dst]+30];assert all(x&y==y for x,y in zip(orig,a));ag[i,r,q]=grid([x&~y for x,y in zip(orig,a)],q)
   for st in range(8):bgm[i,st,r,q]=grid([x&~y for x,y in zip(orig,bd[i,st,r,q])],q)
S=[0xff,0xbd,0xd5,0x52,0x24,0x6d,0xdb,0xff];H0=[0,0,0,1,0,0,0,0];H1=[0,0,1,0,1,0,0,0]
def fry(i,b,age,p,k):
 a,bgc,p0,p1,hmask,pf,xy0,xy1,nh0,nh1,earth_ok,hr=b;st=age&7;code=A['phase_tables'][i]['new'][age];active=code>=64 if k=='A' else p>=64 and st not in (0,7)
 groups=([15 if code&(1<<r) else 0 for r in range(6)] if k=='A' else B['group_delete_masks'][st].copy()) if active else [0]*6;groups[hr]=0
 h0=active and (bool(code&128) if k=='A' else bool(H0[st]));h1=active and (bool(code&128) if k=='A' else bool(H1[st]));v,_=r3render(b,groups,h0,h1,False,'STRATA' if k=='A' else 'FRACTURE');m=np.zeros(a.shape[:2],bool);pm=pt=part=sp_part=0
 for r in range(6):
  for q in range(4):
   y=13+r*32;x=16+q*32;actual=pf[y:y+30,x:x+32];guard=(p0|p1|hmask)[y:y+30,x:x+32]
   if r!=hr and r!=maps[i]['stone']//8:pm+=int(np.sum((actual==ng[i,r,q])&~guard));pt+=int(np.sum(~guard))
   if not active or r==hr or groups[r]&(1<<q):continue
   rm=actual&(ag[i,r,q] if k=='A' else bgm[i,st,r,q]);part+=int(rm.sum());m[y:y+30,x:x+32]|=rm
 if active and k=='B':
  for s,(sm,xy,hide) in enumerate([(p0,xy0,h0),(p1,xy1,h1)]):
   if xy is None or hide:continue
   x,y,_=xy;keep=np.array([[bool(S[1+(st+s+j//4)%6]&(128>>b)) for b in range(8)] for j in range(30)],bool);rm=sm[y:y+30,x:x+8]&~keep;sp_part+=int(rm.sum());m[y:y+30,x:x+8]|=rm
 m&=~hmask;v[m]=bgc;diff=np.any(a!=v,axis=2);assert np.all(v[diff]==bgc) and np.array_equal(v[hmask],a[hmask]);assert active or np.array_equal(a,v)
 return v,dict(stage=st,active=active,encoded_phase=code,old_phase=p,deleted=int(diff.sum()),interior_foreground_loss=float(diff[13:205,16:144].sum()/max(1,np.count_nonzero(~np.all(a[13:205,16:144]==bgc,axis=2)))),partial_pf_pixels=part,full_groups=sum(g.bit_count() for g in groups),partial_sprite_pixels=sp_part,p0_reference=int(p0.sum()),p0_visible=int((p0&~diff).sum()),p1_reference=int(p1.sum()),p1_visible=int((p1&~diff).sum()),hazard_exact=True,earth_overlay=earth_ok,p0_match=nh0,p1_match=nh1,p0_xy=xy0,p1_xy=xy1,ordinary_terrain_pixel_agreement=pm,ordinary_terrain_pixel_total=pt,reference_sha=sha(a.tobytes()),output_sha=sha(v.tobytes()))
R1=data(0,'ScoreR1',34)
def audio(i,j,f,k,m):
 mp=(j//50)&31;mr=50-j%50;idx=scores[i][(mp<<1)|(mr<26)];bass=pair0[idx];up=pair1[idx];c0=(C0[bass],F0[bass],V0[bass]);c1=(C1[up],F1[up],V1[up]);reason='score_estimate'
 if k=='A':
  p=m['encoded_phase'];can=p>=64 and (c1[2]==0 or (R1[up]!=0 and p>=128 and (mr<5 or 26<=mr<30)))
  if can:
   v=A['breath_new'][(p&0xf8)-64+(f&7)]
   if v:c1=(8,v&31,2 if v&128 else 1);reason='A_BreathCode_model'
 elif m['active'] and f&7 in (1,2,4):c1={1:(8,27,1),2:(8,23,1),3:(8,19,2),4:(8,13,1),5:(8,21,1),6:(8,27,1)}[m['stage']];reason='B_subordinate_FRy_model'
 assert all(0<=c<=15 and 0<=f0<=31 and 0<=v<=15 for c,f0,v in (c0,c1));return c0,c1,reason
names={'A':'SAFE_RENDER_FRY','B':'FRACTURE_PLUS_FRY'};enc={k:encoder(n,480,700) for k,n in names.items()};enc['C']=encoder('COMPARE_FRY',960,488);aud={k:[] for k in names};gif={k:[] for k in [*names,'C']};met=[];areg=[];seq=0;contact=None
for i,start,n in clips:
 osc={k:[Osc(),Osc()] for k in names}
 for j in range(n):
  f=start+j;b=base(i,f);age,p=phase(i,f);ims=[]
  if i==12 and b[8:10]==(1,1):contact=(i,f,b)
  for k,nm in names.items():
   v,m=fry(i,b,age,p,k);m.update(variant=k,room=rows[i]['room'],archive_frame=f,estimated_age=age,source_frame_sha=sha(archive[f].tobytes()));met.append(m);ims.append(v);enc[k].stdin.write(np.array(panel(v,f'{nm} | ROOM {rows[i]["room"]}',f'MODEL ONLY / DF frame {f} / stage {m["stage"]}')).tobytes())
   if i==12 and j%3==0 and j<300:gif[k].append(Image.fromarray(v).resize((320,424),Image.Resampling.NEAREST))
   c0,c1,reason=audio(i,j,f,k,m);nn=round((seq+1)*sr/fps)-round(seq*sr/fps);aud[k].append(osc[k][0].samples(c0,nn)+osc[k][1].samples(c1,nn));areg.append([k,rows[i]['room'],f,m['stage'],*c0,*c1,reason])
  cc=Image.new('RGB',(960,488),(15,18,21));d=ImageDraw.Draw(cc);d.text((12,8),f'ROOM {rows[i]["room"]} | SAME CURRENT ARCHIVE FRAME {f} | MODEL ONLY',font=font,fill='white')
  for ix,(label,im) in enumerate(zip(['DF REFERENCE + EARTH','A SAFE RENDER FRY','B FRACTURE + FRY'],[b[0]]+ims)):
   d.text((ix*320+8,43),label,font=small,fill='white');cc.paste(Image.fromarray(im).resize((320,424),Image.Resampling.NEAREST),(ix*320,64))
  enc['C'].stdin.write(np.array(cc).tobytes());seq+=1
  if i==12 and j%3==0 and j<300:gif['C'].append(cc.resize((720,366),Image.Resampling.NEAREST))
 print('rendered',rows[i]['room'],n,flush=True)
for e in enc.values():e.stdin.close()
for e in enc.values():assert e.wait()==0
for k,nm in names.items():
 wav=out/(nm+'_tmp.wav');pcm=np.clip(np.concatenate(aud[k]),-32768,32767).astype('<i2')
 with wave.open(str(wav),'wb') as w:w.setparams((1,2,sr,0,'NONE','not compressed'));w.writeframes(pcm.tobytes())
 sp.run(['ffmpeg','-y','-v','error','-i',str(out/(nm+'_silent_tmp.mp4')),'-i',str(wav),'-c:v','copy','-c:a','aac','-b:a','96k','-movflags','+faststart','-shortest',str(out/(nm+'_MODEL_NOT_NATIVE.mp4'))],check=True);wav.unlink();(out/(nm+'_silent_tmp.mp4')).unlink();gif[k][0].save(out/(nm+'_MODEL_NOT_NATIVE.gif'),save_all=True,append_images=gif[k][1:],duration=50,loop=0,optimize=True,disposal=2)
(out/'COMPARE_FRY_silent_tmp.mp4').rename(out/'COMPARE_FRY_MODEL_NOT_NATIVE.mp4');gif['C'][0].save(out/'COMPARE_FRY_MODEL_NOT_NATIVE.gif',save_all=True,append_images=gif['C'][1:],duration=50,loop=0,optimize=True,disposal=2)
i,f,b=contact or (clips[2][0],clips[2][1],base(clips[2][0],clips[2][1]));c=Image.new('RGB',(9*160,2*242+40),(18,21,24));d=ImageDraw.Draw(c);d.text((6,7),f'FRY MODEL ONLY | room {rows[i]["room"]} | same archive frame {f}',font=font,fill='white')
for y,k in enumerate(names):
 for col in range(9):
  if col==0:v=b[0];label='reference'
  else:
   st=col-1;ages=[age for age,p in enumerate(A['phase_tables'][i]['old']) if age%8==st and p>=64];age=ages[0] if ages else st;p=A['phase_tables'][i]['old'][age];v,_=fry(i,b,age,p,k);label=f'{k} stage {st}'
  d.text((col*160+4,40+y*242),label,font=small,fill='white');c.paste(Image.fromarray(v),(col*160,64+y*242))
c.save(out/'FRY_contact_sheet.png')
with (out/'visibility_timeline.jsonl').open('w') as f:
 for m in met:f.write(json.dumps(m,separators=(',',':'))+'\n')
with (out/'audio_registers.csv').open('w',newline='') as f:w=csv.writer(f);w.writerow(['variant','room','archive_frame','stage','AUDC0','AUDF0','AUDV0','AUDC1','AUDF1','AUDV1','reason']);w.writerows(areg)
ex=[];r2ex=list(csv.DictReader(io.StringIO(r2.read('p2_exposure.csv').decode())))
for i,r in enumerate(rows):
 for mode in ('short_witness_estimate','archived_checkpoint_upper_window','idle_600f'):
  n=int(next(x['frames'] for x in r2ex if x['room']==r['room'] and x['route']==mode and x['variant']=='DF'))
  for k in names:
   vals=[]
   for off in range(8):
    act=hide=0
    for t in range(n):
     age,p=phase(i,int(r['start_checkpoint'])+t,off);code=A['phase_tables'][i]['new'][age];st=age&7;on=code>=64 if k=='A' else p>=64 and st not in (0,7);act+=on;hide+=on and (bool(code&128) if k=='A' else bool(H0[st] or H1[st]))
    vals.append((act,hide))
   ex.append(dict(room=r['room'],route=mode,frames=n,variant=k,active_min=min(v[0] for v in vals),active_max=max(v[0] for v in vals),hide_min=min(v[1] for v in vals),hide_max=max(v[1] for v in vals)))
with (out/'exposure.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=ex[0]);w.writeheader();w.writerows(ex)
summary={}
for k in names:
 mm=[m for m in met if m['variant']==k];summary[k]={'frames':len(mm),'max_removed':max(m['deleted'] for m in mm),'max_interior_foreground_loss':max(m['interior_foreground_loss'] for m in mm),'partial_PF_frames':sum(m['partial_pf_pixels']>0 for m in mm),'partial_sprite_frames':sum(m['partial_sprite_pixels']>0 for m in mm),'P0_fully_hidden_when_detected':sum(m['p0_reference']>0 and m['p0_visible']==0 for m in mm),'P1_fully_hidden_when_detected':sum(m['p1_reference']>0 and m['p1_visible']==0 for m in mm),'hazard_exact_frames':sum(m['hazard_exact'] for m in mm),'inactive_exact_frames':sum(not m['active'] and m['reference_sha']==m['output_sha'] for m in mm),'p0_match_frames':sum(m['p0_match']==1 for m in mm),'p1_match_frames':sum(m['p1_match']==1 for m in mm),'earth_overlay_frames':sum(m['earth_overlay'] for m in mm),'normal_terrain_pixel_agreement':sum(m['ordinary_terrain_pixel_agreement'] for m in mm)/sum(m['ordinary_terrain_pixel_total'] for m in mm),'audio_disturbance_frames':sum(row[0]==k and row[-1]!='score_estimate' for row in areg)}
report={'classification':'MODEL_NOT_NATIVE','archive_frames':count,'clips':clips,'fps':str(rate),'summary':summary,'same_current_source_frame':True,'audio':'two-channel oscillator approximation, hypothetical no cue/event/death trace; original A gate approximated using estimated score clock and frame modulo8','limitations':['archive may already contain DF P2 alternate PF; current-frame base recovery is not a new uncorrupted native trace','source normal PF subset mapped at 4 color clocks and 30 raster rows, special kernel/overlap not proven; entire hazard box protected','A only 3 late maps have preselected partial PF windows; both sprites blank at severe phase, no partial sprite data','B independent group, bitwise PF and sprite partial windows and frame edge wipe are artistic stretch, not qualified fit','actual gameplay state not simulated or changed; age and audio clock estimated; no new native evidence']}
(out/'model_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(summary,indent=2),flush=True)
