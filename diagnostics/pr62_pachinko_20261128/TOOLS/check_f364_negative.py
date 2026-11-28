#!/usr/bin/env python3
"""Check archived genuine Verification anomaly against one-frame Right-release negative control."""
import argparse, json, sys, zlib, zipfile
p=argparse.ArgumentParser(); p.add_argument('evidence_zip'); a=p.parse_args()
with zipfile.ZipFile(a.evidence_zip) as z:
    ref=json.loads(zlib.decompress(z.read('REFERENCE/VERIFICATION_PACED/run_0/trace.json.zlib')))
    own=json.loads(zlib.decompress(z.read('EVIDENCE/INPUT/drop_363/trace.json.zlib')))
assert len(ref['frame_records'])>=390 and len(own['state'])>=390
ram=sum(ref['frame_records'][i][2]==own['state'][i][1] for i in range(390))
fb=sum(ref['frame_records'][i][3]==own['state'][i][2] for i in range(390))
orig=[v for port,dev,idx,button,v in ref['input_callback_records'][363][2]
      if (port,dev,idx,button)==(0,1,0,7)]
forced=[v for port,dev,idx,button,v in own['callbacks'][363][1]
        if (port,dev,idx,button)==(0,1,0,7)]
result={'RAM_matches_out_of_390':ram,'framebuffer_matches_out_of_390':fb,
        'historical_callback_Right_f363':orig,'forced_callback_Right_f363':forced,
        'old_Stella_CPU_SWCHA':'NOT_MEASURED'}
print(json.dumps(result,indent=2))
assert ram==390 and fb==390 and orig==[1] and forced==[0]
