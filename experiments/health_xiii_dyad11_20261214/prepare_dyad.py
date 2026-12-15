#!/usr/bin/env python3
"""Prepared deterministic integration, gated on the actual approved JSON.
This program is NOT a completed DYAD11 implementation. The approved JSON was
not accessible at preparation time; schema adapter must fail closed if unclear.
"""
import argparse, hashlib, json, pathlib, re, shutil, subprocess, collections
M1_SHA='bac2ea7cf901d0ca9f671b2398af5a3915f1f1be2c33bb18527b3131cac65ca3'
SCORE_SHA='96b0bb7d5e90ef7ea438375747a5133e5aafbe6a9e9172bf127879a1b2c02f82'

def sha(b):return hashlib.sha256(b).hexdigest()
def read_steps(score, ids):
    """Accept only unambiguous exact seven-register rows, indexed by room id.
    No inferred note conversions, ordering, duration or release values.
    If actual schema uses another structure, explicitly adapt after inspection.
    """
    assert isinstance(score,list) and len(score)==15
    assert [r['room'].split('_',1)[0] for r in score]==ids
    return [[tuple(t) for t in r['steps']] for r in score]

def tables(rooms):
    assert len(rooms)==15 and all(len(r)==64 for r in rooms) and len(set(map(tuple,rooms)))==15
    allsteps=[x for r in rooms for x in r]
    for c0,f0,v0,c1,f1,v1,r in allsteps:
        assert 0<=c0<=15 and 0<=c1<=15 and 0<=f0<=31 and 0<=f1<=31 and v0==1 and v1 in (0,1) and r in (0,1)
    pairs=list(dict.fromkeys(allsteps)); bass=list(dict.fromkeys(t[:3] for t in pairs)); upper=list(dict.fromkeys(t[3:] for t in pairs));assert (len(pairs),len(bass),len(upper))==(42,6,19),(len(pairs),len(bass),len(upper))
    def pad(l,n):assert len(l)<=n;return l+[0]*(n-len(l))
    out={'ScorePair0':pad([bass.index(p[:3]) for p in pairs],256),'ScorePair1':pad([upper.index(p[3:]) for p in pairs],256)}
    out.update({f'RoomScore{i}':[pairs.index(t) for t in room] for i,room in enumerate(rooms)})
    for j,k in enumerate(('ScoreC0','ScoreF0','ScoreV0')):out[k]=pad([t[j] for t in bass],17)
    for j,k in enumerate(('ScoreC1','ScoreF1','ScoreV1','ScoreR1')):out[k]=pad([t[j] for t in upper],37)
    return out

def decode(rom,sym):
    def rd(k,i):return rom[(sym[k]&4095)+i]
    def step(p):
        a,b=rd('ScorePair0',p),rd('ScorePair1',p)
        return tuple(rd(k,a) for k in ('ScoreC0','ScoreF0','ScoreV0'))+tuple(rd(k,b) for k in ('ScoreC1','ScoreF1','ScoreV1','ScoreR1'))
    return [[step(rd(f'RoomScore{i}',j)) for j in range(64)] for i in range(15)]

def asm(t):
    return ''.join(k+':\n'+''.join(' byte '+','.join(f'${v:02x}' for v in vs[j:j+16])+'\n' for j in range(0,len(vs),16)) for k,vs in t.items())

def symread(p):return {k:int(v,16) for k,v in re.findall(r'^(\w+)\s+([0-9a-f]{4})\s',p.read_text(),re.M)}

def main():
    a=argparse.ArgumentParser();a.add_argument('--score',type=pathlib.Path,required=True);a.add_argument('--base',type=pathlib.Path,required=True);a.add_argument('--dasm',type=pathlib.Path,required=True);a.add_argument('--output',type=pathlib.Path,required=True);p=a.parse_args()
    raw=p.score.read_bytes();assert sha(raw)==SCORE_SHA,'wrong or unapproved score JSON'
    base=(p.base/'r3.bin').read_bytes();assert len(base)==16384 and sha(base)==M1_SHA
    ids=[m['id'] for m in json.loads((p.base/'locked_maps.json').read_text())];rooms=read_steps(json.loads(raw),ids);t=tables(rooms)
    # No output until all design checks passed. Fresh output dir only.
    assert not p.output.exists();p.output.mkdir(parents=True)
    for f in p.base.iterdir():
        if f.suffix in ('.inc','.asm','.json') or f.name=='r3.sym':shutil.copyfile(f,p.output/f.name)
    s=(p.output/'music_original.inc').read_text();before,rest=s.split('ScorePair0:\n');old,after=rest.split('ScoreLo:');before=before.replace(' lda ScoreV0,x\n ldy presencePhase\n cpy #$c0\n bcc ScoreBassReady\n sec\n sbc #1\n',' lda ScoreV0,x\n ldy presencePhase\n cpy #$c0\n bcc ScoreBassReady\n sec\n sbc #0\n');assert 'sbc #0\nScoreBassReady:' in before
    (p.output/'music_original.inc').write_text(before+asm(t)+'ScoreLo:'+after)
    for i in ('a','b'):subprocess.run([str(p.dasm.resolve()),'main.asm','-f3',f'-obuild_{i}.bin',f'-lbuild_{i}.lst',f'-sbuild_{i}.sym'],cwd=p.output,check=True)
    candidate=(p.output/'build_a.bin').read_bytes(); assert len(candidate)==16384 and candidate==(p.output/'build_b.bin').read_bytes()
    sym=symread(p.output/'build_a.sym');bs=symread(p.base/'r3.sym');assert sym==bs, 'layout differs';assert decode(candidate,sym)==rooms,'decoded score mismatch'
    assert candidate[4096:]==base[4096:];allowed=set(range(0x700,0xd87))|{0x55b};diff=[i for i,(a,b) in enumerate(zip(candidate,base)) if a!=b];assert set(diff)<=allowed
    assert candidate[0x55a:0x55c]==b'\xe9\x00'
    # Branch sequence, code addresses and all other protected bytes preserved.
    (p.output/'r3.bin').write_bytes(candidate);shutil.copyfile(p.output/'build_a.sym',p.output/'r3.sym')
    (p.output/'receipt.json').write_text(json.dumps({'status':'BUILD_PASS_PENDING_NATIVE','source_score_sha256':sha(raw),'m1_sha256':sha(base),'candidate_sha256':sha(candidate),'exact_steps':960,'diff_offsets':diff,'symbol_table_identical':True,'banks_1_2_3_identical':True,'table_lengths':{k:len(v) for k,v in t.items()}},indent=2));print('Build pass, native qualification NOT_RUN',sha(candidate))
if __name__=='__main__':main()
