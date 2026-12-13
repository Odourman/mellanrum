# Executed by generate_art.py, same helpers and art input.
font={'S':['###','#..','###','..#','###'],'T':['###','.#.','.#.','.#.','.#.'],'A':['.#.','#.#','###','#.#','#.#'],'R':['##.','#.#','##.','#.#','#.#'],'K':['#.#','#.#','##.','#.#','#.#'],'O':['###','#.#','#.#','#.#','###'],'D':['##.','#.#','#.#','#.#','##.'],'F':['###','#..','##.','#..','#..'],'E':['###','#..','##.','#..','###'],'L':['#..','#..','#..','#..','###'],'>':['#..','.#.','..#','.#.','#..'],'<':['..#','.#.','#..','.#.','..#'],' ':['...']*5}
def label(st):
 return [(''.join(font[c][y]+'.' for c in st)).center(40,'.') for y in range(5)]
blank=['.'*40]*5
# Existing exact title art in first band, others are removed.
title=A['text']['title'][1]; print('title',title)
bands=[blank,title,label('> START'),label('  START'),label('> KOD'),label('  KOD'),label('KOD'),label('FEL')]
for i in range(4):
 row=list('.'*40);row[12+i*4:15+i*4]=list('###');bands.append([''.join(row)]+blank[1:])
# left/back cue on first position, same underline
row=list(bands[8][0]);row[6:9]=list('###');bands[8][0]=''.join(row)
def pack(x):return [num(x[:4][::-1])<<4,num(x[4:12]),num(x[12:20][::-1])]
rows=[pack(row[:20])+pack(row[20:]) for band in bands for row in band]
s='; Generated fixed UI. No score/BCD conversion tables.\n'
# band order rowsLeft 6..1 indexed by textMode*6 + (6-rowsLeft)
# 0 title 1 menu start 2 menu kod 3 editor 4 show. Numeric marker=255; cursor marker=254; error marker=253.
s+=emit('BandTable',[0,0,5,0,0,0, 0,10,20+5,0,0,0, 0,15,20,0,0,0, 30,0,0,255,254,253, 30,0,0,255,0,0])
glyph=[num(row)<<1 for digit in A['text']['digits'] for row in digit]
s+=emit('Glyph',glyph)+emit('GlyphHigh',[v<<4 for v in glyph])+emit('GlyphReverse',[reverse(v)>>4 for v in glyph])+emit('GlyphRevHigh',[reverse(v) for v in glyph]);s+=' align 256\n'
for i,name in enumerate(['LabelL0','LabelL1','LabelL2','LabelR0','LabelR1','LabelR2']):
 if i==4:s+=' align 256\n'
 s+=emit(name,[r[i] for r in rows])
(R/'text_data_g.inc').write_text(s)
