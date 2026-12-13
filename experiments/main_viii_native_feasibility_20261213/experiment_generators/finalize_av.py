from pathlib import Path
import json,re
R=Path(__file__).parent; B=R/'combined_pulse'; D=R/'final_lab';X=json.load(open(R/'oracle/inputs/FINAL_CAMPAIGN_DESIGN.json')); S=(B/'music_original.inc').read_text();S=S.replace('BassReady:\n sta AUDV0','BassReady:\n sta harmonicBeat\n sta AUDV0')
a=S.index(' ldx map\n cpx #12');b=S.index('DeathSound:',a)
S=S[:a]+''' ldx map
 lda EventSoundLo,x
 sta numLo
 lda EventSoundHi,x
 sta numHi
 ldy effectTimer
 dey
 lda (numLo),y
 tax
 lda ProfileMode,x
 beq EventCH1
 cmp #1
 beq EventAttenuate
 cmp #2
 beq EventMute
 lda #1
 sta AUDC0
 lda #23
 sta AUDF0
 lda #2
 sta AUDV0
 jmp EventCH1
EventAttenuate:
 lda harmonicBeat
 beq EventCH1
 sec
 sbc #1
 sta AUDV0
 jmp EventCH1
EventMute:
 lda #0
 sta AUDV0
EventCH1:
 lda ProfileC,x
 sta AUDC1
 lda ProfileF,x
 sta AUDF1
 lda ProfileV,x
 sta AUDV1
 jmp SilenceCue
'''+S[b:]
# exact contractual audio event intervals; quantized restoration uses half-volume first half, then retained bass.
# modes: 0 retain baseline,1 attenuate by 1,2 mute,3 override F2.
profiles=[]; tables={}
def prof(mode=0,c=0,f=0,v=0):
 k=(mode,c,f,v)
 if k not in profiles:profiles.append(k)
 return profiles.index(k)
for i,r in enumerate(X['rooms']):
 e=r['intrusion']
 if not e:continue
 H=e['frames'];p=[prof()]*H
 def put(a,b,mode=0,c=0,f=0,v=0):
  for j in range(a,b):p[j]=prof(mode,c,f,v)
 if i==5:put(0,6,1)
 elif i==7:put(0,12,1)
 elif i==9:put(0,6,0,8,12,2);put(6,22,1)
 elif i==10:put(0,8,1,8,16,1);put(8,24,2);put(24,30,1)
 elif i==11:put(0,6,1);put(6,18,2);put(18,21,1)
 elif i==12:put(0,6,1);put(6,22,3,12,24,2);put(22,30,3,12,19,1);put(30,36,2);put(36,39,1)
 elif i==13:put(0,8,1,8,9,2);put(8,32,2);put(32,40,1)
 elif i==14:put(0,6,1,8,18,1);put(6,24,2);put(24,30,1)
 tables[i]=p[::-1]
def table(n,v):return n+':\n'+''.join(' byte '+','.join(str(z) for z in v[i:i+16])+'\n' for i in range(0,len(v),16))
for j,n in enumerate(['Mode','C','F','V']):S+=table('Profile'+n,[p[j] for p in profiles])
for i,v in tables.items():S+=table('EventSound'+str(i),v)
S+='EventSoundLo: byte '+','.join('<EventSound'+str(i) if i in tables else '0' for i in range(15))+'\nEventSoundHi: byte '+','.join('>EventSound'+str(i) if i in tables else '0' for i in range(15))+'\n';(D/'music_original.inc').write_text(S);(D/'event_audio_expected.json').write_text(json.dumps({'profiles':profiles,'reverse_countdown_tables':tables},indent=2))
# Border masks: asymmetric PF1 writes at CL49/58, nonblocking effects remain outside grid. No new persistent RAM.
P=(B/'r3.asm').read_text().replace('MotionPtr=$bd ; prep position scratch dead after bank2 -> bank3','MotionPtr=$bd ; prep position scratch dead after bank2 -> bank3\nTopLMask=$bf\nTopRMask=$c0\nBottomLMask=$c1\nBottomRMask=$c2');(D/'r3.asm').write_text(P)
p=(B/'bank3.inc').read_text();p=p.replace(' jsr RupturePrepareRows\n lda #0',' jsr RupturePrepareRows\n jsr BorderEffects\n lda #0');p=p.replace(' lda BorderPF1,y\n sta PF1',' lda BorderPF1,y\n and TopLMask\n sta PF1');p=p.replace(' lda BorderPF2,y\n sta PF2\n dey',' lda BorderPF2,y\n sta PF2\n lda BorderPF1,y\n and TopRMask\n sta PF1\n dey');p=p.replace(' sta GRP1\n lda Green\n sta COLUPF\n lda BottomPF0,y',' sta GRP1\n lda BottomPF0,y').replace(' lda BottomPF1,y\n sta PF1',' lda BottomPF1,y\n and BottomLMask\n sta PF1').replace(' lda BottomPF2,y\n sta PF2\n iny',' lda BottomPF2,y\n sta PF2\n lda BottomPF1,y\n and BottomRMask\n sta PF1\n iny');p=p.replace('GrayByProfile: byte 8,8,6,10,10,8,6,4,2,0','GrayByProfile: byte 8,8,6,10,10,8,14,8,2,0')
(D/'bank3.inc').write_text(p)
s=(B/'rupture.inc').read_text().replace(' cmp #2\n beq RuptureNoPosition\n ldx map',''' cmp #2
 bne RuptureVisible
 lda codaHi
 cmp #>1101
 bcc RuptureNoPosition
 bne RuptureVisible
 lda codaLo
 cmp #<1101
 bcc RuptureNoPosition
RuptureVisible:
 ldx map''')
s+='''BorderEffects:
 lda #$ff
 sta TopLMask
 sta TopRMask
 sta BottomLMask
 sta BottomRMask
 lda title
 cmp #2
 beq CodaBorderEffect
 cmp #0
 bne BorderEffectDone
 lda effectTimer
 beq BorderEffectDone
 ldx map
 lda TopLByEvent,x
 sta TopLMask
 lda TopRByEvent,x
 sta TopRMask
 lda BottomLByEvent,x
 sta BottomLMask
 lda BottomRByEvent,x
 sta BottomRMask
 rts
CodaBorderEffect:
 lda codaStage
 beq BorderEffectDone
 lda #$03
 sta TopLMask
 sta BottomRMask
BorderEffectDone:
 rts
'''
# Stable coarse presentation adaptation to the exact event timings; no interior obstacle changes.
for name,vals in [('TopLByEvent',{5:3,10:3,13:3,14:0xc3}),('TopRByEvent',{7:3,11:0x0f,14:0xc3}),('BottomLByEvent',{7:3,12:3}),('BottomRByEvent',{9:3,13:3})]:s+=name+': byte '+','.join(f'${vals.get(i,255):02x}' for i in range(15))+'\n'
(D/'rupture.inc').write_text(s)
