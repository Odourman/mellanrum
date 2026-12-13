from pathlib import Path
import json,collections
R=Path(__file__).parent;D=R/'combined';A=json.load(open(R/'art/DATA/ORIGINAL_MUSIC_SCORE_AND_TIA_EVENTS.json')); notes=A['pitch_notes']; E=A['events']; bass=[e for e in E['campaign_3200f_16bars'] if e['ch']==0]; S='''; Laboratory original-score engine, campaign clock independent of resets and modes.
MusicFrame:
 lda musicRem
 bne BeatReady
 lda #50
 sta musicRem
BeatReady:
 ldx musicPage
 lda title
 cmp #2
 bne CampaignAudio
 jmp CodaAudio
CampaignAudio:
 lda BassC,x
 sta AUDC0
 lda BassF,x
 sta AUDF0
 lda BassV,x
 ldy musicRem
 cpy #47
 bcs BassSoft
 cpy #5
 bcs BassReady
BassSoft:
 sec
 sbc #1
BassReady:
 sta AUDV0
 lda #0
 sta AUDV1
 lda title
 bne CueNormal
 lda deathTimer
 bne DeathSound
 lda effectTimer
 beq CueNormal
 lda eventFlags
 and #4
 bne CueNormal
 ldx map
 cpx #12
 beq FmEvent
 lda eventFlags
 and #2
 beq HintSound
 ; Lock: middle interval removes sound; no stale cue replay.
 lda effectTimer
 cmp #13
 bcc LockRestore
 cmp #25
 bcs LockEarly
 lda #0
 sta AUDV0
 beq SilenceCue
LockEarly:
 lda #8
 sta AUDC1
 lda #12
 sta AUDF1
 lda #1
 sta AUDV1
 bne SilenceCue
LockRestore:
 lda #1
 sta AUDV0
 bne SilenceCue
HintSound:
 ; Only peripheral signal; tonal cues stay causal.
 lda AUDPlaceholder
 jmp CueNormal
FmEvent:
 lda effectTimer
 cmp #37
 bcs SilenceCue
 cmp #13
 bcc FmTail
 lda #1
 sta AUDC0
 lda #23
 sta AUDF0
 lda #2
 sta AUDV0
 lda #12
 sta AUDC1
 lda effectTimer
 cmp #21
 bcc FmC
 lda #24
 bne FmNote
FmC:
 lda #19
FmNote:
 sta AUDF1
 lda #2
 sta AUDV1
 bne SilenceCue
FmTail:
 cmp #7
 bcc LockRestore
 lda #0
 sta AUDV0
 beq SilenceCue
DeathSound:
 lda sound
 beq ClockNext
 lda #8
 sta AUDC1
 lda #12
 sta AUDF1
 lda #2
 sta AUDV1
 dec sound
 jmp ClockNext
SilenceCue:
 lda #0
 sta sound
 jmp ClockNext
CueNormal:
 lda sound
 beq ClockNext
 lda musicPage
 lsr
 lsr
 tax
 lda sfxID
 and #1
 beq CueFirst
 lda CueAltC,x
 sta AUDC1
 lda CueAltF,x
 bne CueNote
CueFirst:
 lda CueC,x
 sta AUDC1
 lda CueF,x
CueNote:
 sta AUDF1
 lda #2
 ldy sound
 cpy #3
 bcs CueVol
 lda #1
CueVol:
 sta AUDV1
 dec sound
ClockNext:
 dec musicRem
 bne MusicReturn
 inc musicPage
 lda musicPage
 and #63
 sta musicPage
MusicReturn:
 jmp $ffd0
CodaAudio:
 ; Mode-specific RAM overlays: no game death/contact/event state live in CODA.
 lda codaHi
 cmp #>1200
 bne CodaAudioContinue
 lda codaLo
 cmp #<1200
 bne CodaAudioContinue
 lda #0
 sta deathTimer
 sta contactTimer
 sta eventCount
 sta deflect
CodaAudioContinue:
 ldx deathTimer
 lda contactTimer
 bne Coda0Ready
 lda C0Len,x
 sta contactTimer
Coda0Ready:
 lda C0C,x
 sta AUDC0
 lda C0F,x
 sta AUDF0
 lda C0V,x
 sta AUDV0
 dec contactTimer
 bne Coda1
 inc deathTimer
Coda1:
 ldx eventCount
 lda deflect
 bne Coda1Ready
 lda C1Len,x
 sta deflect
Coda1Ready:
 lda C1C,x
 sta AUDC1
 lda C1F,x
 sta AUDF1
 lda C1V,x
 sta AUDV1
 dec deflect
 bne CodaAudioEnd
 inc eventCount
CodaAudioEnd:
 jmp ClockNext
'''.replace(' lda AUDPlaceholder\n','')
# Note selection: first and second allowed consonance, actual causal cues. Source defines event/notes, exact TIA envelope remains lab quantization.
def table(n,v):return n+':\n'+''.join(' byte '+','.join(str(z) for z in v[i:i+16])+'\n' for i in range(0,len(v),16))
for k,n in [('AUDC','BassC'),('AUDF','BassF'),('AUDV','BassV')]:S+=table(n,[e[k] for e in bass])
for j,tag in [(0,''),(1,'Alt')]:
 for key,k in [('AUDC','C'),('AUDF','F')]:S+=table('Cue'+tag+k,[notes[b['CH1_allowed_consonant_notes'][j]][key] for b in A['score']])
expected={}
for ch in (0,1):
 frames=[(0,0,0)]*1200
 for e in E['coda_1200f_6bars']:
  if e['ch']!=ch:continue
  for f in range(e['start_frame'],min(1100,e['end_frame'])):
   # quantized envelope: 4-frame edge ramp + final 65-frame fade, explicit integer volumes
   v=round(e['AUDV']*min(1,(f-e['start_frame'])/4,(e['end_frame']-1-f)/4)*min(1,(1100-f)/65));frames[f]=(e['AUDC'],e['AUDF'],max(0,v))
 r=[]
 for val in frames:
  if r and r[-1][1]==val and r[-1][0]<255:r[-1][0]+=1
  else:r.append([1,val])
 for k,vals in [('Len',[n for n,_ in r]),('C',[v[0] for _,v in r]),('F',[v[1] for _,v in r]),('V',[v[2] for _,v in r])]:S+=table(f'C{ch}'+k,vals)
 expected[str(ch)]={'segments':r,'frames':frames};print('coda',ch,len(r),'segments')
S=S.replace(" bne CueNormal\n"," beq *+5\n jmp CueNormal\n").replace(" beq CueNormal\n"," bne *+5\n jmp CueNormal\n")
(D/'music_original.inc').write_text(S);(D/'audio_expected.json').write_text(json.dumps(expected));p=(D/'r3.asm').read_text().replace('include "music_b.inc"','include "music_original.inc"');(D/'r3.asm').write_text(p)
# Dedicated coda kernel with no board state mutation; first 400f use old scene anchor, then own bank2 kernel.
p=(D/'prep.inc').read_text();i=p.index(' ; R3 HTML');j=p.index('CodaStageReady:',i);p=p[:i]+''' ; 1200..1001: settled field; 1000..801: fading field; 800..1: separate kernel.
 lda codaHi
 cmp #>801
 bcc CodaOtherKernel
 bne CodaFirstScene
 lda codaLo
 cmp #<801
 bcc CodaOtherKernel
CodaFirstScene:
 lda codaHi
 cmp #>1001
 bcc CodaSecondScene
 bne CodaStageReady
 lda codaLo
 cmp #<1001
 bcs CodaStageReady
CodaSecondScene:
 inc codaStage
 jmp CodaStageReady
CodaOtherKernel:
 jmp LiberationKernel
'''+p[j:];p=p.replace(' include "text_g.inc"',' include "text_g.inc"\n include "liberation.inc"');(D/'prep.inc').write_text(p)
L='''; Dedicated bank2 CODA only. Same 212 visible lines and standard F6 gateway.
LiberationKernel:
 lda #0
 sta ENAM0
 sta ENAM1
 sta GRP0
 sta GRP1
 sta PF0
 sta PF1
 sta PF2
 sta NUSIZ0
 sta NUSIZ1
 sta CTRLPF
 sta COLUP1
 sta COLUBK
 sta COLUPF
 lda #$0e
 sta COLUP0
 lda codaHi
 cmp #>401
 bcc LiberationPoint
 bne LiberationFly
 lda codaLo
 cmp #<401
 bcc LiberationPoint
LiberationFly:
 ; elapsed since frame400, divided by 8; position rises ~1.5 lines/step.
 lda #<800
 sec
 sbc codaLo
 sta posElapsed
 lda #>800
 sbc codaHi
 lsr
 ror posElapsed
 lsr
 ror posElapsed
 lsr
 ror posElapsed
 lda posElapsed
 lsr
 clc
 adc posElapsed
 sta posY
 lda #122
 sec
 sbc posY
 sta owly
 lda posElapsed
 lsr
 lsr
 lsr
 clc
 adc #76
 sta ox
 lda #0
 sta codaStage
 beq LiberationPosition
LiberationPoint:
 lda #48
 sta owly
 lda #84
 sta ox
 lda #1
 sta codaStage
 lda codaHi
 bne LiberationPosition
 lda codaLo
 cmp #101
 bcs LiberationPosition
 lda #2
 sta codaStage
LiberationPosition:
 lda ox
 sec
 sta WSYNC
LibCoarse:
 sbc #15
 bcs LibCoarse
 eor #7
 asl
 asl
 asl
 asl
 sta HMP0
 sta RESP0
 sta WSYNC
 sta HMOVE
LibWait:
 lda INTIM
 bne LibWait
 ldy #0
 sta WSYNC
 lda #0
 sta VBLANK
 jmp LibLineBody
LibLine:
 sta WSYNC
LibLineBody:
 lda codaStage
 cmp #2
 bcs LibBlack
 cmp #1
 beq LibDot
 ; gentle two-tone horizon, no bitmap or extra RAM
 lda #$a2
 cpy #145
 bcc LibSky
 lda #$82
LibSky:
 sta COLUBK
 tya
 sec
 sbc owly
 cmp #30
 bcs LibBlank
 tax
 lda LibOwl,x
 jmp LibDraw
LibDot:
 tya
 cmp owly
 bne LibBlank
 lda #$18
 bne LibDraw
LibBlack:
 lda #0
 sta COLUBK
LibBlank:
 lda #0
LibDraw:
 sta GRP0
 iny
 cpy #212
 bne LibLine
 sta WSYNC
 lda #2
 sta VBLANK
 lda #0
 sta GRP0
 sta COLUBK
 lda #27
 sta TIM64T
 jmp $ffb0
'''
g=json.load(open(R/'art/DATA/GRAPHICS_EXACT_SOURCE_ONLY.json')); mask=[int(''.join('1' if c=='#' else '0' for c in r),2) for r in g['owl_source_control_exact_3x30_binary_strings'][0]]; L+=table('LibOwl',mask);(D/'liberation.inc').write_text(L)
