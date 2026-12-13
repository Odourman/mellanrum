from gopher_harness import *
res=[]
for b in range(4):
 s=go(['STEP FRAME','TV FRAME','STEP FRAME','TV FRAME','STEP FRAME','TV FRAME','CPU','RAM'],f'start_bank{b}',bank=b)
 r=[int(x) for x in re.findall(r'total: (\d+)',s)];print(b,r);assert r[-2:]==[262,262],r
 res.append({'startup_bank':b,'raster_samples':r,'errors':[l for l in s.splitlines() if l.startswith('*')]})
(R/'startup_bank_fixed.json').write_text(json.dumps(res,indent=2));assert not any(x['errors'] for x in res)
