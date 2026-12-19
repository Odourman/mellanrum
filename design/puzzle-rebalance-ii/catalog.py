#!/usr/bin/env python3
"""Render spoiler-free room diagrams into a PDF, not emulator captures."""
from design import *
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
font=Path('/usr/share/fonts/truetype/dejavu')
pdfmetrics.registerFont(TTFont('Game',str(font/'DejaVuSans.ttf')))
pdfmetrics.registerFont(TTFont('GameB',str(font/'DejaVuSans-Bold.ttf')))
new=read('results/selected.json')
W,H=A4
c=canvas.Canvas(str(ROOT/'RUMSKATALOG.pdf'),pagesize=A4,invariant=1)
c.setTitle('MELLANRUM: Spoilerfri rumskatalog II')
c.setAuthor('MELLANRUM designanalys')
def palette(hex):c.setFillColor(colors.HexColor(hex))
def title(s,x,y,n=12,b=False,col='#263b2b'):
 palette(col);c.setFont('GameB' if b else 'Game',n); c.drawString(x,y,s)
def centered(s,x,y,n,col):
 palette(col);c.setFont('GameB',n);c.drawCentredString(x,y,s)
def board(m,x,y):
 step=26
 palette('#141c17');c.roundRect(x-4,y-157,215,164,5,fill=1,stroke=0)
 cells={m['owl']:('U','#dbf3d9'),m['hunter']:('N'+q.DIR[m['heading']],'#afebf1'),m['stone']:('S','#ffdd8a'),m['hazard']:('B','#ffb3a5')}
 for i in range(48):
  xx=x+(i%8)*step; yy=y-(i//8+1)*step
  ch,col=cells.get(i,('▲','#a5d19c') if i in m['trees'] else ('','#8f9b88'))
  palette('#263226');c.rect(xx,yy,25,25,fill=1,stroke=0)
  if ch:centered(ch,xx+12.5,yy+7.5,10,col)
for page in range(5):
 title('MELLANRUM  /  PUZZLE REBALANCE II',40,H-39,19,True)
 title('Rumskatalog utan facit · Designmodeller, inte Atari-skärmbilder.',41,H-59,10)
 title('U Uggla · N + riktning Första Närvaron · S Sten · B Bristningen · ▲ Träd',41,H-79,8)
 for j in range(3):
  i=3*page+j;a,b=base[i],new[i];y=H-143-j*225
  donor=(' · kartgrund från äldre bana '+b['donor']) if b.get('donor') else ''
  title(f'Bana {i+1:02} · Akt {b["act"]}{donor}',41,y+24,14,True)
  title(f'Fryst I · budget {a["budget"]}',46,y+6,10,True)
  title(f'Förslag II · budget {b["budget"]}',320,y+6,10,True)
  board(a,46,y-4);board(b,320,y-4)
  c.setStrokeColor(colors.HexColor('#d2dacf'));c.line(41,y-177,W-43,y-177)
 title('SOURCE_ONLY · inga spelbilder, lösningar eller lösenord',41,30,8)
 title(f'{page+1} / 5',512,30,8)
 c.showPage()
c.save()
