from pathlib import Path
import json,re,shutil
R=Path(__file__).parent; D=R/'combined'; orig=R/'rupture'; x=json.load(open(R/'oracle/inputs/FINAL_CAMPAIGN_DESIGN.json')); S=(orig/'r3.asm').read_text();
S=S.replace('armed=$b1','deathTimer=$ab\ncontactTimer=$ac\neffectTimer=$ad\neventFlags=$ae ; bit0 latch, bit1 lock, bit2 tail\neventCount=$af\ndeflect=$b0\nrayTime=$b2\narmed=$b1')
S=S.replace('CheckReveal:\n IF DAMAGE','CheckReveal:\n lda title\n bne CheckRevealOther\n jmp GamePriority\nCheckRevealOther:\n IF DAMAGE')
# coda and reveal ignore fresh fire and direction entirely; set previous input, no Tick.
S=S.replace('bne IgnoreInput\n lda #1\n sta title\n jmp Disarm\nCheckReveal:', 'beq CodaFinished\n jmp IgnoreInput\nCodaFinished:\n lda #1\n sta title\n jmp Disarm\nCheckReveal:')
S=S.replace('StartRoom:\n lda #0\n sta title','StartRoom:\n lda #0\n sta eventFlags\n sta title')
# reset already zeroes eventFlags through editDigits+3
S=S.replace('Restart:\n jsr LoadRoom','Restart:\n lda eventFlags\n and #1\n sta eventFlags\n jsr LoadRoom')
# override command/settle, keep same step and position timing.
a=S.index('Command:\n');b=S.index('SetOwlPhase:',a)
S=S[:a]+'''GamePriority:
 lda deathTimer
 beq CheckContact
 dec deathTimer
 bne PriorityIgnore
 jmp Restart
CheckContact:
 lda contactTimer
 beq CheckEffect
 dec contactTimer
 bne CheckEffect
 dec phase
 lda #36
 sta deathTimer
 lda eventFlags
 and #1
 sta eventFlags
 lda #0
 sta effectTimer
 sta armed
 lda #10
 sta sfxID
 lda #11
 sta sound
 jmp PriorityIgnore
CheckEffect:
 lda eventFlags
 and #2
 bne LockTick
 lda effectTimer
 beq NormalInput
 dec effectTimer
 bne NormalInput
 lda eventFlags
 and #1
 sta eventFlags
NormalInput:
 jmp CheckArmed
LockTick:
 lda armed
 beq LockCount
 lda fireprev
 beq LockCount
 lda prevFire
 bne LockCount
 jmp Restart
LockCount:
 dec effectTimer
 bne LockStill
 lda eventFlags
 and #1
 sta eventFlags
 lda #0
 sta armed
 jmp PriorityIgnore
LockStill:
 lda fireprev
 bne PriorityIgnore
 lda injoy
 cmp #$f0
 bne PriorityIgnore
 lda #1
 sta armed
PriorityIgnore:
 lda injoy
 sta joyprev
 jmp ReturnRender
Command:
 stx moveDir
 lda #0
 sta rayTime
 sta contactTimer
 lda owl
 sta origin
 lda shade
 sta oldShade
 sta blocker
 lda heading
 sta oldHeading
SlideLoop:
 ldx moveDir
 jsr Step
 cmp origin
 beq SlideDone
 sta origin
 ldx map
 cmp HazardCell,x
 beq FatalLaunch
 ldx moveDir
 lda rayTime
 clc
 adc TravelSpan,x
 sta rayTime
 jmp SlideLoop
FatalLaunch:
 sta owl
 ldx moveDir
 lda rayTime
 clc
 adc TravelHalf,x
 sta contactTimer
 jmp StartAnim
SlideDone:
 cmp owl
 bne Valid
 lda #1
 sta sfxID
 lda #6
 sta sound
 jmp ReturnRender
Valid:
 sta owl
StartAnim:
 lda effectTimer
 beq NoTail
 lda eventFlags
 and #6
 bne NoTail
 ldx map
 lda EventTail,x
 sta effectTimer
 lda eventFlags
 ora #4
 sta eventFlags
NoTail:
 lda #1
 sta busy
 jsr SetOwlPhase
 lda #0
 sta sfxID
 lda #6
 sta sound
 jmp ReturnRender
Tick:
 lda title
 bne TickReturn
 lda busy
 beq TickReturn
 dec phase
 bne TickReturn
 lda busy
 cmp #1
 bne ShadeDone
 lda renderOwl
 cmp owl
 beq OwlDone
 ldx moveDir
 clc
 adc Delta,x
 sta renderOwl
 jsr SetOwlPhase
TickReturn:
 jmp ReturnRender
; patrol with and without owl. Only actual constructive deflection triggers.
OwlDone:
 lda #$ff
 sta blocker
 jsr Patrol
 sta rayTime
 stx deflect
 lda owl
 sta blocker
 jsr Patrol
 sta shade
 stx heading
 cmp rayTime
 bne Deflected
 cpx deflect
 bne Deflected
 lda #0
 beq DeflectReady
Deflected:
 lda #1
DeflectReady:
 sta deflect
 inc busy
 lda shade
 sta renderShade
 lda heading
 sta renderHeading
 lda #11
 sta phase
 lda heading
 cmp oldHeading
 beq StraightCue
 lda #3
 sta sfxID
 lda #5
 bne ShadeCue
StraightCue:
 lda #2
 sta sfxID
 lda #6
ShadeCue:
 sta sound
 jmp ReturnRender
Patrol:
 lda shade
 sta origin
 lda heading
 sta animDir
 lda #4
 sta attempt
Hunt:
 ldx animDir
 jsr Step
 cmp shade
 bne HuntMoved
 inc animDir
 lda animDir
 and #3
 sta animDir
 dec attempt
 bne Hunt
 lda shade
 ldx heading
 rts
HuntMoved:
 ldx animDir
 rts
ShadeDone:
 lda #0
 sta busy
 lda #4
 sta sfxID
 sta sound
 lda owl
 cmp stone
 beq WinSettled
 ldx map
 lda EventKind,x
 beq ReturnRender
 cmp #2
 bne CheckDeflect
 lda eventCount
 cmp EventThreshold,x
 bcs TriggerCheck
 inc eventCount
 lda eventCount
 cmp EventThreshold,x
 bcc ReturnRender
 bcs TriggerCheck
CheckDeflect:
 lda deflect
 beq ReturnRender
TriggerCheck:
 lda eventFlags
 and #1
 bne ReturnRender
 lda EventFlags,x
 sta eventFlags
 lda EventFrames,x
 sta effectTimer
 lda #11
 sta sfxID
 lda #11
 sta sound
 lda eventFlags
 and #2
 beq ReturnRender
 lda #0
 sta armed
 jmp ReturnRender
WinSettled:
 inc won
 lda #0
 sta effectTimer
 sta armed
 lda eventFlags
 and #1
 sta eventFlags
 lda #5
 sta sfxID
 lda #14
 sta sound
 lda slot
 cmp #14
 beq BeginCoda
 lda #30
 sta winView
 lda #5
 sta title
 jmp ReturnRender
BeginCoda:
 lda #2
 sta title
 lda #<1200
 sta codaLo
 lda #>1200
 sta codaHi
ReturnRender:
 jmp $ffc0
TravelSpan: byte 4,8,4,8
TravelHalf: byte 2,4,2,4
'''+S[b:]
for name,vs in [('HazardCell',[v['hazard_cell'] for v in x['rooms']]),('EventKind',[0 if not v['intrusion'] else 2 if v['intrusion']['trigger']=='settled_count' else 1 for v in x['rooms']]),('EventThreshold',[0 if not v['intrusion'] else v['intrusion']['threshold'] for v in x['rooms']]),('EventFrames',[0 if not v['intrusion'] else v['intrusion']['frames'] for v in x['rooms']]),('EventFlags',[3 if v['intrusion'] and v['intrusion']['blocking'] else 1 for v in x['rooms']]),('EventTail',[12 if i==5 else 14 if i==7 else 16 if i==9 else 0 for i in range(15)])]:S=S.replace('JoyTable: byte',name+': byte '+','.join(map(str,vs))+'\nJoyTable: byte')
S=S.replace(' sta sound\n IF DAMAGE\n sta warnFlag',' sta sound\n sta deathTimer\n sta contactTimer\n sta effectTimer\n sta eventCount\n sta deflect\n IF DAMAGE\n sta warnFlag');
# distant branches to ReturnRender and CheckArmed must use trampolines (DASM errors will identify).
S=S.replace(' beq ReturnRender\n',' bne *+5\n jmp ReturnRender\n').replace(' bne ReturnRender\n',' beq *+5\n jmp ReturnRender\n').replace(' bcc ReturnRender\n',' bcs *+5\n jmp ReturnRender\n')
S=S.replace(" bne ShadeDone\n"," beq *+5\n jmp ShadeDone\n")
(D/'r3.asm').write_text(S)
# Hide after first 20f and use authentic fragment frame 14, shear in first 8f by +-1 clock.
P=(orig/'prep.inc').read_text().replace('OwlMaskReady:\n tax','''OwlMaskReady:
 ldx title
 bne OwlDeathReady
 ldx deathTimer
 beq OwlDeathReady
 cpx #29
 bcs OwlDeathShear
 cpx #17
 bcc OwlDeathHidden
 lda #3
 bne OwlDeathReady
OwlDeathShear:
 txa
 and #1
 clc
 adc ox
 sta ox
 lda #0
 beq OwlDeathReady
OwlDeathHidden:
 lda #$ff
 sta owly
 lda #0
OwlDeathReady:
 tax''').replace('OwlMaskLo: byte <OwlMask,<OwlMask1,<OwlMask2','OwlMaskLo: byte <OwlMask,<OwlMask1,<OwlMask2,<DeathFragment').replace('OwlMaskHi: byte >OwlMask,>OwlMask1,>OwlMask2','OwlMaskHi: byte >OwlMask,>OwlMask1,>OwlMask2,>DeathFragment')
(D/'prep.inc').write_text(P)
g=json.load(open(R/'art/DATA/GRAPHICS_EXACT_SOURCE_ONLY.json')); frag=g['owl_death_36_frames_P0_8bits_30rows'][14][::-1]; A=(orig/'sprites_g.inc').read_text();A=A.replace('RuptureMotion3:', 'DeathFragment:\n byte '+','.join(f'${v:02x}' for v in frag)+'\n ds 32,0\nRuptureMotion3:');(D/'sprites_g.inc').write_text(A)
