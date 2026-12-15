#!/usr/bin/env python3
# Offline design compositor, never runs ROM code.
from pathlib import Path
import sys,hashlib,zipfile,re,json,csv,io,subprocess as sp,wave
from fractions import Fraction
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
root=Path(sys.argv[1]);out=root/'GA_IV_R3';out.mkdir(exist_ok=True)
inputs={'build':('MELLANRUM_RD_XII_EXACT_DF_BUILD.zip','233ad3b28a7dfb6335fca58667aaab74a9b9e72472f42bf7f1b8bc0cc7b4a657'),'av':('MELLANRUM_DF_HEALTH_XVI_PRIOR_FRAME_EXACT.mkv','ba9c539cbaba8f39b7ba2fabbd8d81e6248d1490b8bdc4db0ea2e66a41931942'),'r2':('MELLANRUM_GRAPHICS_AUDIO_IV_R2_SOURCE_ONLY.zip','3a1cee8d0e7dc4bcf3f3985e9e57bbc0a07d25ee0994f0b5d06ea8c4553bb0d1'),'r1':('MELLANRUM_GRAPHICS_AUDIO_IV_SOURCE_ONLY.zip','18e4b90995bc33f4f3b3d39f12ef87ecacbf30a5b9bdfa2dadc4f8436db976f7'),'ev':('MELLANRUM_RD_XII_DEVELOPER_EVIDENCE.zip','d748f4ab9a10d257b9ace8f0694c1317df0459a8c06fadd364be646f037e0178')}
sha=lambda b:hashlib.sha256(b).hexdigest()
for p,h in inputs.values():assert sha((root/p).read_bytes())==h,p
z,r2,r1,ev=[zipfile.ZipFile(root/inputs[k][0]) for k in ('build','r2','r1','ev')];rom=z.read('build1/r3.bin');assert rom==z.read('build2/r3.bin') and sha(rom)=='a9ec383118fb2e178417de5a9e95f2ab68d9f4453f397c3f675f0e475e6b4284'
addr={k:int(v,16) for k,v in re.findall(r'^(\w+)\s+([0-9a-fA-F]{4})\s',z.read('build1/r3.sym').decode(),re.M)}
def data(b,k,n):s=(addr[k]-0xf000)+b*4096;return list(rom[s:s+n])
ends=data(1,'PresenceEnd',15);phases=[data(1,f'PresenceRoom{i}',ends[i]+1) for i in range(15)];rows=list(csv.DictReader(io.StringIO(r1.read('rooms.csv').decode())));maps=json.loads(ev.read('oracle/III/maps.json'))['III'];rooms=json.loads(r2.read('interactive_R2_MODEL_NOT_NATIVE.html').decode().split('const rooms=')[1].split(';const masks=')[0]);earth=json.loads(r2.read('EARTH_LOCKED.json'))['pattern'];assert earth==[0,2,7,5,5,5,5,5,5,7,7,7,2]
# Four PF groups per band. Bit0 top row. Stage changes every eight existing age frames.
A=[0,4,22,55,59,41,8,0];B=[[0,0,0,0,0,0],[0,2,9,0,4,0],[3,15,9,12,6,0],[15,11,15,13,7,15],[15,15,14,15,15,9],[5,15,2,12,15,1],[0,8,2,0,4,0],[0,0,0,0,0,0]]
H={'STRATA':([0,0,0,1,1,0,0,0],[0,0,1,1,0,0,0,0]),'FRACTURE':([0,0,1,1,0,0,1,0],[0,1,1,0,1,1,0,0])};L=[[0]*6,[15,0,15,15,0,15],[15]*6,[15,15,7,15,15,15],[0,15,0,15,12,0],[0]*6]
rate=Fraction(7850,131);fps=float(rate);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20);small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',13)
def mask(n):return np.array([[int(bool(v&(128>>x))) for x in range(8)] for v in reversed(data(3,n,30))],dtype=np.uint8)
M0=[(n,mask(n)) for n in ['OwlMask','OwlMask1','OwlMask2']];M1=[(n,mask(n)) for n in ['ShadeE','ShadeS','ShadeW','ShadeN','ShadeE1','ShadeS1','ShadeW1','ShadeN1']]
clips=[(i,int(rows[i]['start_checkpoint'])+2,n) for i,n in [(2,300),(7,360),(13,360)]];lock_i=10;lock_ref=int(rows[lock_i]['native_frame_zero_based']);want={lock_ref};cp=dict(json.loads(ev.read('oracle/prior_campaign/route.json'))['checkpoints']);protected={'title':cp['title']-1,'menu':cp['menu']-1,'win':rooms[2]['settledReferenceFrame'],'next_code':cp['03_win']-1,'coda':cp['15B_win']+300};want.update(protected.values());want.update(int(r['native_frame_zero_based']) for r in rows)
for i,s,n in clips:want.update(range(s,s+n))
archive={};p=sp.Popen(['ffmpeg','-v','error','-i',str(root/inputs['av'][0]),'-map','0:v:0','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE);count=0
while True:
 b=p.stdout.read(160*320*3)
 if len(b)!=160*320*3:break
 if count in want:archive[count]=np.frombuffer(b,dtype=np.uint8).reshape(320,160,3)[:212].copy()
 count+=1
assert p.wait()==0 and count==16024 and set(archive)==want;print('decoded',count,'selected',len(archive),flush=True)
def locate(a,color,templates):
 binary=np.all(a==np.asarray(color,dtype=np.uint8),axis=2).astype(np.uint8);hits={}
 for name,m in templates:
  res=cv2.matchTemplate(binary,m,cv2.TM_SQDIFF)
  for y,x in zip(*np.where(res<.1)):
   if 16<=x<=136 and 11<=y<=177:hits[(int(x),int(y),m.tobytes())]=(name,m)
 v=np.zeros(a.shape[:2],bool)
 if len(hits)!=1:return v,None,len(hits)
 (x,y,_),(n,m)=next(iter(hits.items()));v[y:y+30,x:x+8]=m.astype(bool);return v,(x,y,n),1

def base(i,f):
 a=archive[f].copy();flat=a[13:203,16:144].reshape(-1,3);cs,n=np.unique(flat,axis=0,return_counts=True);bg=cs[n.argmax()];r=rooms[i];p0,xy0,h0=locate(a,r['owlColor'],M0);p1,xy1,h1=locate(a,[0,0,0],M1);gx,gy=r['goal'];haz=maps[i]['hazard'];hr=haz//8;hx=16+(haz%8)*16;hy=13+hr*32
 hmask=np.zeros(a.shape[:2],bool);hmask[hy:hy+30,max(0,hx-4):min(160,hx+20)]=True
 target=a[gy:gy+13,gx:gx+12];prot=(p0|p1|hmask)[gy:gy+13,gx:gx+12];gray=np.all(target==target[:,:,:1],axis=2)&~np.all(target==bg,axis=2)&~prot&~np.all(target==r['owlColor'],axis=2)&(target[:,:,0]>30);applied=False
 # Only compose approved shape when target unoccluded and identifiable; keep unknown overlap.
 if gray.any() and not np.any(prot) and not np.any(np.all(target==[0,0,0],axis=2)) and not np.any(np.all(target==r['owlColor'],axis=2)):
  g=target[gray][0];target[gray]=bg
  for j,bits in enumerate(earth):
   for q in range(3):
    if bits&(4>>q):target[j,q*4:q*4+4]=g
  applied=True
 edge=np.concatenate((a[13:203,:8].reshape(-1,3),a[13:203,-8:].reshape(-1,3)));ec,en=np.unique(edge,axis=0,return_counts=True);valid=~np.all(ec==bg,axis=1)&(ec.max(1)!=ec.min(1));green=ec[np.argmax(np.where(valid,en,-1))];pf=np.all(a==green,axis=2)|((a[:,:,0]==a[:,:,1])&(a[:,:,1]==a[:,:,2])&(a[:,:,0]>30)&(a[:,:,0]<220)&~np.all(a==r['owlColor'],axis=2));pf&=~(p0|p1|hmask)
 return a,bg,p0,p1,hmask,pf,xy0,xy1,h0,h1,applied,hr

def phase(i,f,off=0):
 age=max(0,(f-int(rows[i]['start_checkpoint'])+off)//8);end=ends[i];age=min(age,end) if i<12 else age if age<=end else 32+(age-32)%32;return age,phases[i][age]
def sched(i,age,p,k,mode='play',rem=0):
 if mode not in ('play','lock'):return [0]*6,False,False,False,0
 if k=='LOCK_PEAK':
  st=min(5,max(0,(36-rem)//6));return L[st],st in (2,3),st in (1,2),st in (2,3),st
 if p<64:return [0]*6,False,False,False,0
 st=age&7;g=[15 if A[st]&(1<<r) else 0 for r in range(6)] if k=='STRATA' else B[st].copy();g[maps[i]['hazard']//8]=0;return g,bool(H[k][0][st]),bool(H[k][1][st]),False,st

def render(b,g,h0,h1,hh,kind="STRATA"):
 a,bg,p0,p1,haz,pf,xy0,xy1,nh0,nh1,earth_ok,hr=b;v=a.copy();m=np.zeros(a.shape[:2],bool)
 for r,groups in enumerate(g):
  y=13+r*32
  for q in range(4):
   if groups&(1<<q):
    x=16+32*q;m[y:y+30,x:x+32]|=pf[y:y+30,x:x+32]
 # Optional full-picture stretch: delete existing edge PF as well as interior groups.
 # No invented pixels; side/top/bottom raster changes need a separate native kernel feasibility gate.
 if kind in ('FRACTURE','LOCK_PEAK'):
  nonbg=~np.all(a==bg,axis=2)
  for r,groups in enumerate(g):
   y=11+32*r
   if groups&1:m[y:y+32,:16]|=nonbg[y:y+32,:16]
   if groups&8:m[y:y+32,144:]|=nonbg[y:y+32,144:]
  for q in range(4):
   x=16+32*q
   if g[0]&(1<<q):m[:11,x:x+32]|=nonbg[:11,x:x+32]
   if g[5]&(1<<q):m[203:,x:x+32]|=nonbg[203:,x:x+32]
  if g[0]&1:m[:11,:16]|=nonbg[:11,:16]
  if g[0]&8:m[:11,144:]|=nonbg[:11,144:]
  if g[5]&1:m[203:,:16]|=nonbg[203:,:16]
  if g[5]&8:m[203:,144:]|=nonbg[203:,144:]
 if h0:m|=p0
 if h1:m|=p1
 if hh:m|=haz&~np.all(a==bg,axis=2)
 else:m&=~haz
 v[m]=bg;diff=np.any(a!=v,axis=2);assert np.array_equal(v[~m],a[~m]) and np.all(v[m]==bg)
 if not hh:assert np.array_equal(v[haz],a[haz])
 return v,dict(removed_pixels=int(diff.sum()),field_removed_fraction=round(diff[13:205,16:144].sum()/(192*128),6),interior_foreground_removed_fraction=round(diff[13:205,16:144].sum()/max(1,np.count_nonzero(~np.all(a[13:205,16:144]==bg,axis=2))),6),p0_visible_pixels=int((p0&~diff).sum()),p0_reference_pixels=int(p0.sum()),p1_visible_pixels=int((p1&~diff).sum()),p1_reference_pixels=int(p1.sum()),hazard_region_unchanged=bool(np.array_equal(v[haz],a[haz])),p0_match_count=nh0,p1_match_count=nh1,earth_overlay=earth_ok,base_sha256=sha(a.tobytes()),output_sha256=sha(v.tobytes()),p0_xy=xy0,p1_xy=xy1)
# Two-channel score approximation from DF score tables; low-volume replacement only, no PCM mixing.
pair0=data(0,'ScorePair0',256);pair1=data(0,'ScorePair1',256);C0=data(0,'ScoreC0',17);F0=data(0,'ScoreF0',17);V0=data(0,'ScoreV0',17);C1=data(0,'ScoreC1',34);F1=data(0,'ScoreF1',34);V1=data(0,'ScoreV1',34);scores=[data(0,f'RoomScore{i}',64) for i in range(15)];sr=31400
class Osc:
 def __init__(self):self.phase=0.;self.lfsr=0x1ff;self.state=1.
 def samples(self,reg,n):
  c,f,v=reg
  if not v:return np.zeros(n)
  freq=31400/(f+1)/(6 if c==12 else 2 if c in [1,6] else 1);t=self.phase+np.arange(n)*freq/sr;self.phase=(self.phase+n*freq/sr)%1
  if c==8:
   o=np.empty(n);prev=-1
   for j,k in enumerate(np.floor(t).astype(int)):
    if k!=prev:self.lfsr=(self.lfsr>>1)|(((self.lfsr^(self.lfsr>>4))&1)<<8);self.state=1 if self.lfsr&1 else -1;prev=k
    o[j]=self.state
   return o*v*1800
  return np.where((t%1)<.5,1.,-1.)*v*1800

def regs(i,ageframe,st,active):
 mp=(ageframe//50)&31;mr=50-ageframe%50;idx=scores[i][(mp<<1)|(mr<26)];bass=pair0[idx];up=pair1[idx];ch0=(C0[bass],F0[bass],V0[bass]);ch1=(C1[up],F1[up],V1[up]);reason='score'
 if active and st in (3,4):ch1=(8,27 if st==3 else 19,1);reason='quiet_P2'
 return ch0,ch1,reason

def encoder(name,w,h):return sp.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{w}x{h}','-framerate',str(rate),'-i','-','-an','-c:v','libx264','-threads','2','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',str(out/(name+'_silent_tmp.mp4'))],stdin=sp.PIPE)
def panel(a,txt,sub):
 c=Image.new('RGB',(480,700),(15,18,21));d=ImageDraw.Draw(c);d.text((10,7),txt,font=font,fill='white');d.text((10,34),sub,font=small,fill=(200,205,209));c.paste(Image.fromarray(a).resize((480,636),Image.Resampling.NEAREST),(0,56));return c
names=['STRATA','FRACTURE'];enc={k:encoder(k,480,700) for k in names};enc['COMPARE']=encoder('COMPARE',960,488);gifs={k:[] for k in names};met=[];audio={k:[] for k in names};audio_regs=[];seq=0;contact_base=None
for i,start,n in clips:
 osc={k:[Osc(),Osc()] for k in names}
 for j in range(n):
  f=start+j;b=base(i,f);age,p=phase(i,f);a=b[0];images=[]
  if i==7 and b[8:10]==(1,1):contact_base=(f,b)
  for k in names:
   groups,h0,h1,hh,st=sched(i,age,p,k);v,m=render(b,groups,h0,h1,hh,k);m.update(room=rows[i]['room'],frame=f,age=age,phase=p,variant=k,stage=st,groups=groups,hide_p0_requested=h0,hide_p1_requested=h1,mode='archive play window; age estimated',source_frame_sha256=sha(archive[f].tobytes()));met.append(m);images.append(v)
   enc[k].stdin.write(np.array(panel(v,f'{k}  |  ROOM {rows[i]["room"]}',f'MODEL ONLY / source frame {f} / deletion stage {st}')).tobytes())
   if i==7 and j%3==0 and j<240:gifs[k].append(Image.fromarray(v).resize((320,424),Image.Resampling.NEAREST))
   c0,c1,reason=regs(i,f-int(rows[i]['start_checkpoint']),st,p>=64);nn=round((seq+1)*sr/fps)-round(seq*sr/fps);audio[k].append(osc[k][0].samples(c0,nn)+osc[k][1].samples(c1,nn));audio_regs.append([k,rows[i]['room'],f,st,*c0,*c1,reason])
  cc=Image.new('RGB',(960,488),(15,18,21));d=ImageDraw.Draw(cc);d.text((12,8),f'ROOM {rows[i]["room"]} | SAME ARCHIVED FRAME {f} | MODEL ONLY',font=font,fill='white')
  for ix,(label,im) in enumerate(zip(['REFERENCE (EARTH MODEL)','A / STRATA','B / FRACTURE'],[a]+images)):
   d.text((ix*320+8,43),label,font=small,fill='white');cc.paste(Image.fromarray(im).resize((320,424),Image.Resampling.NEAREST),(ix*320,64))
  enc['COMPARE'].stdin.write(np.array(cc).tobytes());seq+=1
 print('rendered',rows[i]['room'],n,flush=True)
for e in enc.values():e.stdin.close()
for e in enc.values():assert e.wait()==0
for k in names:
 wav=out/(k+'_tmp.wav');pcm=np.clip(np.concatenate(audio[k]),-32768,32767).astype('<i2')
 with wave.open(str(wav),'wb') as w:w.setparams((1,2,sr,0,'NONE','not compressed'));w.writeframes(pcm.tobytes())
 sp.run(['ffmpeg','-y','-v','error','-i',str(out/(k+'_silent_tmp.mp4')),'-i',str(wav),'-c:v','copy','-c:a','aac','-b:a','96k','-movflags','+faststart','-shortest',str(out/(k+'_MODEL_NOT_NATIVE.mp4'))],check=True);wav.unlink();(out/(k+'_silent_tmp.mp4')).unlink();gifs[k][0].save(out/(k+'_MODEL_NOT_NATIVE.gif'),save_all=True,append_images=gifs[k][1:],duration=50,loop=0,optimize=True,disposal=2)
(out/'COMPARE_silent_tmp.mp4').rename(out/'COMPARE_MODEL_NOT_NATIVE.mp4')
b=base(lock_i,lock_ref);e=encoder('LOCK_PEAK',480,700);lg=[];lm=[]
for j in range(120):
 rem=36-(j-42) if 42<=j<78 else 0;g,h0,h1,hh,st=sched(lock_i,0,0,'LOCK_PEAK','lock',rem) if rem else ([0]*6,False,False,False,0);v,m=render(b,g,h0,h1,hh,"LOCK_PEAK");m.update(room=rows[lock_i]['room'],frame=lock_ref,preview_frame=j,remaining=rem,stage=st,groups=g,hide_hazard_requested=hh,mode='hypothetical existing lock' if rem else 'preview reference hold');lm.append(m);e.stdin.write(np.array(panel(v,'LOCK PEAK  |  ROOM 11B',f'MODEL ONLY / existing 36f lock scenario / remaining {rem}')).tobytes())
 if j%3==0:lg.append(Image.fromarray(v).resize((320,424),Image.Resampling.NEAREST))
e.stdin.close();assert e.wait()==0;(out/'LOCK_PEAK_silent_tmp.mp4').rename(out/'LOCK_PEAK_MODEL_NOT_NATIVE.mp4');lg[0].save(out/'LOCK_PEAK_MODEL_NOT_NATIVE.gif',save_all=True,append_images=lg[1:],duration=50,loop=0,optimize=True,disposal=2)
f,b=contact_base or (clips[1][1],base(7,clips[1][1]));c=Image.new('RGB',(9*160,2*242+40),(18,21,24));d=ImageDraw.Draw(c);d.text((6,7),f'R3 MODEL ONLY | room 08 | archived frame {f} | same underlying raster',font=font,fill='white')
for y,k in enumerate(names):
 for st in range(9):
  if st==0:v=b[0];label='reference'
  else:g,h0,h1,hh,_=sched(7,st-1,64,k);v,_=render(b,g,h0,h1,hh,k);label=f'{k} {st-1}'
  d.text((st*160+4,40+y*242),label,font=small,fill='white');c.paste(Image.fromarray(v),(st*160,64+y*242))
c.save(out/'COLLAPSE_contact_sheet.png')
# All 15 rooms: estimated exposure using actual phase tables, eight possible start offsets.
exp=[];r2ex=list(csv.DictReader(io.StringIO(r2.read('p2_exposure.csv').decode())))
for i,r in enumerate(rows):
 for mode in ('short_witness_estimate','archived_checkpoint_upper_window','idle_600f'):
  n=int(next(x['frames'] for x in r2ex if x['room']==r['room'] and x['route']==mode and x['variant']=='DF'))
  for k in names:
   values=[]
   for off in range(8):
    a=[];p0=[];p1=[]
    for t in range(n):
     age,p=phase(i,int(r['start_checkpoint'])+t,off);g,h0,h1,hh,st=sched(i,age,p,k);a.append(sum(x.bit_count() for x in g));p0.append(h0);p1.append(h1)
    values.append((sum(x>0 for x in a),max(a,default=0),sum(p0),sum(p1)))
   exp.append(dict(room=r['room'],route=mode,frames=n,variant=k,active_deletion_min=min(v[0] for v in values),active_deletion_max=max(v[0] for v in values),peak_deleted_PF_groups=max(v[1] for v in values),p0_requested_hidden_min=min(v[2] for v in values),p1_requested_hidden_min=min(v[3] for v in values),hazard_row_preserved=True))
checks=0
for i in range(15):
 for k in names:
  for mode in ['title','menu','entry','current_code','next_code','win','death','contact','reset','coda','final']:
   for age in range(8):
    g,h0,h1,hh,s=sched(i,age,0xff,k,mode);assert g==[0]*6 and not(h0 or h1 or hh);checks+=1
for rem in range(1,37):
 g,h0,h1,hh,s=sched(lock_i,0,0,'LOCK_PEAK','lock',rem);assert not hh or rem>6
with (out/'visibility_timeline.jsonl').open('w') as f:
 for m in met+lm:f.write(json.dumps(m,separators=(',',':'))+'\n')
with (out/'exposure.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=exp[0]);w.writeheader();w.writerows(exp)
with (out/'audio_registers.csv').open('w',newline='') as f:w=csv.writer(f);w.writerow(['variant','room','archive_frame','stage','AUDC0','AUDF0','AUDV0','AUDC1','AUDF1','AUDV1','reason']);w.writerows(audio_regs)
summary={}
for k in names:
 mm=[m for m in met if m['variant']==k];summary[k]={'frames':len(mm),'max_removed_pixels':max(m['removed_pixels'] for m in mm),'max_interior_foreground_removed_fraction':max(m['interior_foreground_removed_fraction'] for m in mm),'p0_exact_match_frames':sum(m['p0_match_count']==1 for m in mm),'p1_exact_match_frames':sum(m['p1_match_count']==1 for m in mm),'p0_fully_hidden_when_detected':sum(m['p0_reference_pixels']>0 and m['p0_visible_pixels']==0 for m in mm),'p1_fully_hidden_when_detected':sum(m['p1_reference_pixels']>0 and m['p1_visible_pixels']==0 for m in mm),'hazard_region_unchanged':sum(m['hazard_region_unchanged'] for m in mm),'earth_overlay_frames':sum(m['earth_overlay'] for m in mm),'distinct_p0_positions':len({tuple(m['p0_xy'][:2]) for m in mm if m['p0_xy']}),'distinct_p1_positions':len({tuple(m['p1_xy'][:2]) for m in mm if m['p1_xy']})}
report={'classification':'MODEL_NOT_NATIVE / SOURCE_ONLY','inputs':inputs,'rom_sha256':sha(rom),'archive_frames':count,'clips':clips,'fps':str(rate),'preview_frames_per_main_variant':seq,'gif_frame_sampling':'every third frame, 50ms, room08 240 source frames','B_edge_policy':'same stage, erase side strips for deleted left/right outer group, top/bottom chunks corresponding to first/last row; model-only stretch, not a proven PF0/border kernel', 'A_row_masks':A,'B_group_masks':B,'sprite_hide_schedule':H,'lock_peak_group_masks':L,'lock_preview':{'room':'11B','reference_frame':lock_ref,'existing_lock_frames':36,'preview_frames':120,'hazard_hidden_requested_frames':sum(m['hide_hazard_requested'] for m in lm),'restoration_guard':6,'max_removed_pixels':max(m['removed_pixels'] for m in lm)},'summary':summary,'protected_archive_samples':[{ 'mode_label':mode,'archive_frame':f,'original_sha256':sha(archive[f].tobytes()),'result_sha256':sha(archive[f].copy().tobytes()),'limitation':'checkpoint-selected picture, not synchronized RAM trace'} for mode,f in protected.items()],'protected_abstract_predicates':checks,'limitations':['age estimated from checkpoint not exact RAM trace; 8 offsets in exposure table','actual moving RGB frames; deletion compositor does not simulate or modify game state','sprite exact template detection may fail on overlap; unknown sprite pixels protected; no guaranteed full sprite isolation','EARTH preview overlay skipped on ambiguous target; exact R2 original archived and unchanged','hazard protection whole PF row and pixel region, not independent TIA proof; LOCK_PEAK full hazard concealment visual mock only','no death or reset footage in archived route; protected state contract modeled only','sound two-channel approximation and hypothetical score clock; no actual SFX priority trace; quiet noise replaces channel1 only on stage3/4, no third channel','no assembler, emulator, new ROM or native proof']}
(out/'model_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(summary,indent=2),flush=True)
