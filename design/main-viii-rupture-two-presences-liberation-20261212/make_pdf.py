#!/usr/bin/env python3
from pathlib import Path
import json,html
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Image as RLImage,Table,TableStyle,PageBreak,KeepTogether
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib.enums import TA_LEFT,TA_CENTER
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.pagesizes import A4
from PIL import Image
R=Path(__file__).parent
p=R/'REPORT/MAIN_VIII_ILLUSTRATED_DESIGN_ATLAS.pdf'
pdfmetrics.registerFont(TTFont('DVS','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('DVS-B','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='CoverM',parent=styles['Title'],fontName='DVS-B',fontSize=24,leading=28,textColor=colors.HexColor('#1e3238'),spaceAfter=12))
styles.add(ParagraphStyle(name='HdrM',parent=styles['Heading1'],fontName='DVS-B',fontSize=15,leading=20,textColor=colors.HexColor('#264f52'),spaceAfter=8))
styles.add(ParagraphStyle(name='SmallM',parent=styles['Normal'],fontName='DVS',fontSize=8.5,leading=13,textColor=colors.HexColor('#293c45'),spaceAfter=8))
styles.add(ParagraphStyle(name='CaptionM',parent=styles['Normal'],fontName='DVS',fontSize=8,leading=11,textColor=colors.HexColor('#53676e'),spaceAfter=8))
styles.add(ParagraphStyle(name='TblM',parent=styles['Normal'],fontName='DVS',fontSize=7.1,leading=9.6))
doc=SimpleDocTemplate(str(p),pagesize=A4,leftMargin=35,rightMargin=35,topMargin=35,bottomMargin=40,author='MELLANRUM GRAPHICS/AUDIO',title='MELLANRUM – MAIN VIII: The Rupture, the Two Presences and the Liberation',subject='SOURCE_ONLY / SYNTHETIC visual and original music design')
st=[]
def para(x,sty='SmallM'):st.append(Paragraph(x,styles[sty]))
def header(x):para(x,'HdrM')
def pic(path,w=525):
 im=Image.open(path); iw,ih=im.size; h=min(570,w*ih/iw);w=h*iw/ih
 st.append(RLImage(str(path),width=w,height=h));st.append(Spacer(1,8))
def page():st.append(PageBreak())
def cap(x):para(x,'CaptionM')
def tbl(rows,widths=None):
 t=Table([[Paragraph(html.escape(str(z)),styles['TblM']) for z in row] for row in rows],colWidths=widths,repeatRows=1,hAlign='LEFT')
 t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e5eeed')),('GRID',(0,0),(-1,-1),0.35,colors.HexColor('#bacbca')),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]))
 st.append(t)
def footer(canvas,document):
 canvas.saveState();w,h=A4;canvas.setFont('DVS',7);canvas.setFillColor(colors.HexColor('#687e83'))
 canvas.drawString(35,21,'MELLANRUM · GRAPHICS/AUDIO · SOURCE_ONLY / SYNTHETIC / NOT STELLA EVIDENCE')
 canvas.drawRightString(w-35,21,f'{document.page}')
 canvas.restoreState()

para('MELLANRUM','CoverM')
para('THE RUPTURE · THE TWO PRESENCES · THE LIBERATION','HdrM')
para('MAIN VIII → GRAPHICS/AUDIO | 12 december 2026 | Källbunden konstnärlig och musikalisk design','SmallM')
para('Denna atlas innehåller reproducerbara konceptbilder och visuella systemförslag, inte emulatorbevis eller en ny ROM. Det omfattande tekniska beslutsunderlaget finns i den separata Markdownrapporten.','SmallM')
pic(R/'STORYBOARD/BEFRIELSEN_12_KEYFRAMES.png',520)
cap('Slutsekvensens fyra faser. Horisont, upplösning, rörelse bort och stillhet. 1200 rutor modellerade, 48 återgivna i GIF.')
page()
header('1. Bristningen: tre olika rasterprinciper')
para('Rekommenderad A: asymmetrisk avbruten söm av fyra playfield-bitar per cell. B liknar alltför mycket en portal och C en stam. Två olika fasbilder per alternativ. Ingen eld, fiende eller explosion.')
pic(R/'STORYBOARD/BRISTNINGEN_TRE_PRINCIPER_TVA_FASER.png',520)
cap('Syntetiska färger och maskorientering. En separat ljus PF-färg är INTE bevisad på hårdvaran.')
page()
header('2. Full kampanj: 15 rum med vald cell för Bristningen')
pic(R/'STORYBOARD/FEMTON_RUM_KONTAKTARK.png',520)
cap('Samma fasta kartor och U3-/P1-masker. Bana 10B har cell34 enligt MAIN VIII, inte arkivets tidigare cell29.')
page()
header('3. Den verkliga svårigheten är färg, inte bara form')
para('Vänster: ljus grafisk målbild. Höger: Bristningen ärver samma gröna COLUPF som träden. En verklig separat färg kräver tids-/registerbevis på kritiska 76/76-cykelrader.')
pic(R/'STORYBOARD/ROOM10_PALE_COLOR_UNQUALIFIED_vs_SHARED_GREEN_PF.png',520)
cap('Vänster = konstnärlig målbild, ej kvalificerad; höger = begränsat PF-färgscenario. Båda endast källmodeller.')
page()
header('3b. 10B: en enda uttrycklig cellförflyttning')
para('Den gamla matematiska analysen gäller cell29. MAIN VIII:s grafiska order använder cell34. Båda bilderna visar samma frysta kartgeometri med exakt en visuell position ändrad; ingen ny PUSSEL LOGIK-kontroll har utförts.')
pic(R/'STORYBOARD/10B_BEFORE29_AFTER34_SOURCE_ONLY.png',500)
cap('10B: exakt isolerad konstnärlig positionsdelta. Ingen ändring av pusselkontrakt eller logikorakel.')
page()
header('4. Ugglans tillfälliga upphörande: 36 frames')
pic(R/'STORYBOARD/DOD_36_FRAMES_STORYBOARD.png',520)
para('F0–7: tillståndet bryts. F8–19: avskilda originalpixel utan explosion. F20–35: ugglan saknas. F36: lokalt återställd room start, ingen liveskärm. U3-normalmasker har inte modifierats.')
cap('GIF och alla 36 individuella frame-PNG i paketet, med 0,60 sekunders tonalsyntetisk dödssekvens.')
page()
header('5. Åtta intrång: akt II antyder, akt III ändrar rumskänslan')
pic(R/'STORYBOARD/ATTA_INTRANG_STORYBOARD.png',520)
tbl([['Rum','Kontrakt','Originaltid','Kontroll'],['06','I_HINT','18f +24f residual','fri'],['08','II_HINT','24f +30f residual','fri'],['10B','III_HINT','30f +36f residual','fri'],['11B','I_INTRUSION','36f','låst'],['12','II_INTRUSION','24f','låst'],['13','III_INTRUSION','42f','låst'],['14B','IV_INTRUSION','48f','låst'],['15B','V_INTRUSION','36f','låst']],[50,125,155,130])
cap('De tre residualerna är nya grafiska timerförslag som aldrig blockerar input. Alla åtta har egen animerad GIF.')
page()
header('6. Originalmusik: 16 takter F / Dm / Bb / C')
para('72 BPM, 4/4. 50 frames per slag vid approximativ 60 fps. CH0 bär en basnot; CH1 kan bara bära en enda föränderlig tert, septima eller nona vid ett tillfälle. Tonsekvenser ger komplex harmonik över tid, inte samtidigt spelade fyrklanger.')
music=json.loads((R/'ORIGINALS/CAMPAIGN_16_BAR_ORIGINAL_SCORE.json').read_text())
rows=[['Takt','Harmoni','CH0: fyra slag','CH1: återhållen färg']]
for bar in music['bars']:
 ce=[z['note'] for z in music['score_events'] if z['ch']==1 and z['start_frame']//200==bar['bar']-1]
 rows.append([bar['bar'],bar['chord'],' · '.join(bar['bass_4_beats']),' / '.join(ce)])
tbl(rows,[42,89,222,140]);cap('Audio: WAV 53,33s, CSV-registerevent, 17 historiskt källbundna tonväljare. Originalmusik, inte uppspelning av någon existerande Twin Peaks-låt.')
page()
header('7. F-dur blir F-moll genom en enda ändrad ters')
para('Samma F2-bas (AUDC1/AUDF23): tillsammans med A3 (AUDC12/AUDF23) en durters eller Ab3 (AUDC12/AUDF24) en mollters. Arkiverade NTSC-estimat A3 218,054 Hz; Ab3 209,332 Hz. Under två TIA-kanaler blir tersskiftet tydligast om det upprepas och får tillräcklig varaktighet.')
para('Ljudexemplen är syntetiska 16-bitars mono 31360 Hz med två samtidiga källbundna oscillatorer. De använder inte TIA:s registerexakta ljudgenerator, polybrus eller hårdvarufiltrering. En faktisk Stella-/Gopher-/hårdvarulyssning är nödvändig.')
tbl([['Ljudmodell','Längd','Källfil'],['16 takter original','53,33 s','AUDIO/MELLANRUM_NEW_ORIGINAL_16_BAR_SCORE_SYNTHETIC_53s.wav'],['Tvåkanalig final','20,00 s','AUDIO/BEFRIELSEN_ORIGINAL_TVAKANAL_20s_SYNTHETIC.wav'],['F-dur/F-moll','8,00 s','AUDIO/F_DUR_MOLL_TERSSKIFTE_8s_SYNTHETIC.wav'],['Död','0,60 s','AUDIO/UGGLANS_UPPLOSNING_36_FRAMES_SYNTHETIC.wav'],['8 intrång','20,00 s','AUDIO/ATTA_INTRANG_20s_AUDIO_LIBRARY_SYNTHETIC.wav']],[135,75,285])
page()
header('8. Befrielsen: exakt 20-sekunders dramaturgi')
pic(R/'STORYBOARD/BEFRIELSEN_12_KEYFRAMES.png',525)
para('0–199: stenljus. 200–399: svart Närvaro och skog förlorar sin form, Fm. 400–799: en horisont och U3:s uppstigande med ordinarie vingar före härlett distansmotiv. 800–1199: ljuspunkt, harmonisk avslutning, absolut tystnad frame1100–1199. Vid frame1200 tillbaka till MELLANRUM, aldrig YOU WIN.')
page()
header('9. Vad kan faktiskt implementeras på Atari 2600?')
tbl([['Del','Planerad ROM-extra','Avgörande grind'],['Bristnings-PF','384–576 byte','bank3 310 byte sammanhängande; data måste packas/omplaceras'],['Upplösning + intrång','80–220 byte','P0/P1-ägarskap, skärmdelning, cykeltak'],['Musik och CH1','220–580 byte','AUDC/tonhöjd, fas, registerarbitrering'],['Logik-/timersteg','130–340 byte','7 live RAM-byte endast estimerade'],['Separat finalkernel','512–1400 byte','262-linje/76-cykel/16K F6 bevis'],['Finaltemats data','110–260 byte','tystnad, bank, frasbyte']],[125,130,220])
para('Historiska värden, inte ny mätning: 16 384B standard F6, 128B RIOT, 262 NTSC, 76 cycles/scanline, tidigare kritiskt värsta fall 76/76. Inga extra scanline-PF-stores får antas gratis. FRI-reserven 1248B har upphört som planeringskrav, men är inte bevisat frigjord ROM.')
para('Först efter MAIN:s separat auktoriserade HEALTH-grind: uppdaterat 10B34-orakel, samma-SHA DASM, 15/15 layout, P1/PF/P0 överlapp, exact 262 lines, RAM-stack, F6/reset, verklig TIA-LFO/CH0/CH1, gameplayfärger, startmarkör 01/14B, 36 death, 8 intrusion och coda 1200f. Ingen release, merge, M8 eller FRI i detta uppdrag.')
cap('Full teknisk rapport, källmasker, generativa Pythonprogram och SHA-256-manifest finns i ZIP-leveransen.')
doc.build(st,onFirstPage=footer,onLaterPages=footer)
print('PDF',p,p.stat().st_size)
