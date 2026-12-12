#!/usr/bin/env python3
"""Independent static package integrity + schema check. Not ROM/emulator verification."""
from pathlib import Path
import hashlib, json, wave, re, sys, zipfile
P=Path(__file__).resolve().parent
EXPECTED=[16,22,19,36,19,46,12,11,33,34,10,32,26,6,25]
OLD=[16,22,19,36,19,46,12,11,33,29,10,32,26,6,25]
def J(p):return json.loads((P/p).read_text())
def ok(b,msg):
 if not b: raise AssertionError(msg)
manifest=P/'manifest.sha256'
ok(manifest.is_file(),'manifest missing')
rows=[line.strip().split('  ',1) for line in manifest.read_text().splitlines() if line.strip()]
ok(len(rows)>=100,'missing assets')
paths=[]
for sha,rel in rows:
 f=P/rel
 ok(f.is_file(),f'missing {rel}')
 ok(hashlib.sha256(f.read_bytes()).hexdigest()==sha,f'SHA failure {rel}')
 paths.append(rel)
ok(len(paths)==len(set(paths)),'duplicate manifest filenames')
actual={str(x.relative_to(P)) for x in P.rglob('*') if x.is_file() and x.name!='manifest.sha256'}
ok(actual==set(paths),f'manifest coverage mismatch: missing {actual-set(paths)}, extra {set(paths)-actual}')
rooms=J('ORIGINALS/ROOMS_EXACT_VISUAL_DELTA.json')
ok(len(rooms)==15 and [x['hazard_cell'] for x in rooms]==EXPECTED,'hazard placement mismatch')
ok([x['original_design_hazard'] for x in rooms]==OLD,'original design delta lost')
ok(rooms[9]['source_id']=='10B' and rooms[9]['original_design_hazard']==29 and rooms[9]['hazard_cell']==34,'10B34 explicit overlay missing')
for x in rooms:
 m=x['map'];c=x['hazard_cell'];ok(0<=c<48 and c not in m['trees'] and c!=m['stone'],'hazard overlaps tree/stone')
 ok((P/f'SCENES_160x212/{x["room"]:02d}_{x["source_id"]}_BRISTNING_CELL{c:02d}.png').is_file(),f'missing native room scene {x["room"]}')
 ok((P/f'SCENES_4_3/{x["room"]:02d}_{x["source_id"]}_BRISTNING_CELL{c:02d}.png').is_file(),f'missing aspect room scene {x["room"]}')
mask=J('ORIGINALS/HAZARD_MASKS_AND_PALETTES.json')['mask_top_down']
ok(len(mask)==3,'need 3 distinct reference principles')
for k,v in mask.items():
 ok(len(v)==2,'missing phases '+k)
 for phase in v: ok(len(phase)==30 and all(len(s)==4 and set(s)<=set('#.') for s in phase),'need exactly thirty 4bit lines')
qa=J('TESTS/GRAPHICS_SUMMARY.json')
ok(qa['room_count']==15 and qa['samples_P1']==120 and qa['smallest_P1_overlap_remaining']==213,'same cell P1 QA')
ok(qa['samples_moving_P1']==5400 and qa['minimum_partial_overlaps_remaining']==181,'partial P1 QA')
ok(qa['nonblocking_persistent_cues']==3 and qa['blocking_intrusion_cues']==5,'intrusion semantics')
ok(qa['death_frames']==36 and qa['coda_frames']==1200,'time contracts')
q2=J('TESTS/P1_MOVING_PARTIAL_AND_FULL_OVERLAP_SWEEP.json');ok(q2['total_cases']==5400 and q2['all_at_least_64'],'sweep failure')
intr=J('TESTS/INTRUSION_SEQUENCE_CONTRACTS.json')
ok(len(intr)==8 and sum(not x['blocking'] for x in intr)==3 and sum(x['blocking'] for x in intr)==5,'eight events')
for x in intr:
 ok((P/'ANIMATIONS'/x['gif']).is_file(),'GIF missing '+x['id'])
 if not x['blocking']: ok(x['residual_frames']>=1,'nonblocking residual missing')
ok(len(list((P/'ANIMATIONS').glob('DEATH_FRAME_[0-9][0-9].png')))==36,'death PNGs missing')
ok(len(list((P/'ANIMATIONS').glob('CODA_SAMPLE_*.png')))==48,'48 ending samples missing')
coda=J('ORIGINALS/FINAL_CODA_STORYBOARD_1200.json')
ok(coda['length_frames']==1200 and len(coda['stages'])==4 and coda['audio_channels']==2,'coda contract')
from PIL import Image
for name in ['STORYBOARD/FEMTON_RUM_KONTAKTARK.png','STORYBOARD/BEFRIELSEN_12_KEYFRAMES.png']:
 with Image.open(P/name) as im:ok(im.width>=160 and im.height>=212,'bad sheet')
for x in rooms:
 with Image.open(P/f'SCENES_160x212/{x["room"]:02d}_{x["source_id"]}_BRISTNING_CELL{x["hazard_cell"]:02d}.png') as im: ok(im.size==(160,212),'bad field geometry')
audio=J('TESTS/AUDIO_MODEL_TEST.json')
ok(len(audio['files'])==5 and audio['registered_pitches']>=10,'audio coverage')
for x in audio['files']:
 with wave.open(str(P/'AUDIO'/x['filename'])) as w:
  ok(w.getframerate()==31360 and w.getnchannels()==1 and w.getsampwidth()==2,'audio codec')
  ok(w.getnframes()==x['samples'],'audio samples')
score=J('ORIGINALS/CAMPAIGN_16_BAR_ORIGINAL_SCORE.json')
ok('bars' in score and len(score['bars'])==16,'score not 16 bars')
tech=(P/'ORIGINALS/THIRTY_ATARI_TECHNIQUES_REEVALUATED.csv').read_text()
ok(len(tech.splitlines())>=31,'30 techniques missing')
ledger=J('ORIGINALS/JOINT_NATIVE_RESOURCE_LEDGER_ESTIMATE.json')
ok(ledger['total_naive_independent_min_bytes']>310 and ledger['baseline_control_rom_sha256']=='8ebcb2aa371376005ae277d29b56146fcbd76650edffb6f2a6917bde1621f908','resource claims missing')
for rel in ['REPORT/MAIN_VIII_GRAPHICS_AUDIO_COMPLETE_REPORT.md','REPORT/HEALTH_NATIVE_QUALIFICATION_HANDOFF.md','REPORT/MAIN_VIII_ILLUSTRATED_DESIGN_ATLAS.pdf']:
 ok((P/rel).is_file(),'report missing')
try:
 from pypdf import PdfReader
 ok(len(PdfReader(str(P/'REPORT/MAIN_VIII_ILLUSTRATED_DESIGN_ATLAS.pdf')).pages)>=8,'PDF pages')
except ImportError: pass
print('SOURCE_ONLY_STATIC_PASS',len(rows),'manifest files / 15 rooms / 120+5400 P1 overlap / 8 cues / 36 death / 1200 coda / 5 WAV / original16bars; NATIVE_NOT_RUN')
