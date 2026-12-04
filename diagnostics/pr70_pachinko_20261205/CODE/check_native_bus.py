#!/usr/bin/env python3
"""Read and compare ORIGINAL native Stella CPU-bus and frontend input TSV from evidence ZIP extract. Read-only; no ROM POKE."""
import sys,pathlib,csv,json
R=pathlib.Path(sys.argv[1])/'EVIDENCE/FRI_BUS_20'
def rows(name,kind):
    with (R/name/kind).open() as f:return list(csv.DictReader(f,delimiter='\t'))
base=rows('run_00','trace.tsv')
for run,frame,cyc in [('run_08',618,'12287230'),('run_19',621,'12346966')]:
    other=rows(run,'trace.tsv')
    assert base[frame]['mask']==other[frame]['mask']
    assert base[frame]['callback']==other[frame]['callback']
    print(run,'frame',frame,'RAM equal:',base[frame]['ram']==other[frame]['ram'])
    a=[r for r in rows('run_00','bus.tsv') if r['frame']==str(frame) and r['cycle']==cyc and r['addr']=='0280']
    b=[r for r in rows(run,'bus.tsv') if r['frame']==str(frame) and r['cycle']==cyc and r['addr']=='0280']
    assert len(a)==len(b)==1 and a[0]['value']=='df' and b[0]['value']=='ff'
    print('Actual CPU SWCHA: baseline',a[0]['value'],'anomalous',b[0]['value'])
print('PASS: confirmed true CPU bus divergence, source core vs adapter INCONCLUSIVE')