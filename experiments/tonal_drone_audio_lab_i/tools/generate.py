from pathlib import Path
import shutil, re, json, math
R=Path(__file__).parent
ref=R/'ref'
# Notes: named pitches are hypotheses until measured by the diagnostic ROM.
notes=[('F2',1,23),('G3',12,26),('A2',1,18),('Bb2',1,17),('C3',1,15),('D3',6,6),('E3',12,31),('F3',12,29),('A3',12,23),('Bb3',1,8),('C4',12,19),('D4',12,17),('E4',12,15),('F4',12,14),('G5',4,19)]
# 16 bars; four 4-bar phrases with subtle variations, no random pitches.
seqs={
'A':[[0,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,4,4], [0,0,0,0],[0,0,0,4],[0,0,0,0],[0,0,0,4], [0,0,0,0],[0,0,4,0],[0,0,0,0],[0,0,4,4], [0,0,0,0],[0,0,0,0],[0,0,0,0],[4,4,0,0]],
'B':[[5,5,0,2],[0,0,4,0],[3,3,0,0],[4,4,1,4], [5,5,5,0],[0,0,0,4],[3,3,3,0],[4,4,4,4], [5,5,2,5],[0,0,4,0],[3,3,0,3],[4,4,1,4], [5,5,0,5],[0,0,0,0],[3,3,0,0],[4,4,4,4]],
'C':[[5,5,0,0],[0,0,0,4],[3,0,0,0],[4,4,0,4], [5,5,5,0],[0,0,4,0],[0,0,3,3],[4,0,0,4], [5,0,5,5],[0,0,0,0],[3,3,0,0],[4,4,0,4], [5,5,0,5],[0,4,0,0],[0,0,3,0],[4,4,0,4]]}
vols={'A':[2,2,2,2]*16,'B':[3,2,2,2]*16,'C':[3,2,0,2, 2,0,2,2, 2,2,0,1, 3,2,2,0, 3,2,2,0, 2,1,2,0, 2,0,3,2, 3,1,0,2, 2,0,3,2, 2,2,0,2, 3,2,2,0, 2,1,0,2, 3,2,0,2, 2,0,3,2, 1,2,3,0, 3,2,0,1]}
def dc(vals): return '\n'.join('        dc.b '+','.join(f'${v:02X}' for v in vals[i:i+16]) for i in range(0,len(vals),16))+'\n'
def mute(s):return re.sub(r'(?m)^(\s*)sta (AUD[CFV][01])\b',r'\1sta $E0 ; displaced legacy audio write, cycle-matched scratch',s)
def subblock(s,a,b,new):
 i=s.index(a);j=s.index(b,i);return s[:i]+new+'\n'+s[j:]
engine='''; Tonal lab: overscan only; no extra persistent RAM. $DE/$DF/$E0 are dead
; render/AI scratch at this point; do not touch ACT II prefetch ($A0-$AE).
; Existing continuous soundStep/codaHi clock read-only, 50 frames/beat.
TonalEngine:
        lda $B8
        cmp #3
        bne ClockMusic
        ldx #0
        lda $CB
        asl
        clc
        adc #1
        jmp CodaBass
ClockMusic:
        ldx $CB
        ldy $F0
        lda HighRem,x
        clc
        adc LowRem,y
        cmp #50
        bcc ClockCarry
        sbc #50
ClockCarry:
        sta $DE
        lda HighBeat,x
        adc LowBeat,y
        and #63
        tax
        lda BassVolume,x
        beq BaseVolume
        ldy $DE
        cpy #12
        bcc BaseVolume
        cpy #40
        bcs BaseVolume
        clc
        adc #1
BaseVolume:
        ; Acts II and III vary the same score, independently of player effects.
        ldy $B8
        cpy #1
        bne ActDynamicsDone
        ldy $BA
        cpy #2
        bne ActThreeVol
        ldy $DE
        cpy #6
        bcs ActDynamicsDone
        cmp #0
        beq ActDynamicsDone
        clc
        adc #1
        bne ActDynamicsDone
ActThreeVol:
        cpy #3
        bne ActDynamicsDone
        ldy $CB
        tya
        and #1
        beq ActDynamicsDoneRestore
        ; Keep the drone through Presence, reduce on alternate 256-frame pages.
        lda BassVolume,x
        cmp #2
        bcc ActDynamicsDone
        sec
        sbc #1
        bne ActDynamicsDone
ActDynamicsDoneRestore:
        lda BassVolume,x
ActDynamicsDone:
        ldy $B8
        cpy #4
        bne NotFreeVol
        cmp #2
        bcc NotFreeVol
        sec
        sbc #1
NotFreeVol:
        sta AUDV0
        lda BassNotes,x
        tax
        jmp BassRegisters
CodaBass:
        sta AUDV0
BassRegisters:
        lda NoteControl,x
        sta AUDC0
        lda NoteDivisor,x
        sta AUDF0
        lda $B8
        cmp #1
        beq CampaignSfx
        cmp #2
        beq WinSfx
        cmp #4
        beq FreeSfx
QuietSfx:
        lda #0
        sta AUDV1
        jmp $FF96
CampaignSfx:
        ; Presence retains original bank2 + bank1 VBLANK disturbances.
        lda $DB
        bne PresenceReturn
        lda $D5
        beq TickSfx
        lda $D6
        cmp #2
        beq DeniedSfx
        cmp #1
        bne TickSfx
        lda $F2
        cmp $BF
        bne TreeSfx
        lda $F3
        cmp $C0
        bne TreeSfx
        lda $C3
        bne ReleaseSfx
        ldx #8
        lda $D5
        cmp #10
        bcs StoneEmit
        ldx #7
StoneEmit:
        lda #4
        jmp EmitSfx
ReleaseSfx:
        ldx #7
        lda $D5
        cmp #13
        bcs StoneEmit
        ldx #8
        cmp #7
        bcs StoneEmit
        ldx #10
        bne StoneEmit
TreeSfx:
        ldx #9
        lda $D7
        bmi TreeRestore
        lda $D5
        cmp #10
        bcs TreeEmit
        ldx #7
        bne TreeEmit
TreeRestore:
        ldx #7
        lda $D5
        cmp #10
        bcs TreeEmit
        ldx #9
TreeEmit:
        lda #3
        jmp EmitSfx
DeniedSfx:
        lda $D5
        cmp #11
        bcc QuietSfx
        ldx #12
        lda #3
        jmp EmitSfx
TickSfx:
        lda $C3
        bne NoHoldSfx
        lda $BC
        cmp $BF
        bne NoHoldSfx
        lda $BD
        cmp $C0
        bne NoHoldSfx
        ldx #7
        lda $F0
        and #$10
        beq HoldLow
        lda #2
        bne EmitSfx
HoldLow:
        lda #1
        bne EmitSfx
NoHoldSfx:
        lda $C7
        cmp #39
        bcc QuietSfx
        ldx $D4
        cpx #4
        beq BlockSfx
        cpx #1
        beq RegrowSfx
        cpx #3
        beq FlySfx
        cpx #6
        bne QuietSfx
FlySfx:
        ldx #7
        lda $C3
        beq FlyLow
        ldx #10
FlyLow:
        lda #1
        bne EmitSfx
BlockSfx:
        ldx #12
        lda $C7
        cmp #44
        bcs BlockEmit
        ldx #7
BlockEmit:
        lda #2
        bne EmitSfx
RegrowSfx:
        ldx #7
        lda $C7
        cmp #46
        bcs RegrowEmit
        ldx #1
        cmp #43
        bcs RegrowEmit
        ldx #9
RegrowEmit:
        lda #2
        bne EmitSfx
WinSfx:
        lda $C9
        cmp #48
        bcc QuietSfx
        ldx #10
        cmp #62
        bcs WinEmit
        ldx #7
WinEmit:
        lda #2
        bne EmitSfx
FreeSfx:
        lda $D5
        beq FreeDirection
        ldx #8
        lda #2
        bne EmitSfx
FreeDirection:
        ldx $CE
        cpx #4
        bcs QuietSfx
        cpx #1
        beq QuietSfx
        lda FreeNotes,x
        tax
        lda #2
EmitSfx:
        sta AUDV1
        lda NoteControl,x
        sta AUDC1
        lda NoteDivisor,x
        sta AUDF1
PresenceReturn:
        jmp $FF96
FreeNotes:
        dc.b 10,7,9,13
'''
# Branch distances handled by local long-jump aliases, not by moving existing kernel.
engine=engine.replace('bne PresenceReturn','beq NoPresence\n        jmp PresenceReturn\nNoPresence:')
# replace far branches targeting QuietSfx/EmitSfx etc with inverse short branch + jump everywhere.
# unconditional branch converted to jmp; conditional target far only, use unique local labels.
lines=[];num=0
for line in engine.splitlines():
 m=re.match(r'(\s*)(b(?:eq|ne|cc|cs|mi|pl)) (\w+)$',line)
 if m and m[3] in ('QuietSfx','EmitSfx','WinSfx','FreeSfx'):
  num+=1;inv={'beq':'bne','bne':'beq','bcc':'bcs','bcs':'bcc','bmi':'bpl','bpl':'bmi'}[m[2]];lines+=['        '+inv+' AudioSkip'+str(num),'        jmp '+m[3],'AudioSkip'+str(num)+':']
 else:lines.append(line)
engine='\n'.join(lines)+'\n'
# Keep old bank0 score routines, replacing only dead writes. Voice0/1 bytes in
# first tracks are now scratch-read-only (old background comes from voice2).
# Engine spans F000-F1FF; if larger than 512, move SFX to F900.
# split at CampaignSfx: and place that section in F900-FB00.
eng1,eng2=engine.split('CampaignSfx:\n',1)
# CampaignSfx branch from first part converted to long jump
eng1=eng1.replace('beq CampaignSfx','bne NotCampaignSfx\n        jmp CampaignSfx\nNotCampaignSfx:')
# eng2 far targets quiet in eng1 already converted; no branches cross sections.
for variant in seqs:
 out=R/variant
 if out.exists():shutil.rmtree(out)
 shutil.copytree(ref/'rom',out/'rom')
 f=out/'rom/f6/bank0_score.asm';s=f.read_text()
 s=subblock(s,'Act1Room0Voice0:','Act1Room0Voice2:',eng1+'        ds $F200-*, $EA')
 s=subblock(s,'Act1Room1Voice0:','Act1Room1Voice2:', 'HighBeat:\n'+dc([(i*256//50)%64 for i in range(256)])+'HighRem:\n'+dc([(i*256)%50 for i in range(256)]))
 s=subblock(s,'Act1Room2Voice0:','Act1Room2Voice2:', 'LowBeat:\n'+dc([i//50 for i in range(256)])+'LowRem:\n'+dc([i%50 for i in range(256)]))
 s=subblock(s,'Act1Room3Voice0:','Act1Room3Voice2:', 'CampaignSfx:\n'+eng2+'        ds $FB00-*, $EA')
 s=subblock(s,'Act1Room4Voice0:','Act1Room4Voice2:', 'BassNotes:\n'+dc(sum(seqs[variant],[]))+'BassVolume:\n'+dc(vols[variant])+'NoteControl:\n'+dc([x[1] for x in notes])+'NoteDivisor:\n'+dc([x[2] for x in notes])+'        ds $FE00-*, $EA')
 # FEEB is in room4 unused volume stream (bank0 campaign color ignores it).
 s=s.replace('        ORG $FF00\nBankScorePlay:', '        ORG $FEF3\n        jmp TonalEngine\n        ORG $FF00\nBankScorePlay:')
 # DASM cannot reverse ORG; truncate last 21 bytes from FEEB through FEFF via replacing last 2 lines of data.
 a=s.index('Act1Room4Voice2:');b=s.index('; TIA runtime',a);data=s[a:b];vals=[int(z,16) for z in re.findall(r'\$([0-9A-Fa-f]{2})\b',data)];assert len(vals)==256
 s=s[:a]+'Act1Room4Voice2:\n'+dc(vals[:0xF3])+s[b:]
 s=mute(s) if False else s # don't mute new engine
 a=s.index('BankScorePlay:');b=s.index('        ORG $FF90',a);s=s[:a]+mute(s[a:b])+s[b:];f.write_text(s)
 f=out/'rom/f6/bank1_score.asm';s=f.read_text();a=s.index('BankScorePlay:');b=s.index('        ORG $F700',a);s=s[:a]+mute(s[a:b])+s[b:];a=s.index('CampaignEventSound:');b=s.index('PresenceSound:',a);s=s[:a]+mute(s[a:b])+s[b:];a=s.index('AutoStateSound:');b=s.index('        ORG $FE1C',a);s=s[:a]+mute(s[a:b])+s[b:];s=s.replace('OverscanReturn:\n        jmp $FF96','OverscanReturn:\n        jmp TonalBridge');s=s.replace('        jmp $FF96\n        ORG $F841','        jmp TonalBridge\n        ORG $F841');# exact FRIEndVisible only
 assert 'FRIEndVisible:' in s and 'jmp TonalBridge' in s[s.index('FRIEndVisible:'):s.index('        ORG $F841')]
 s=s.replace('        ORG $FF73','        ORG $FEF0\nTonalBridge:\n        lda $FFF6\n        ORG $FF73');f.write_text(s)
 # Bank2 old sound preserved ONLY during Presence, plus old palette/FRI input polling.
 f=out/'rom/f6/bank2_score.asm';s=f.read_text();a=s.index('BankScorePlay:');b=s.index('        ORG $FF90',a);orig=s[a:b];code=orig.replace('BankScorePlay:','BankScoreNew:',1)
 # scratch instead of old channel 0, conditional channel 1 in Presence.
 code=re.sub(r'(?m)^(\s*)sta (AUD[CFV]0)\b',r'\1sta $E0',code)
 # base writes only during Presence. PHP/PLP unnecessary: next TXA, INC or AND recomputes flags.
 for i,reg in enumerate(['AUDC1','AUDF1','AUDV1']):
  old='        sta '+reg+'\n'; pos=code.index(old); code=code[:pos]+f'        pha\n        lda M_presence\n        beq LegacySkip{i}\n        pla\n        sta {reg}\n        jmp LegacyDone{i}\nLegacySkip{i}:\n        pla\nLegacyDone{i}:\n'+code[pos+len(old):]
 # original presence override retained, original long phase channel1 override replicated for presence only.
 code=code.replace('BankScoreDone:\n        jmp FreeForestInstrument','BankScoreDone:\n        lda M_presence\n        beq LegacyFinish\n        lda $CB\n        eor $C3\n        eor $C4\n        and #7\n        cmp #3\n        bne LegacyLongSilence\n        lda #31\n        sta AUDF1\n        bne LegacyFinish\nLegacyLongSilence:\n        cmp #5\n        bne LegacyFinish\n        lda M_soundStep\n        bpl LegacyFinish\n        lda #0\n        sta AUDV1\nLegacyFinish:\n        jmp FreeForestInstrument')
 s=subblock(s,'Act3Room0Voice0:','Act3Room0Voice1:',code+'        ds $F100-*, $EA')
 s=subblock(s,'BankScorePlay:','        ORG $FF90','BankScorePlay:\n        jmp BankScoreNew\n        ds $FF90-*, $EA')
 a=s.index('FreeForestInstrument:');b=s.index('FreePalette:',a);s=s[:a]+mute(s[a:b])+s[b:];f.write_text(s)
 # Bank3: original timing and flags kept, only legacy ordinary audio stores rerouted.
 f=out/'rom/src/main.asm';s=f.read_text();s=s.replace('RenderTitle:\n        jsr DrawTitle','RenderTitle:\n        jsr TitleTimingPad');s=s.replace('        ds $FBFE-*, $EA','TitleTimingPad:\n        jsr DrawTitle\n        rts\n        ds $FBFE-*, $EA');a=s.index('PlayScore:');b=s.index('SetShadowVisibility:',a);s=s[:a]+mute(s[a:b])+s[b:];a=s.index('CodaSoundTail:');b=s.index('PrepareOwlFrame:',a);s=s[:a]+mute(s[a:b])+s[b:];f.write_text(s)
 f=out/'rom/f6/build_f6.py';s=f.read_text().replace('"logical_tia_score_bytes":3*3840,"physical_score_payload_bytes":2*3840+1504,','"music_architecture":"Tonal drone lab '+variant+'; legacy palette data retained; previous score parity intentionally not claimed",').replace('"music_control_frames_per_room":256,"rooms_scored":15,','"music_frames_per_beat":50,"beats_per_phrase":64,');f.write_text(s)
 (out/'composition.json').write_text(json.dumps({'variant':variant,'notes':notes,'bars':seqs[variant],'volume':vols[variant]},indent=2))
