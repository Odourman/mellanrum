#!/usr/bin/env python3
"""Source-built variant validation, actual cold processes; no product writes."""
import csv, hashlib, os, pathlib, subprocess, sys, json
exe,stock,patched,rom,profiles,out=map(lambda x:pathlib.Path(x).resolve(),sys.argv[1:])
out.mkdir(parents=True,exist_ok=False)
def run(name,core,profile,latch=False,trace=False):
    d=out/name;d.mkdir()
    env=dict(os.environ)
    for k in ("MELLANRUM_SOURCE_LATCHED","MELLANRUM_SOURCE_TRACE"):env.pop(k,None)
    if latch:env["MELLANRUM_SOURCE_LATCHED"]="1"
    if trace:env["MELLANRUM_SOURCE_TRACE"]="1"
    with (d/"log").open("wb") as f:
        subprocess.run([str(exe),str(core),str(rom),str(profiles/(profile+".mask")),str(d/"trace.tsv"),str(d)],env=env,stdout=f,stderr=f,check=True)
    raw=(d/"trace.tsv").read_bytes()
    rows=list(csv.DictReader(raw.decode().splitlines(),delimiter="\t"))
    assert len(rows)==len((profiles/(profile+".mask")).read_text().split()),name
    assert all(int(r["poll"])>=1 and int(r["video"])==1 for r in rows),name
    bus=[l.split("\t") for l in (d/"log").read_text().splitlines() if l.startswith("LABBUS\t")]
    if trace:assert bus,name
    return hashlib.sha256(raw).hexdigest(),bus,rows
def normalized(bus):
    return [(b[1],b[2], int(b[3],16)&(128 if int(b[2],16)&0x1080==0 else 255),*b[4:]) for b in bus]
results={}
for profile,n in (("idle",8),("paced",20),("random",20),("drop",3),("shift",3),("fire",3)):
    group=[run(f"{profile}-{i}",patched,profile,True,True) for i in range(n)]
    results[profile]={"runs":n,"distinct_trace":len({g[0] for g in group}),"distinct_bus":len({str(normalized(g[1])) for g in group})}
    assert results[profile]["distinct_trace"]==results[profile]["distinct_bus"]==1,results
    if profile=="paced":baseline=group[0]
    if profile in ("drop","shift","fire"):
        assert group[0][0]!=baseline[0],profile
        # Check real bus at matching CPU cycle/address; require expected controller bit divergence.
        a={(x[1],x[2]):int(x[3],16) for x in baseline[1]}
        bit=128 if profile in ("drop","fire") else 240
        diff=[]
        for x in group[0][1]:
            addr=int(x[2],16); key=(x[1],x[2])
            target=(addr&0x1080==0 and addr&15==12) if profile=="fire" else (addr&0x1287==0x280)
            if target and key in a and (a[key]^int(x[3],16))&bit:diff.append([*key,a[key],int(x[3],16)])
        assert diff,profile
        results[profile]["first_bus_difference"]=diff[0]
for profile in ("idle","paced","random"):
    traced=run("parity-"+profile+"-trace",patched,profile,True,True)
    fast=run("parity-"+profile+"-fast",patched,profile,True,False)
    assert traced[0]==fast[0],profile
results["latched_trace_fast_parity"]=True
a=run("stock-idle",stock,"idle")
b=run("patched-normal-idle",patched,"idle")
assert a[0]==b[0],"normal idle stock parity"
results["stock_normal_idle_parity"]=True
c=run("campaign",patched,"campaign",True,False)
wins=set()
for r in c[2]:
    ram=bytes.fromhex(r["ram"])
    if ram[0x38]==2:wins.add(ram[0x39])
assert wins==set(range(15)) and any(bytes.fromhex(r["ram"])[0x38]==3 for r in c[2]) and bytes.fromhex(c[2][-1]["ram"])[0x38]==0
results["campaign"]={"wins":len(wins),"frames":len(c[2])}
(out/"RESULTS.json").write_text(json.dumps(results,indent=2))
print(json.dumps(results,indent=2))
