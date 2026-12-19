"""Conservative first RIOT-poll margins from actual bus trace, not WCET."""
import json,sys,collections as C
g=sys.argv[1]
a=C.defaultdict(list);last=None
for line in open(g):
 n,f,l,c,reg,v,pc=line.split();f,l,c,v=int(f),int(l),int(c),int(v,16)
 t=((f*262+l)*228+c)//3
 if reg=='296':last=f,t,v
 if reg=='284' and f>0 and last and 0<=t-last[1]<=4096:
  a[pc].append((64*last[2]-(t-last[1]),v,f,last[2],t-last[1]))
assert len(a)==4 and min(map(min,a.values()))[0]>0
out={k:{'min_cycles_before_potential_underflow':min(v)[0],'min_intim':min(r[1] for r in v),'max_intim':max(r[1] for r in v),'polls':len(v),'worst_observed_frame':min(v)[2],'elapsed_cpu_cycles_at_minimum_margin':min(v)[4]} for k,v in sorted(a.items())}
print(json.dumps(out,indent=2))
