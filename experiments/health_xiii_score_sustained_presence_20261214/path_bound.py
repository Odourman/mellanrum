from wcet import *
# partition logic into disjoint exits. Heavy loops separately enumerated from actual ROM bytes.
points={k:addr(1,k) for k in ('Command','OwlDone','ReturnRender')}
result={}
for k,a in points.items():
 v=bound(0x1000,(a,),excluded=tuple(x for x in points.values() if x!=a));result[k]={'cycles':v[0],'path':[f'{x:04x}' for x in v[2]]};print(k,v[0])
v=bound(points['ReturnRender'],(0x1fc0,));result['publish']={'cycles':v[0],'path':[f'{x:04x}' for x in v[2]]};print('publish',v[0]);(P/'prefix_bounds.json').write_text(json.dumps(result,indent=2))
