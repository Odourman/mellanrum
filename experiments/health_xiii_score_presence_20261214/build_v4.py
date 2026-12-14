from pathlib import Path
import json,shutil,re,subprocess,hashlib,sys
root=Path(__file__).parent;base=root/'base/lab';d=root/'design/data';score=json.loads((d/'score.json').read_text());pres=json.loads((d/'presence.json').read_text());pitch=score['pitch'];pitch['-']={'AUDC':0,'AUDF':0};rooms=score['rooms'];
def byte(label,values):
 return label+':\n'+''.join(' byte '+','.join('$%02x'%x for x in values[i:i+16])+'\n' for i in range(0,len(values),16))
def phase(i,a):
 t=a-pres['onset_ticks'][i]; du=pres['durations_ticks'][i]
 if t<0 or du==0 or (du is not None and t>=du):return 0
 if t<4 or (du is not None and t>=du-4):return 1
 return pres['waves'][i//5][(t+pres['offsets'][i])%32]
books=[[],[]]; pairs=[]; seqs=[]
for i,r in enumerate(rooms):
 q=[]
 for j in range(64):
  z=[]
  for ch in range(2):
   n=r['seq'][ch][j];v=(3 if j%8<2 else 2) if ch==0 else (2 if i<10 else 1);v=v if n!='-' else 0
   release=int(ch==1 and j>0 and n!='-' and r['seq'][1][j-1]==n and r['seq'][1][(j+1)%64]!=n)
   e=(pitch[n]['AUDC'],pitch[n]['AUDF'],v,release)
   if e not in books[ch]:books[ch].append(e)
   z.append(books[ch].index(e))
  t=tuple(z)
  if t not in pairs:pairs.append(t)
  q.append(pairs.index(t))
 seqs.append(q)
print('pair dictionary',len(pairs),'codebooks',list(map(len,books)));assert len(pairs)<=256
data=' align 256\n'+byte('ScorePair0',[p[0] for p in pairs]) +byte('ScorePair1',[p[1] for p in pairs]); data+=' align 64\n'
for i,q in enumerate(seqs):data+=byte('RoomScore'+str(i),q)
for ch,b in enumerate(books):
 for k,n in enumerate('CFVR'):
  if ch==0 and n=='R':continue
  data+=byte('Score'+n+str(ch),[z[k] for z in b])
data+='ScoreLo: byte '+','.join('<RoomScore'+str(i) for i in range(15))+'\nScoreHi: byte '+','.join('>RoomScore'+str(i) for i in range(15))+'\n'
# Precompute noise output byte. Phase code bits 6..7, noise tick bits3..5, frame bits0..2.
noise=pres['noise_profiles']['andning']; noise_codes=[]
for p in range(1,4):
 for k in range(8):
  for f in range(8):
   fr,v,dur=noise[k]
   if (p==1 and k not in (0,1,4,6)) or f>=dur:v=0
   if v and p==3 and k==3 and f<3:v=2
   noise_codes.append(0 if not v else fr|(0x80 if v==2 else 0x20))
data+=byte('BreathCode',noise_codes)
# exact per-room phase wave indexed by room age. Code packs phase, k and act. Inactive phase keeps k=0.
ends=[(x+2 if x is not None and x else 0) if x is not None else 63 for x in pres['durations_ticks']]; arrays={}
for i,e in enumerate(ends):
 arrays[i]=[]
 for a in range(e+1):
  p=phase(i,a);k=(a-pres['onset_ticks'][i]+pres['offsets'][i])%8 if p else 0
  arrays[i].append((p<<6)|(k<<3)|(i//5))
pages=[]
for i,a in sorted(arrays.items(),key=lambda z:-len(z[1])):
 for p in pages:
  if sum(len(arrays[x]) for x in p)+len(a)<=256:p.append(i);break
 else:pages.append([i])
pdata=''
for p in pages:
 pdata+=' align 256\n'
 for i in p:pdata+=byte('PresenceRoom'+str(i),arrays[i])
pdata+='PresenceLo: byte '+','.join('<PresenceRoom'+str(i) for i in range(15))+'\nPresenceHi: byte '+','.join('>PresenceRoom'+str(i) for i in range(15))+'\n'+byte('PresenceEnd',ends)+byte('PresenceNormal',[i//5 for i in range(15)])+' align 256\n'+byte('PresenceBG',[pres['background_registers'][x&3][x>>6] if (x&7)<3 else 0 for x in range(256)])
# Local exact Step optimization: 4-neighbor table, cell-index row/bit. All entries generated from board dimensions.
next_cells=[]
for c in range(48):
 x,y=c%8,c//8
 next_cells.extend([c+1 if x<7 else 255,c+8 if y<5 else 255,c-1 if x else 255,c-8 if y else 255])
stepdata=' align 256\n'+byte('CellNeighbors',next_cells)+byte('Cell4',[c*4 for c in range(48)])+' align 256\n'+byte('CellMask',[1<<(c&7) for c in range(48)])+byte('CellRow',[c>>3 for c in range(48)])
stepcode='''Step:
 ldy origin
 txa
 ora Cell4,y
 tay
 lda CellNeighbors,y
 cmp #$ff
 beq Blocked
 cmp blocker
 IF DAMAGE
 beq ContactBlocked
 ELSE
 beq Blocked
 ENDIF
 tay
 lda CellRow,y
 clc
 adc occIndex
 tax
 lda Occ,x
 and CellMask,y
 bne Blocked
 tya
 rts
 IF DAMAGE
ContactBlocked:
 lda #1
 sta contactFlag
 ENDIF
Blocked:
 lda origin
 rts
'''
# Baseline game logic not changed except exact Step table alternative (only if selected).
for mode in ('music','B','Bplus'):
 out=root/(mode+'_v4');out.mkdir(exist_ok=True)
 for f in base.iterdir():
  if f.suffix in ('.inc','.asm','.json') and f.name not in ('wcet.json','visible_bounds.json'):shutil.copy2(f,out/f.name)
 s=(out/'main.asm').read_text();s=s.replace('musicParity=$b9','musicParity=$b9 ; room age in 8f ticks\npresencePhase=$91 ; origin dead after bank1 logic, read by bank0 audio\naudioBass=$90 ; blocker dead after bank1 logic, audio scratch only')
 if mode!='music':
  s=s.replace(' inc frame\n lda SWCHB',' inc frame\n lda title\n bne PresenceTickDone\n lda frame\n and #7\n bne PresenceTickDone\n ldx map\n lda musicParity\n cmp PresenceEnd,x\n bcc PresenceTickInc\n cpx #12\n bcc PresenceTickDone\n lda #31\n sta musicParity\nPresenceTickInc:\n inc musicParity\nPresenceTickDone:\n lda SWCHB',1)
  s=s.replace('ReturnRender:\n jmp $ffc0','ReturnRender:\n jmp PresencePublish',1)
  s=s.replace(' sta eventCount\n sta deflect\n IF DAMAGE',' sta eventCount\n sta deflect\n sta musicParity\n IF DAMAGE',1)
  pub='''PresencePublish:
 ldx map
 lda effectTimer
 sta candidate
 lda title
 ora deathTimer
 ora contactTimer
 ora won
 bne PresenceProtected
 lda PresenceLo,x
 sta numLo
 lda PresenceHi,x
 sta numHi
 ldy musicParity
 lda (numLo),y
 sta presencePhase
 tax
 cmp #$c0
 bcc PresenceColor
 lda candidate
 bne PresenceColor
 inc candidate
PresenceColor:
 lda PresenceBG,x
 sta harmonicBeat
 jmp $ffc0
PresenceProtected:
 lda #0
 sta presencePhase
 lda PresenceNormal,x
 tax
 jmp PresenceColor
'''
  s=s.replace('LogicEnd:',pub+pdata+'LogicEnd:')
  b=(out/'bank3.inc').read_text().replace(' lda ActBG,y',' lda.w harmonicBeat',1)
  for k,label in enumerate(['TopLByEvent','TopRByEvent','BottomLByEvent','BottomRByEvent']):
   arr=[pres['border_masks_TL_TR_BL_BR'].get(r['id'],[255]*4)[k] for r in rooms]
   b=re.sub(r'^'+label+r': byte .*$',label+': byte '+','.join('$%02x'%x for x in arr),b,flags=re.M)
  (out/'bank3.inc').write_text(b)
  r=(out/'rupture.inc').read_text().replace(' lda effectTimer\n beq BorderEffectDone',' lda candidate\n beq BorderEffectDone',1);(out/'rupture.inc').write_text(r)
 # Step optimization is independently selectable; applied consistently to all comparison ROMs (except music-only control if requested).
 if '--old-step' not in sys.argv:
  s=s[:s.index('Step:\n')]+stepcode+s[s.index('attemptMask=$a7'):];s=s.replace('LogicEnd:',stepdata+'LogicEnd:')
 music=(out/'music_original.inc').read_text();music=music.replace('CampaignAudio:\n lda BassC,x','CampaignAudio:\n lda title\n bne LegacyCampaignAudio\n jmp NewScore\nLegacyCampaignAudio:\n lda BassC,x',1)
 # Original game event paths unreachable after title split: keep title/cue/death/coda & original data, remove dead code.
 a=music.index(' lda title\n beq *+5\n jmp CueNormal',music.index('LegacyCampaignAudio:')); b=music.index('DeathSound:',a);music=music[:a]+' jmp CueNormal\n'+music[b:]
 a=music.index('SilenceCue:');b=music.index('CueNormal:',a);music=music[:a]+music[b:]
 new='''NewScore:
 ldx map
 lda ScoreLo,x
 sta numLo
 lda ScoreHi,x
 sta numHi
 lda musicPage
 and #31
 asl
 ldy musicRem
 cpy #26
 bcs ScoreStepReady
 ora #1
ScoreStepReady:
 tay
 lda (numLo),y
 tax
 lda ScorePair1,x
 sta numDigit
 lda ScorePair0,x
 tax
 lda ScoreC0,x
 sta AUDC0
 lda ScoreF0,x
 sta AUDF0
 lda ScoreV0,x
'''
 if mode!='music':new+=''' ldy presencePhase
 cpy #$c0
 bcc ScoreBassReady
 sec
 sbc #1
ScoreBassReady:
'''
 new+=''' sta harmonicBeat
 sta AUDV0
 lda sound
 beq ScoreEvent
 lda deathTimer
 beq ScoreCue
 jmp DeathSound
ScoreCue:
 lda sfxID
 cmp #11
 bcs ScoreEvent
 jmp CueNormal
ScoreEvent:
 lda effectTimer
 beq ScoreNoEvent
 lda eventFlags
 and #4
 bne ScoreNoEvent
 ldx map
 lda EventSoundLo,x
 sta numLo
 lda EventSoundHi,x
 sta numHi
 ldy effectTimer
 dey
 lda (numLo),y
 tax
 lda ProfileMode,x
 beq ScoreEventCH1
 lda harmonicBeat
 cmp #2
 bcc ScoreEventCH1
 sec
 sbc #1
 sta AUDV0
ScoreEventCH1:
 lda sound
 beq ScoreEventSoundDone
 dec sound
ScoreEventSoundDone:
 lda ProfileV,x
 beq ScoreMelody
 sta AUDV1
 lda ProfileC,x
 sta AUDC1
 lda ProfileF,x
 sta AUDF1
 jmp ClockNext
ScoreNoEvent:
 lda sound
 beq ScoreMelody
 jmp CueNormal
ScoreMelody:
 ldx numDigit
'''
 if mode!='music':
  new+=''' lda presencePhase
 cmp #$40
 bcc ScoreWriteMelody
 lda ScoreV1,x
 beq BreathTry
'''
  if mode=='Bplus':new+=''' lda ScoreR1,x
 beq ScoreWriteMelody
 lda presencePhase
 cmp #$80
 bcc ScoreWriteMelody
 lda musicRem
 cmp #5
 bcc BreathTry
 cmp #26
 bcc ScoreWriteMelody
 cmp #30
 bcs ScoreWriteMelody
'''
  else:new+=' jmp ScoreWriteMelody\n'
  new+='''BreathTry:
 lda presencePhase
 and #$f8
 sta numLo
 lda frame
 and #7
 ora numLo
 tay
 lda BreathCode-64,y
 beq ScoreWriteMelody
 tay
 and #31
 sta AUDF1
 lda #8
 sta AUDC1
 tya
 bmi BreathPeak
 lda #1
 bne BreathWrite
BreathPeak:
 lda #2
BreathWrite:
 sta AUDV1
 jmp ClockNext
'''
 new+='''ScoreWriteMelody:
 lda ScoreC1,x
 sta AUDC1
 lda ScoreF1,x
 sta AUDF1
 lda ScoreV1,x
 sta AUDV1
 jmp ClockNext
'''
 music=('\n'+music+'\n'+new+data).replace('harmonicBeat','audioBass')
 (out/'main.asm').write_text(s);(out/'music_original.inc').write_text(music)
 r=subprocess.run([str(root/'kit/kit/bin/dasm'),'main.asm','-f3','-or3.bin','-lr3.lst','-sr3.sym'],cwd=out,capture_output=True,text=True);(out/'build.log').write_text(r.stdout+r.stderr);print(mode,r.returncode,r.stdout[-800:],r.stderr[-800:]);
 if r.returncode==0:print(hashlib.sha256((out/'r3.bin').read_bytes()).hexdigest())
