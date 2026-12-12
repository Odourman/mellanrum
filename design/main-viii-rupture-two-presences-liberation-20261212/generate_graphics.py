#!/usr/bin/env python3
"""MELLANRUM source-only, synthetic visual design, not Stella/TIA renderer.
Reads pinned, archived SOURCE JSON; never edits the game ROM. Deterministic Pillow.
"""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from copy import deepcopy
import json, math, hashlib
ROOT=Path(__file__).parent
S=ROOT/'SOURCE'; O=ROOT/'ORIGINALS'; P=ROOT/'SCENES_160x212'; Q=ROOT/'SCENES_4_3'; A=ROOT/'ANIMATIONS'; T=ROOT/'STORYBOARD'; TS=ROOT/'TESTS'
for x in [S,O,P,Q,A,T,TS]:x.mkdir(exist_ok=True)
def get(name):return json.loads((S/name).read_text())
design=get('FINAL_CAMPAIGN_DESIGN.json');control=get('CONTROL_ART.json');fixed=get('FIXED_CAMPAIGN.json')
selected={z['id']:z for z in fixed['maps']}
rooms=deepcopy(design['rooms']); assert len(rooms)==15
hazards=[16,22,19,36,19,46,12,11,33,34,10,32,26,6,25]
for i,r in enumerate(rooms):
 assert r['source_id'] in selected,(i,r['source_id'])
 r['original_design_hazard']=r['hazard_cell']
 r['hazard_cell']=hazards[i]
 r['act']=1+(i//5)
 r['map']=selected[r['source_id']]
 assert r['hazard_cell'] not in r['map']['trees'] and r['hazard_cell'] !=r['map']['stone']
 if i==9:assert r['source_id']=='10B' and r['original_design_hazard']==29
# two 30x4 original candidates, always contiguous broken boundary within nominal cell.
def mask_a(phase):
 # Jagged interrupted seam, NOT a rectangular glowing door or fire.
 # 4 bit PF = four independently visible 4-clock groups; two phases keep
 # the same lethal-cell footprint and exposed boundary signposts.
 shapes=[
  [".##.","#..#","#..#","##..","#..#","#.#.","#..#",".#.#","#..#","#..#",".##.",".#.#","#..#","#..#","#...","#.#.","#..#",".#.#","#..#","#..#",".##.","#..#","##..","#..#","#..#","#..#","#..#","..##","#..#",".##."],
  [".##.","#..#","#..#","#...","#.#.","#..#",".#.#","#..#","#..#","#..#","#..#","##..","#.#.","#..#","#..#",".#.#","#..#","#..#",".#.#","#..#","#..#","#..#","##..","#..#","#..#","#..#",".#.#","..##","#..#",".##."]
 ]
 return [sum((8>>j) for j,ch in enumerate(line) if ch=='#') for line in shapes[phase]]
def mask_b(phase):
 out=[]
 for y in range(30):
  if y in (0,1,28,29):val=15
  elif 6<=y<=22 and y%4==0:val=5 if phase==0 else 10
  else:val=9 if (y+phase)%3 else 11
  out.append(val)
 return out
def mask_c(phase):
 out=[]
 for y in range(30):
  val=6 if 3<=y<27 else 15
  if y in (8,13,20):val=9 if phase==0 else 5
  out.append(val)
 return out
masks={'A_FRACTURED_BOUNDARY':[mask_a(0),mask_a(1)],'B_HOLLOW_ECHO':[mask_b(0),mask_b(1)],'C_NARROW_SLIT':[mask_c(0),mask_c(1)]}
assert all(len(p)==30 and all(0<=v<=15 for v in p) for ar in masks.values() for p in ar)
def mask2ascii(m):return [''.join('#' if m[y]&(8>>b) else '.' for b in range(4)) for y in range(30)]
colors={1:{'bg':'#132d38','forest':'#336e60','forest_alt':'#2e665a','stone':'#999fa2','owl':'#e0dbcb','hazard':'#b0c3ba','frame':'#254d44'},2:{'bg':'#291e40','forest':'#3e685e','forest_alt':'#3d605c','stone':'#a0a5b1','owl':'#eadbc9','hazard':'#b8b2d3','frame':'#283c4a'},3:{'bg':'#111b30','forest':'#274c50','forest_alt':'#23464d','stone':'#868b97','owl':'#c3c0d0','hazard':'#a3afbf','frame':'#21353b'}}
# Pure source-only digital RGB interpretation. No claim TIA-native colors.
artist={
 'native_size':[160,212], 'aspect_preview':[640,480], 'cell_size':[16,32], 'grid':[8,6],
 'grid_origin':[16,10], 'hazard_row_count':30,
 'hazard_layout':'4 independent PF groups each 4 color clocks; rows 2..31 within cell; visual whole-cell danger, lethal at logical center boundary, not pixel hit',
 'mask_top_down':{k:[mask2ascii(p) for p in v] for k,v in masks.items()},
 'mask_nibbles':masks,'selected':'A_FRACTURED_BOUNDARY',
 'selected_rationale':'A has clearly exposed endcaps and asymmetric negative gap; B close second; C too similar to single-tree trunk.',
 'palettes_RGB_MODEL_ONLY':colors,
 'original_color_proposals_TIA':{'BG_ACT_I':'$B2','BG_ACT_II':'$62','BG_ACT_III':'$A2','PF_GREEN':'$C6/$C6/$C4','STONE_GRAY':'$08/$08/$06','BLACK_P1':'$00','HAZARD_PALE_PF':'conditional only; needs new per-cell COLUPF timing, NOT native-qualified'},
 'nonblocking_intrusion_residual_frames':{'I_HINT':24,'II_HINT':30,'III_HINT':36},
 'priority':'protect U3/P0, black visible Presence/P1, gray stone, hazard static PF; no additional hardware color/sprite channels. Image layering is model only.',
 'hazard_cells_original_model':[r['original_design_hazard'] for r in rooms],
 'hazard_cells_visual_delta':hazards,
 'locked_control_sha':'8ebcb2aa371376005ae277d29b56146fcbd76650edffb6f2a6917bde1621f908'}
(O/'HAZARD_MASKS_AND_PALETTES.json').write_text(json.dumps(artist,indent=2,ensure_ascii=False)+'\n')
(O/'ROOMS_EXACT_VISUAL_DELTA.json').write_text(json.dumps([{k:r[k] for k in ['room','source_id','act','hazard_cell','original_design_hazard']}|{'map':r['map']} for r in rooms],ensure_ascii=False,indent=2)+'\n')
# export native raw nibble masks to data-only include (no game code).
inc=['; SOURCE_ONLY native-width 30 scanline x four PF bits. NOT executable, NOT ROM authorized.','; Physical mirrored field bit mapping must be proven in native generator.']
for key,variants in masks.items():
 for phase,data in enumerate(variants):
  inc.append(key+f'_{phase}:')
  for i in range(0,30,10):inc.append(' byte '+','.join('$%02X'%n for n in data[i:i+10]))
(O/'HAZARD_BITMAP_DATA_ONLY.inc').write_text('\n'.join(inc)+'\n')

def imgcol(h):return tuple(bytes.fromhex(h.lstrip('#')))
def sprite_rows(bitmap):
 if isinstance(bitmap[0],str):return bitmap
 raise ValueError('unsupported sprite source')
TERR=control['terrain'];SPR=control['sprites']
print('sprite options',list(SPR)[:20]);print('terrain options',list(TERR)[:16])
def plot_bitmap(im,rows,x,y,c,width=1,height=1):
 d=ImageDraw.Draw(im)
 for yy,line in enumerate(rows):
  for xx,p in enumerate(line):
   if p=='#':d.rectangle((x+xx*width,y+yy*height,x+(xx+1)*width-1,y+(yy+1)*height-1),fill=c)

def shade_key(h):return ['ShadeE','ShadeS','ShadeW','ShadeN'][h%4]
def place_obj(im,bitmap,c,x,y):plot_bitmap(im,bitmap,x,y,c)

def border(im,pal,frame=0,event=None,elapsed=0):
 d=ImageDraw.Draw(im)
 bg=imgcol(pal['frame']); slight=imgcol(pal['forest_alt'])
 # Art-only four-sided silhouette strictly outside main board x16..143 y10..201.
 for y in range(10,202):
  dy=y-10; u=(dy+2)//32
  w=7+(dy//11)%3
  for x in range(0,16):
   if x>=12 and ((y//4+x)%9)!=0: continue
   if x in (2,3,6,7,10,11,14,15) and (y//3+x*7)%7<4:d.point((x,y),fill=bg)
  for x in range(144,160):
   if x<148 and ((y//5+x)%11)!=0: continue
   if x in (144,145,148,149,152,153,156,157) and (y//4+x*3)%8<5:d.point((x,y),fill=bg)
 # Top and bottom 10 lines; irregular negative branching not RGB overlay into logical cells
 for y in list(range(10))+list(range(202,212)):
  for x in range(160):
   if ((x//7+y//2) % 9<3 and 1+(x//13)%6<=y%10+1) or (y in (0,1,210,211) and (x//7)%3!=0):d.point((x,y),fill=bg)
 # Existing nonblocking cues get persistent perimeter-only residual; no cell or hitbox changes.
 if event and elapsed>=0:
  name=event['id']; duration=event.get('frames',20)
  if name.endswith('HINT'):
   tail={'I_HINT':24,'II_HINT':30,'III_HINT':36}.get(name,0)
   if elapsed<duration+tail:
    # only erase in the TOP/BOTTOM outer strips; x16..143 active gameplay field untouched.
    if name=='I_HINT':d.rectangle((22,3,53,8),fill=imgcol(pal['bg']))
    if name=='II_HINT':d.rectangle((90,0,124,8),fill=imgcol(pal['bg']));d.rectangle((34,204,62,211),fill=imgcol(pal['bg']))
    if name=='III_HINT':d.rectangle((106,203,136,211),fill=imgcol(pal['bg']))
  else:
   if elapsed<duration and elapsed>4:
    if name=='I_INTRUSION':d.rectangle((20,0,42,8),fill=imgcol(pal['bg']))
    elif name=='II_INTRUSION':d.rectangle((144,62,159,94),fill=imgcol(pal['bg']))
    elif name=='III_INTRUSION':d.rectangle((36,203,70,211),fill=imgcol(pal['bg']))
    elif name=='IV_INTRUSION':d.rectangle((20,0,48,8),fill=imgcol(pal['bg']));d.rectangle((112,204,132,211),fill=imgcol(pal['bg']))
    else:d.rectangle((60,0,116,8),fill=imgcol(pal['bg']))

def cellxy(cell):return 16+(cell%8)*16,10+(cell//8)*32

def room_scene(r,frame=0,mode='A_FRACTURED_BOUNDARY',presence_override=None,event=None,elapsed=0,death=None,finale=None,visible_hazard=True,phase_force=None,hazard_same_pf_color=False):
 pal=colors[r['act']]; im=Image.new('RGB',(160,212),imgcol(pal['bg'])); border(im,pal,frame,event,elapsed)
 # Fixed original forest from actual published source; deliberately no new obstacle cells.
 for cell in r['map']['trees']:
  x,y=cellxy(cell)
  pat=TERR['tree_first'] if (cell%4)<2 else TERR['tree_second']
  # Source nibble itself is 4 groups ×4 color-clocks; art-only, no native PF row order claim.
  for yy,line in enumerate(pat):
   for b,ch in enumerate(line):
    if ch=='#':ImageDraw.Draw(im).rectangle((x+b*4,y+2+yy,x+b*4+3,y+2+yy),fill=imgcol(pal['forest'] if (cell%4)<2 else pal['forest_alt']))
 # Game green/gray CLRUPF stone window model, not native proof.
 sc=r['map']['stone']; sx,sy=cellxy(sc)
 sk=TERR.get('stone_first') or TERR.get('stone')
 for yy,line in enumerate(sk):
  for b,ch in enumerate(line):
   if ch=='#':ImageDraw.Draw(im).rectangle((sx+b*4,sy+2+yy,sx+b*4+3,sy+2+yy),fill=imgcol(pal['stone']))
 # Source-only representation: hazard is not blocker, never changing tree/stone/logic, no flare.
 if visible_hazard:
  hx,hy=cellxy(r['hazard_cell']);hm=masks[mode][(frame//16 if phase_force is None else phase_force)%2]
  draw=ImageDraw.Draw(im)
  # Physical direct 4-bit per cell, not a fictional 16bit shape.
  for yy,n in enumerate(hm):
   for b in range(4):
    if n & (8>>b):
     # Use PF color proposed as theoretical target; native cannot assign freely.
     draw.rectangle((hx+b*4,hy+2+yy,hx+b*4+3,hy+2+yy),fill=imgcol(pal['forest'] if hazard_same_pf_color else pal['hazard']))
 # Important: black P1 may occupy the same hazard cell. Hazard retains boundary rails outside sprite.
 pres=r['map']['hunter'] if presence_override is None else presence_override
 px,py=cellxy(pres);place_obj(im,SPR[shade_key(r['map']['heading'])],(0,0,0),px+4,py+1)
 oc=r['map']['owl'];ox,oy=cellxy(oc)
 if death is None:
  place_obj(im,SPR[['OwlMask','OwlMask1','OwlMask2'][(frame//8)%3]],imgcol(pal['owl']),ox+4,oy+1)
 elif death<8:
  place_obj(im,SPR['OwlMask1'],imgcol(pal['owl']),ox+4+(1 if (death//4)%2 else -1),oy+1)
 elif death<20:
  # U3 original not modified, separate derived disintegration data, clipped to one cell.
  rows=SPR['OwlMask1']; d=ImageDraw.Draw(im)
  for yy,line in enumerate(rows):
   for xx,v in enumerate(line):
    if v=='#' and ((xx*3+yy*5+death)%11)<(20-death):
     x=ox+4+xx+((-2 if yy%2 else 2) if death%4>=2 else 0)
     y=oy+1+yy
     if ox<=x<ox+16 and oy<=y<oy+32:d.point((x,y),fill=imgcol(pal['owl']))
 # death>=20: no owl; frame36 after room restoration separately in animation generation.
 return im

def aspect(im):return im.resize((640,480),resample=Image.Resampling.NEAREST)

def make_sheet(files,output,cols=3,scale=3,labels=None):
 ims=[Image.open(f).convert('RGB') for f in files]
 W=160*scale;H=212*scale+32;rows=math.ceil(len(ims)/cols)
 board=Image.new('RGB',(cols*W,rows*H),(13,21,30));d=ImageDraw.Draw(board)
 for i,im in enumerate(ims):
  x=(i%cols)*W;y=(i//cols)*H
  board.paste(im.resize((160*scale,212*scale),Image.Resampling.NEAREST),(x,y+28));d.text((x+7,y+7),(labels[i] if labels else Path(files[i]).stem),fill=(234,235,222))
 board.save(output)
 return board
for i,r in enumerate(rooms):
 im=room_scene(r);path=P/f"{i+1:02d}_{r['source_id']}_BRISTNING_CELL{r['hazard_cell']:02d}.png";im.save(path)
 aspect(im).save(Q/path.name)
make_sheet(sorted(P.glob('*.png')),T/'FEMTON_RUM_KONTAKTARK.png',cols=5,scale=2,labels=[f"{r['room']:02d} | {r['source_id']} | cell {r['hazard_cell']}" for r in rooms])
for act in (1,2,3):
 rs=[r for r in rooms if r['act']==act]
 make_sheet([next(x for x in P.glob('*.png') if x.name.startswith(f"{r['room']:02d}_")) for r in rs],T/f'AKT_{act}_FEM_RUM.png',cols=5,scale=2)
# compare competing hazard originals in consistent geography
r=rooms[9]
for name in masks:
 for phase in (0,1):room_scene(r,frame=phase*16,mode=name,phase_force=phase).save(O/f"10B34_HAZARD_{name}_PHASE{phase}.png")
make_sheet(sorted(O.glob('10B34_HAZARD_*png')),T/'BRISTNINGEN_TRE_PRINCIPER_TVA_FASER.png',cols=3,scale=3)
# Adversarial P1 centered on hazard, both phases, all rooms, all headings
qa=[]
for r in rooms:
 for h in range(4):
  for phase in range(2):
   im=room_scene(r,phase_force=phase,presence_override=r['hazard_cell'])
   hm=masks['A_FRACTURED_BOUNDARY'][phase]
   hx,hy=cellxy(r['hazard_cell']); p1=SPR[shade_key(h)]
   kept=0
   for y,n in enumerate(hm):
    for b in range(4):
     if n & (8>>b):
      for sub in range(4):
       px=b*4+sub; py=y+2
       overlap=(4<=px<12 and 1<=py<31 and p1[py-1][px-4]=='#')
       if not overlap:kept+=1
   qa.append(dict(room=r['room'],phase=phase,P1_heading=h,remaining_hazard_clock_pixels=kept))
assert min(a['remaining_hazard_clock_pixels'] for a in qa)>=64,min(qa,key=lambda z:z['remaining_hazard_clock_pixels'])
# Full and partial P1-on-rupture adversarial model: 15 rooms × 4 headings × 2 phases
# ×9 horizontal shifts ×5 vertical shifts = 2700 synthetic contrasts.
# P1 remains 8x30 pixels, not a third color and no physical priority simulation.
sweep=[]
for r in rooms:
 for direction in range(4):
  p1=SPR[shade_key(direction)]
  for phase in (0,1):
   hm=masks['A_FRACTURED_BOUNDARY'][phase]
   baseline={(b*4+sub,y+2) for y,n in enumerate(hm) for b in range(4) if n&(8>>b) for sub in range(4)}
   for dx in range(-8,9,2):
    for dy in range(-8,9,4):
     used={(4+xx+dx,1+yy+dy) for yy,line in enumerate(p1) for xx,ch in enumerate(line) if ch=='#'}
     rem=len(baseline-used)
     sweep.append((r['room'],direction,phase,dx,dy,rem))
assert len(sweep)==5400
sweepmin=min(q[-1] for q in sweep)
assert sweepmin>=64,sweepmin
(TS/'P1_MOVING_PARTIAL_AND_FULL_OVERLAP_SWEEP.json').write_text(json.dumps({'method':'bitmap-only P1 overlay, no real TIA-priority/beam/timing evidence','total_cases':len(sweep),'minimum_remaining':sweepmin,'all_at_least_64':True,'worst_witnesses':[list(z) for z in sweep if z[-1]==sweepmin][:10]},ensure_ascii=False,indent=2)+'\n')
(TS/'HAZARD_OVERLAP_QA.json').write_text(json.dumps(qa,indent=2)+'\n')
for idx in (0,9,14):
 r=rooms[idx]
 for phase in (0,1):
  room_scene(r,phase_force=phase,presence_override=r['hazard_cell']).save(O/f"OVERLAP_ROOM{r['room']:02d}_P1ON_HAZARD_PHASE{phase}.png")
# Honest color budget comparison: pale proposal requires a native raster/priority solution;
# same-green alternative fits the existing shared COLUPF assumption but risks confusion.
for rid in (0,9,14):
 r=rooms[rid]
 imcolor=room_scene(r); imgreen=room_scene(r,hazard_same_pf_color=True)
 sheet=Image.new('RGB',(960,636),(14,24,34))
 sheet.paste(imcolor.resize((480,636),Image.Resampling.NEAREST),(0,0))
 sheet.paste(imgreen.resize((480,636),Image.Resampling.NEAREST),(480,0))
 sheet.save(T/f"ROOM{r['room']:02d}_PALE_COLOR_UNQUALIFIED_vs_SHARED_GREEN_PF.png")
# 10B changed hazard only; older 29 preserved in source (display old warning as reference comparison).
r=rooms[9];old=deepcopy(r);old['hazard_cell']=29
im1=room_scene(old);im2=room_scene(r)
make_sheet([],T/'empty.png') if False else None
side=Image.new('RGB',(320,212),(0,0,0));side.paste(im1,(0,0));side.paste(im2,(160,0));aspect(side).save(T/'10B_BEFORE29_AFTER34_SOURCE_ONLY.png') if False else side.resize((960,636),Image.Resampling.NEAREST).save(T/'10B_BEFORE29_AFTER34_SOURCE_ONLY.png')
# 36-frame death, clip center on actual hazard cell (model pose at entry)
deathroom=deepcopy(rooms[10]);deathroom['map']=deepcopy(deathroom['map']);deathroom['map']['owl']=deathroom['hazard_cell']
frames=[]
for f in range(36):
 im=room_scene(deathroom,frame=f,death=f);frames.append(im);im.save(A/f'DEATH_FRAME_{f:02d}.png')
# frame36 resets original room input, included separately
room_scene(rooms[10],0).save(A/'DEATH_FRAME_36_ROOM_RESTORED.png')
frames.append(room_scene(rooms[10],0))
frames[::2][0].save(A/'UGGLANS_UPPLOSNING_36_FRAMES_SOURCE_ONLY.gif',save_all=True,append_images=frames[::2][1:],duration=[34]*18+[80],loop=0,disposal=2,optimize=False)
make_sheet(sorted(A.glob('DEATH_FRAME_*.png'))[::4],T/'DOD_36_FRAMES_STORYBOARD.png',cols=5,scale=2)
# all 8 event animations incl state-preserving tail for nonblocking events
allcue=[]
for r in rooms:
 event=r.get('intrusion')
 if not event:continue
 evt=deepcopy(event);frames=[];dur=evt['frames'];tail={'I_HINT':24,'II_HINT':30,'III_HINT':36}.get(evt['id'],0)
 for f in range(0,dur+tail+1,2):
  im=room_scene(r,frame=0,event=evt,elapsed=f)
  # Locks can crop non-hazard trees while frozen. No active hazard/tree crop on nonblocking cues.
  if evt.get('blocking') and 6<=f<dur-6:
   d=ImageDraw.Draw(im)
   for cell in evt.get('crop_cells',[]):
    if cell in r['map']['trees'] and cell not in [r['hazard_cell'],r['map']['stone'],r['map']['owl'],r['map']['hunter']]:
     xx,yy=cellxy(cell)
     # only selected upper crown samples erased, source-only, restore at end
     for ky in (3,5,7):d.rectangle((xx,yy+ky,xx+15,yy+ky),fill=imgcol(colors[r['act']]['bg']))
  frames.append(im)
 gif=A/f"INTRUSION_{evt['id']}_{r['room']:02d}.gif"
 frames[0].save(gif,save_all=True,append_images=frames[1:],duration=33,loop=0,disposal=2,optimize=False)
 checkpoints=[frames[0],frames[min(5,len(frames)-1)],frames[-1]]
 for i,im in enumerate(checkpoints):im.save(A/f'INTRUSION_{evt["id"]}_{r["room"]:02d}_P{i}.png')
 allcue.append({'room':r['room'],'id':evt['id'],'blocking':evt['blocking'],'contract_frames':dur,'residual_frames':tail,'total_visible_duration_frames':dur+tail,'gif':gif.name})
(TS/'INTRUSION_SEQUENCE_CONTRACTS.json').write_text(json.dumps(allcue,ensure_ascii=False,indent=2)+'\n')
make_sheet([A/f"INTRUSION_{e['id']}_{e['room']:02d}_P1.png" for e in allcue],T/'ATTA_INTRANG_STORYBOARD.png',cols=4,scale=2,labels=[f"{e['id']} / {e['room']:02d}" for e in allcue])
# Coda: source-only 1200 frames at sampled 25 frame intervals; game kernel suspended.
r=rooms[14];coda_frames=[]
coda_stone_pose=deepcopy(r);coda_stone_pose['map']=deepcopy(r['map']);coda_stone_pose['map']['owl']=r['map']['stone']
keys=[(400,72,122),(500,72,122),(600,76,85),(699,80,48),(799,82,34),(899,84,24)]
def interp_owl(f):
 if f<400:return None
 for a,b in zip(keys,keys[1:]):
  if a[0]<=f<=b[0]:
   t=(f-a[0])/(b[0]-a[0]);return (round(a[1]+(b[1]-a[1])*t),round(a[2]+(b[2]-a[2])*t))
 return (84,max(20,24-(f-900)//20))
def finale(f):
 im=room_scene(coda_stone_pose,frame=0);p=colors[3];d=ImageDraw.Draw(im)
 # Settled safe final win: owl is at the gray stone, not at the room start.
 if f<200:
  sx,sy=cellxy(r['map']['stone'])
  light=min(1,(f+2)/110)
  k=(round(60+65*light),round(81+68*light),round(103+60*light))
  if f%3!=0:d.rectangle((sx+1,sy+10,sx+14,sy+26),outline=k,width=1)
 # All additions are concept-only; 160×212 TIA pixel geometry; no active gameplay and no new hazard logic.
 if f>=100:
  gap=min(36,(f-100)//5)
  d.rectangle((80-gap,2,80+gap,9),fill=imgcol(p['bg']))
 if f>=200:
  t=(f-200)/200
  for k in range(min(25,int(t*25))):
   xx=(k*23+f//25*7)%160
   d.line((xx,12+(k*5)%150,xx+3,12+(k*5)%150),fill=imgcol(p['bg']),width=1)
 if 300<=f<400:
  # P1 is no longer an enemy but an undone field: horizontal cuts, not an explosion.
  px,py=cellxy(r['map']['hunter'])
  for line_y in range(py+3,py+32,3):
   if (line_y+f//20)%7<min(5,(f-300)//17):d.line((px+3,line_y,px+12,line_y),fill=imgcol(p['bg']))
 if f>=300:
  # progressive negative blanking of the fixed forest, not addition of a new enemy.
  for y in range(10,202,9):
   for x in range(16,144,14):
    if ((x*3+y*5+f//25)%11)<(min(9,(f-300)//15)):
     d.rectangle((x,y,x+7,y+2),fill=imgcol(p['bg']))
 if f>=400:
  # separate final kernel as HYPOTHESIS: subtract forest across entire picture, horizon at y64.
  strength=min(1,(f-400)/100)
  d.rectangle((16,10,143,201),fill=(17,29+int(9*strength),51+int(15*strength)))
  # stylized horizon opening, bluish gradient along many raster rows but not claimed 6507 safe.
  horizon_y=64
  for y in range(60,130):
   factor=1-abs(y-horizon_y)/70
   col=(23+round(21*factor*strength),38+round(29*factor*strength),69+round(43*factor*strength))
   d.line((16,y,143,y),fill=col)
  d.line((16,horizon_y,143,horizon_y),fill=(60,80,111),width=1)
  # keep U3 unchanged for flight near before derived distant reduction.
  target=interp_owl(f)
  if f<700 and target:
   a,b=target;place_obj(im,SPR[['OwlMask','OwlMask1','OwlMask2'][(f//12)%3]],imgcol(p['owl']),a,b)
  elif 700<=f<900 and target:
   a,b=target;d.polygon([(a-2,b),(a,b-3),(a+2,b),(a,b+3)],fill=(175,174,181))
  elif 900<=f<950:
   x=84;y=24;d.line((x,y,x+1,y),fill=(188,183,181),width=1)
 if 950<=f<1100:
  q=max(0,(1100-f)/150)
  d.point((84,24),fill=(int(100*q)+22,int(120*q)+29,int(134*q)+51))
 if f>=1100:
  im=Image.new('RGB',(160,212),(13,22,34));d=ImageDraw.Draw(im);d.line((16,64,143,64),fill=(28,39,55))
 return im
for f in range(0,1200,25):
 im=finale(f);coda_frames.append(im)
 if f in (0,100,200,300,400,500,600,700,800,900,1000,1100):im.save(T/f'CODA_FRAME_{f:04d}.png')
 coda_frames[-1].save(A/f'CODA_SAMPLE_{f:04d}.png')
coda_frames[0].save(A/'BEFRIELSEN_20_SECONDS_SOURCE_ONLY.gif',save_all=True,append_images=coda_frames[1:],duration=417,loop=0,disposal=2,optimize=False)
make_sheet([T/f'CODA_FRAME_{i:04d}.png' for i in (0,100,200,300,400,500,600,700,800,900,1000,1100)],T/'BEFRIELSEN_12_KEYFRAMES.png',cols=4,scale=2)
# Machine-ready coda 1x anchor keyframes, with separate kernel only suggested.
coda={'length_frames':1200,'source':'pinned campaign coda contract, model-only interpolation','stages':design['coda']['stages'],'anchor_keyframes':keys,'output':'MELLANRUM title only, not YOU WIN','gameplay_suspended':True,'audio_channels':2,'native_kernel':'HYPOTHESIS_NOT_RUN'}
(O/'FINAL_CODA_STORYBOARD_1200.json').write_text(json.dumps(coda,ensure_ascii=False,indent=2)+'\n')
(TS/'GRAPHICS_SUMMARY.json').write_text(json.dumps({'room_count':15,'selected_H':hazards,'source_old_H':[r['original_design_hazard'] for r in rooms],'smallest_P1_overlap_remaining':min(a['remaining_hazard_clock_pixels'] for a in qa),'samples_P1':len(qa),'samples_moving_P1':len(sweep),'minimum_partial_overlaps_remaining':sweepmin,'overlap_threshold_source_only':64,'nonblocking_persistent_cues':3,'blocking_intrusion_cues':5,'death_frames':36,'coda_frames':1200,'all_source_only':True},ensure_ascii=False,indent=2)+'\n')
print('PASS: 15 rooms; 3x2 hazard candidate masks; P1 overlap',len(qa),'min visible',min(a['remaining_hazard_clock_pixels'] for a in qa),'moving',len(sweep),'min',sweepmin,'8 cues, 36 death frames, 1200 coda storyboard')
