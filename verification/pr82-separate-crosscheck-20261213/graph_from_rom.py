"""Independent graph enumeration from actual ROM bytes; compare to locked oracle, not CPU emulation."""
from pathlib import Path
import hashlib,json,re,collections
R=Path(__file__).parent; B=(R/'testsrc/r3.bin').read_bytes();H=hashlib.sha256(B).hexdigest();assert H=='82d793896fa7afd86d61ea72fbdd6e36a0af8c2706afb193b0628b28394c0fbe';S={k:int(v,16) for k,v in re.findall(r'^([\w]+)\s+([0-9a-f]{4})\s',(R/'testsrc/r3.sym').read_text(),re.M)}
def data(n,l):p=4096+(S[n]&4095);return B[p:p+l]
M=json.loads((R/'testsrc/locked_maps.json').read_text());Q=json.loads((R/'oracle/results/oracle_states.json').read_text());D=json.loads((R/'oracle/inputs/FINAL_CAMPAIGN_DESIGN.json').read_text());delta=[(1,0),(0,1),(-1,0),(0,-1)];out=[]
for i,m in enumerate(M):
 mid=m['id'];o,h,a,g,z=[data(n,15)[i] for n in ('MapOwl','MapShade','MapDir','MapStone','HazardCell')];ix=data('MapOcc',15)[i];occ=data('Occ',90)[ix:ix+6];trees={p for p in range(48) if occ[p//8] & (1<<(p%8))};assert (o,h,a,g,z)==(m['owl'],m['hunter'],m['heading'],m['stone'],D['rooms'][i]['hazard_cell']) and trees==set(m['trees']);assert i!=9 or z==34
 def neighbor(p,d,obstacles):
  x,y=p%8,p//8;dx,dy=delta[d];x+=dx;y+=dy
  return y*8+x if 0<=x<8 and 0<=y<6 and y*8+x not in obstacles else None
 def shade(p,d,obstacles):
  for n in range(4):
   j=(d+n)%4;t=neighbor(p,j,obstacles)
   if t is not None:return t,j
  return p,d
 initial=(o,h,a);queue=collections.deque([initial]);seen={initial};rev=collections.defaultdict(list);edges=collections.Counter();expected={tuple(s['state']):s for s in Q[mid]};graph={}
 while queue:
  s=queue.popleft();o,h,a=s;rr=[]
  for d,(dx,dy) in enumerate(delta):
   path=[];p=o
   while o!=g:
    n=neighbor(p,d,trees|{h})
    if n is None:break
    path.append(n);p=n
   if o==g:k='terminal';t=s;f=half=None;df=False
   elif not path:k='blocked';t=s;f=half=None;df=False
   elif z in path:
    k='landing' if p==z else 'passage';t=None;df=False;f=half=None;cx=o%8*16+8;cy=o//8*32+16;hx=z%8*16;hy=z//8*32
    for n in range(1,len(path)*(8 if d%2 else 4)+1):
     x=cx+4*n*dx;y=cy+4*n*dy
     if f is None and hx<=x<=hx+16 and hy<=y<=hy+32:f=n
     if half is None and hx<=x<hx+16 and hy<=y<hy+32:half=n
    assert f is not None
   else:
    k='safe';nh,na=shade(h,a,trees|{p});t=(p,nh,na);df=(nh,na)!=shade(h,a,trees);f=half=None;rev[t].append(s)
    if t not in seen:seen.add(t);queue.append(t)
   e=expected[s]['edges'][d];assert (k,t,f,half,df)==(e['kind'],tuple(e['to']) if e['to'] is not None else None,e['contact_frame'],e['half_open_frame'],e['deflection']),(mid,s,d,k,t,e);assert path==e['path'];edges[k]+=1;edges['late']+=int(f!=half);rr.append((k,t))
  graph[s]=rr
 assert set(graph)==set(expected);dist={s:0 for s in seen if s[0]==g};q=collections.deque(dist)
 while q:
  t=q.popleft()
  for s in rev[t]:
   if s not in dist:dist[s]=dist[t]+1;q.append(s)
 assert len(dist)==len(graph) and all(dist[s]==expected[s]['distance'] for s in dist)
 out.append({'room':mid,'hazard':z,'states':len(graph),'edges':4*len(graph),'fatal':edges['landing']+edges['passage'],'late':edges['late'],'optimal':dist[initial],'maximum_recovery':max(dist.values()),'no_dead_end':True})
# Actual packed BCD values
for i,c in enumerate(json.loads((R/'testsrc/password_table.json').read_text())['codes']):assert [data('CodeHi',14)[i],data('CodeLo',14)[i]]==c['packed_bcd']
res={'rom_sha256':H,'scope':'New independent coordinate enumeration from bank1 ROM tables, not instruction execution','rooms':out,'totals':{k:sum(r[k] for r in out) for k in ('states','edges','fatal','late')},'codes':14,'pass':True};print(json.dumps(res,indent=2));(R/'graph_from_rom.json').write_text(json.dumps(res,indent=2))
