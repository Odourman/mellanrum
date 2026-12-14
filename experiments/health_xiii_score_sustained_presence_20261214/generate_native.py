from pathlib import Path
import json,shutil,re,sys
R=Path(__file__).parent; d=json.loads((R/'design/data/score.json').read_text());p=json.loads((R/'design/data/presence.json').read_text());rooms=d['rooms'];pitch=d['pitch'];pairs=sorted({(a,b) for r in rooms for a,b in zip(*r['seq'])});assert len(pairs)==62

def table(name,values):
 return name+':\n'+''.join(' byte '+','.join(str(v) for v in values[i:i+16])+'\n' for i in range(0,len(values),16))
def insert(s,needle,new):
 assert s.count(needle)==1,(needle,s.count(needle));return s.replace(needle,new)

def generate(mode):
 out=R/mode;out.mkdir(exist_ok=True)
 for x in (R/'base').iterdir():
  if x.suffix in ('.asm','.inc','.json') and x.name not in ('wcet.json','visible_bounds.json'):shutil.copy2(x,out/x.name)
 f=out/'music_original.inc';s=f.read_text();s=insert(s,'CampaignAudio:\n','CampaignAudio:\n lda title\n bne LegacyCampaignAudio\n jmp RoomScore\nLegacyCampaignAudio:\n')
 if mode!='music_only':s=s.replace('sta harmonicBeat','sta numLo').replace('lda harmonicBeat','lda numLo')
 # Leave the entire old path and original tables unchanged in behavior. Play path only.
 a='''
RoomScore:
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
 sta numDigit
 and #127
 tax
 lda PairC0,x
 sta AUDC0
 lda PairF0,x
 sta AUDF0
 lda musicPage
 and #3
 bne ScoreBassWeak
 lda #3
 bne ScoreBassReady
ScoreBassWeak:
 lda #2
ScoreBassReady:
'''
 if mode!='music_only':a+='''
 ldy candidate
 tya
 and #3
 cmp #3
 bne ScoreNoPhaseDuck
 lda musicPage
 and #3
 bne ScorePhaseWeak
 lda #2
 bne ScoreNoPhaseDuckStore
ScorePhaseWeak:
 lda #1
 bne ScoreNoPhaseDuckStore
ScoreNoPhaseDuck:
 lda musicPage
 and #3
 bne ScorePhaseNormalWeak
 lda #3
 bne ScoreNoPhaseDuckStore
ScorePhaseNormalWeak:
 lda #2
ScoreNoPhaseDuckStore:
'''
 # above phase volume can be much shorter: preserve A via Y? X pair; use numLo store then check phase; use DEC zp.
 if mode!='music_only':
  a=a[:a.index(' ldy candidate')]+''' sta numLo
 lda candidate
 and #96
 cmp #96
 bne ScoreNoPhaseDuck
 dec numLo
ScoreNoPhaseDuck:
 lda numLo
'''
 a+='''
 sta numLo
 sta AUDV0
 lda deathTimer
 beq ScoreNotDeath
 lda #0
 sta AUDV1
 jmp DeathSound
ScoreNotDeath:
 lda effectTimer
 beq ScoreNoEvent
 lda eventFlags
 and #4
 bne ScoreNoEvent
 ; original short-event table only. Preserve the score pair index in Y-free scratch.
 stx numDigit+0 ; replaced below by saving pair code without losing release flag
 ldx map
 lda EventSoundLo,x
 sta numHi
 lda EventSoundHi,x
 sta harmonicBeat
 ldy effectTimer
 dey
 lda (numHi),y
 tax
 lda ProfileMode,x
 beq ScoreEventNoDuck
 lda numLo
 cmp #2
 bcc ScoreEventNoDuck
 sbc #1
 sta AUDV0
ScoreEventNoDuck:
 lda sound
 beq ScoreEventNoCue
 lda sfxID
 cmp #11
 bne ScoreCueJump
 lda #0
 sta sound
ScoreEventNoCue:
 lda ProfileV,x
 beq ScoreEventMelody
 sta AUDV1
 lda ProfileC,x
 sta AUDC1
 lda ProfileF,x
 sta AUDF1
 jmp ClockNext
ScoreCueJump:
 jmp CueNormal
ScoreEventMelody:
 ldx numDigit
 jmp ScoreMelody
ScoreNoEvent:
 lda sound
 beq ScoreMelody
 jmp CueNormal
ScoreMelody:
 lda PairC1,x
 sta AUDC1
 lda PairF1,x
 sta AUDF1
 lda PairC1,x
 beq ScoreRest
 ldy map
 cpy #10
 bcs ScoreMelodyLow
 lda #2
 bne ScoreMelodyVol
ScoreMelodyLow:
 lda #1
ScoreMelodyVol:
 sta AUDV1
'''
 # numHi/ harmonicBeat not contiguous? numHi=$be, numDigit=$bf. use numLo,numHi pointer but numLo volume live. Need use temporary overlay dead at audio: posCell etc numLo/Hi, numDigit. Use $95 (oldShade is live), no. $94 harmonicBeat is live BG in B; can't overwrite it. Use existing scratch e.g row=$9a, optr=$9b/9c dead before bank2 prep; title modes separate. Use optr as pointer (dead between frames). Keep numDigit packed id.
 a=a.replace(' stx numDigit+0 ; replaced below by saving pair code without losing release flag\n','').replace(' sta numHi\n lda EventSoundHi,x\n sta harmonicBeat',' sta optr\n lda EventSoundHi,x\n sta optr+1').replace(' lda (numHi),y',' lda (optr),y').replace(' ldx numDigit\n jmp ScoreMelody',' lda numDigit\n and #127\n tax\n jmp ScoreMelody')
 if mode=='Bplus':a+='''
 bit numDigit
 bpl ScoreClock
 lda candidate
 and #64
 beq ScoreClock
 lda musicRem
 cmp #5
 bcc ScoreNoise
 cmp #26
 bcc ScoreClock
 cmp #30
 bcc ScoreNoise
 bcs ScoreClock
'''
 else:a+=' jmp ClockNext\n'
 a+='ScoreRest:\n lda #0\n sta AUDV1\n'
 if mode!='music_only':a+='''
ScoreNoise:
 lda candidate
 and #96
 beq ScoreClock
 lda candidate
 and #124
 asl
 sta numLo
 lda frame
 and #7
 ora numLo
 tax
 lda NoisePacked,x
 beq ScoreClock
 tax
 and #31
 sta AUDF1
 lda #8
 sta AUDC1
 txa
 bmi ScoreNoiseTwo
 lda #1
 bne ScoreNoiseVol
ScoreNoiseTwo:
 lda #2
ScoreNoiseVol:
 sta AUDV1
ScoreClock:
 jmp ClockNext
'''
 else:a+=' jmp ClockNext\n'
 # Avoid old CueNormal for sfx11 on tail? old tail uses CueNormal. Preserve.
 a+= '\n'+table('PairC0',[pitch[x]['AUDC'] for x,y in pairs])+table('PairF0',[pitch[x]['AUDF'] for x,y in pairs])+table('PairC1',[pitch[y]['AUDC'] for x,y in pairs])+table('PairF1',[pitch[y]['AUDF'] for x,y in pairs]);
 if mode!='music_only':
  noise=[]
  for ph in range(4):
   for k,(fr,v,g) in enumerate(p['noise_profiles']['andning']):
    for sub in range(8):
     on=ph and (ph!=1 or k in (0,1,4,6)) and sub<g
     noise.append(fr|64|(128 if ph==3 and k==3 and sub<3 else 0) if on else 0)
  a+=' align 256\n'+table('NoisePacked',noise)
 # align each 64-byte row on 64-boundary; per-table indexing no crossing.
 a+=table('ScoreLo',[f'<Score{i}' for i in range(15)])+table('ScoreHi',[f'>Score{i}' for i in range(15)])+' align 64\n'
 for i,r in enumerate(rooms):
  seq=r['seq'][1];v=[]
  for j,(n,m) in enumerate(zip(*r['seq'])):
   release=mode=='Bplus' and j>0 and seq[j-1]==m and seq[(j+1)%64]!=m
   v.append(pairs.index((n,m))|(128 if release else 0))
  a+=table('Score'+str(i),v)
 f.write_text(s+'\n'+a)
 if mode=='music_only':return
 f=out/'main.asm';s=f.read_text();s=insert(s,'ReturnRender:\n jmp $ffc0','ReturnRender:\n jmp PresencePublish');s=insert(s,' sta eventCount\n sta deflect\n IF DAMAGE',' sta eventCount\n sta deflect\n sta musicParity\n IF DAMAGE');
 a='''
; Only after bank1 logic has finished using candidate. Bank2 never reads/writes 8F or 94.
; candidate: bit7 = old effect or phase3, bits5..6 phase, bits2..4 noise tick, bits0..1 act; harmonicBeat = COLUBK.
PresencePublish:
 ldx map
 lda title
 ora deathTimer
 ora contactTimer
 ora won
 bne PresenceProtected
 lda frame
 and #7
 bne PresenceAgeReady
 lda musicParity
 cmp PresenceLimit,x
 bcc PresenceInc
 cmp #255
 bne PresenceAgeReady
 lda #32
 sta musicParity
 bne PresenceAgeReady
PresenceInc:
 inc musicParity
PresenceAgeReady:
 lda PresenceLo,x
 sta numLo
 lda PresenceHi,x
 sta numHi
 ldy musicParity
 lda (numLo),y
 jmp PresenceSet
PresenceProtected:
 lda PresenceBase,x
PresenceSet:
 sta candidate
 and #127
 tax
 lda PresenceBG,x
 sta harmonicBeat
 lda effectTimer
 beq PresenceReturn
 lda candidate
 ora #128
 sta candidate
PresenceReturn:
 jmp $ffc0
'''
 a+=table('PresenceLimit',[(z+2 if z else 0) if z is not None else 255 for z in p['durations_ticks']])+table('PresenceBase',[i//5 for i in range(15)])+table('PresenceBG',[p['background_registers'][v&3][(v>>5)&3] if v&3<3 else 0 for v in range(128)])+table('PresenceLo',[f'<Presence{i}' for i in range(15)])+table('PresenceHi',[f'>Presence{i}' for i in range(15)])
 for i,dur in enumerate(p['durations_ticks']):
  vals=[]
  for age in range(256 if dur is None else dur+3 if dur else 1):
   t=age-p['onset_ticks'][i];ph=0
   if dur!=0 and t>=0 and (dur is None or t<dur):ph=1 if t<4 or dur is not None and t>=dur-4 else p['waves'][i//5][(t+p['offsets'][i])%32]
   vals.append(i//5+(ph<<5)+(((t+p['offsets'][i])&7)<<2)+(128 if ph==3 else 0))
  a+=table('Presence'+str(i),vals)
 # Local overscan hot-path optimization; retain original occupancy map, hazard checks and caller semantics.
 step_start=s.index('Step:\n');step_end=s.index('attemptMask=$a7',step_start)
 s=s[:step_start]+'''Step:
 lda StepDirBase,x
 clc
 adc origin
 tax
 lda StepNext,x
 cmp origin
 beq Blocked
 cmp blocker
 IF DAMAGE
 beq ContactBlocked
 ELSE
 beq Blocked
 ENDIF
 sta candidate
 tax
 lda StepMask,x
 sta attemptMask
 lda StepRow,x
 clc
 adc occIndex
 tax
 lda Occ,x
 and attemptMask
 bne Blocked
 lda candidate
 rts
 IF DAMAGE
ContactBlocked:
 lda #1
 sta contactFlag
 ENDIF
Blocked:
 lda origin
 rts
'''+s[step_end:]
 a+=table('StepDirBase',[0,48,96,144])+table('StepNext',[((c+delta) if (c%8<7 if d==0 else c<40 if d==1 else c%8>0 if d==2 else c>=8) else c) for d,delta in enumerate([1,8,-1,-8]) for c in range(48)])+table('StepMask',[1<<(c%8) for c in range(48)])+table('StepRow',[c//8 for c in range(48)])
 s=insert(s,'LogicEnd:',a+'\nLogicEnd:');f.write_text(s)
 f=out/'bank3.inc';s=f.read_text();s=insert(s,' lda ActBG,y',' lda.w harmonicBeat'); # preserve addresses, 3 bytes/4 cycles
 for label,k in [('TopLByEvent',0),('TopRByEvent',1),('BottomLByEvent',2),('BottomRByEvent',3)]:
  v=[p['border_masks_TL_TR_BL_BR'].get(r['id'],[255]*4)[k] for r in rooms];s=re.sub(r'^'+label+r': byte .*$',label+': byte '+','.join(f'${z:02x}' for z in v),s,flags=re.M)
 f.write_text(s)
 f=out/'rupture.inc';s=f.read_text();s=insert(s,' lda effectTimer\n beq BorderEffectDone\n jmp UnseenActive',' lda candidate\n bpl BorderEffectDone\n jmp UnseenActive');
 # low nibble marks all selected masks for protected restore, high bit original latch preserved
 m=re.search(r'^UnseenProtectedRestoreBits: byte (.*)$',s,re.M);old=[int(x[1:],16) for x in m[1].split(',')];new=old.copy(); new[2]|=8; new[3]|=4; new[4]|=2; new[6]|=2; new[8]|=8;s=s.replace(m[0],'UnseenProtectedRestoreBits: byte '+','.join(f'${v:02x}' for v in new));f.write_text(s)
for mode in ('music_only','B','Bplus'):generate(mode)
