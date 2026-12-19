"""Model catalog. No emulator screenshots except the explicitly reused title reference."""
import pathlib,json,math
from PIL import Image,ImageDraw,ImageFont
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
P=pathlib.Path(__file__).resolve().parents[1]
m=json.loads((P/'results/maps.json').read_text())
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def f(s,b=False):return ImageFont.truetype(bold if b else font,s)
def card(a):
 im=Image.new('RGB',(320,244),'#15241f');d=ImageDraw.Draw(im)
 d.text((12,8),a['tag'],font=f(21,True),fill='#ebf5e6')
 d.text((12,35),f"{a['shortest']} glid min.  •  budget {a['budget']}",font=f(13),fill='#98b5a3')
 for u in range(48):
  x=12+37*(u%8);y=54+29*(u//8)
  d.rectangle([x,y,x+36,y+28],fill='#16352d',outline='#203e33')
  if u in a['trees']:
   for j in range(3):d.polygon([(x+18,y+4+j*5),(x+9-j*2,y+13+j*5),(x+27+j*2,y+13+j*5)],fill='#4f895d')
  if u==a['hazard']:
   d.rectangle([x+11,y+2,x+26,y+26],fill='#0a120e')
   d.line([(x+15,y+4),(x+15,y+12),(x+20,y+14),(x+17,y+24)],fill='#cee8cf',width=2)
  if u==a['stone']:
   d.ellipse([x+8,y+5,x+29,y+23],fill='#050c09',outline='#b5ba92',width=2)
  if u==a['owl']:
   d.polygon([(x+4,y+11),(x+13,y+8),(x+18,y+12),(x+24,y+8),(x+33,y+11),(x+25,y+18),(x+18,y+20),(x+9,y+18)],fill='#fff7e2')
  if u==a['hunter']:
   dx,dy=((1,0),(0,1),(-1,0),(0,-1))[a['heading']];xx=x+18;yy=y+14
   d.ellipse([xx-9,yy-9,xx+9,yy+9],fill='#101b17',outline='#789d8a')
   d.line([(xx-dx*7,yy-dy*7),(xx+dx*8,yy+dy*8)], fill='#a1cabc',width=3)
 return im
p=P/'assets';p.mkdir(exist_ok=True)
mock=Image.new('RGB',(960,678),'#070b09');d=ImageDraw.Draw(mock)
d.text((40,26),'TITELSKÄRM  /  LÄGESVAL',font=f(29,True),fill='#d8e6d9')
d.text((40,71),'Designskiss, inte ett Atari- eller emulatorprov',font=f(19),fill='#a3b8a7')
title=Image.open(P/'inputs/title-reference.png').convert('RGB').resize((360,513),Image.Resampling.NEAREST)
for i,lab in enumerate(('CLASSIC','UNCLASSIC')):
 x=55+i*455
 mock.paste(title,(x,112))
 d.text((x+180,520),lab,anchor='mm',font=f(27,True),fill='#bed59f')
 d.text((x+180,561),'SELECT: VÄLJ   FIRE: STARTA',anchor='mm',font=f(14),fill='#a3b8a7')
d.text((40,629),'Poäng efter rumsseger, bara i UNCLASSIC:',font=f(17),fill='#a3b8a7')
d.text((459,623),'000128',font=f(25,True),fill='#bed59f')
mock.save(p/'TITEL_OCH_POANG.png')
def page(c,k,title,sub):
 c.setFillColor(HexColor('#0d1511'));c.rect(0,0,842,595,fill=1,stroke=0)
 c.setFillColor(HexColor('#e5f0e2'));c.setFont('Helvetica-Bold',23);c.drawString(35,553,title)
 c.setFillColor(HexColor('#a9c5b3'));c.setFont('Helvetica',10);c.drawString(36,530,sub)
 c.drawString(36,28,f'MELLANRUM   /   UNCLASSIC   /   MODELL, EJ SPELBAR ROM   /   {k}')
c=canvas.Canvas(str(p/'MELLANRUM_UNCLASSIC_128_RUM.pdf'),pagesize=(842,595),invariant=1)
page(c,1,'UNCLASSIC • 128 genererade modellrum','Fyra nivåband × åtta familjer × fyra verifierade trädvariationer.')
c.drawImage(ImageReader(mock),35,87,560,395)
for i,txt in enumerate(['Kartan visar spelregler,', 'inte spelets originalgrafik.', '', 'Vit = uggla', 'Pil i cirkel = Första Närvaron', 'Svart oval = hålet (mål)', 'Svart reva = Bristningen', 'Gröna former = träd', '', 'P2 är inte en synlig fiende.', 'Inga lösningsdrag visas.']):
 c.drawString(622,460-i*23,txt)
c.showPage()
for i in range(0,len(m),8):
 k=i//8+2;page(c,k,f'Nivåband {m[i]["tier"]} • rum {i+1:03}–{i+8:03}','Basfamilj V0; V1–V3 flyttar ett träd. Minsta säkra glid och föreslagen budget visas.')
 for j,a in enumerate(m[i:i+8]):
  im=card(a);x=35+j%4*195;y=290-185*(j//4)
  c.drawImage(ImageReader(im),x,y,180,137)
 c.showPage()
c.save()
a=Image.new('RGB',(3*320,2*244),'#101410')
for j,v in enumerate([m[0],m[32],m[64],m[96],m[101],m[127]]):a.paste(card(v),((j%3)*320,(j//3)*244))
a.save(p/'FORSMAK.png')
