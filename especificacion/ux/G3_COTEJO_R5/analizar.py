import pandas as pd, json, sys, hashlib, pathlib
root=pathlib.Path(sys.argv[1])
D={n:pd.read_csv(root/(n+'(1).tsv'),sep='\t',dtype=str,keep_default_na=False) for n in ['metadata','prefabs','associations','materials','meshes','properties','vertices','part_fields','issues']}
f,a,m,s,p,v,r,e=[D[n] for n in ['prefabs','associations','materials','meshes','properties','vertices','part_fields','issues']]
meta=dict(D['metadata'].values)
assert int(meta['exported_prefabs'])==int(meta['loaded_slots'])==len(f)
assert len(a)==int(meta['association_rows']) and len(e)==int(meta['issues'])
assert f.prefab_index.is_unique and m.material_id.is_unique and s.mesh_id.is_unique
expected={f"{x.prefab_index}:{kind}:{i}" for x in f.itertuples() for kind,ct in [('segment',x.segment_slots),('node',x.node_slots)] for i in range(int(ct))}
assert set(a.part_key)==expected==set(r.part_key)
assert not a.duplicated(['part_key','role']).any() and len(a)==len(expected)*3
assert set(a.mesh_id)==set(s.mesh_id) and set(a.material_id)==set(m.material_id)
assert set(p.material_id)==set(m.material_id) and not p.duplicated(['material_id','property']).any()
assert set(v.mesh_id)<=set(s.mesh_id) and not v.duplicated(['mesh_id','vertex_index']).any()
assert all(len(d)==len(d.drop_duplicates()) for d in D.values())
read=s[s.is_readable=='True']; unread=s[s.is_readable=='False']
assert set(unread.mesh_id)==set(e.key) and len(unread)==int(meta['unreadable_meshes'])
g=v.groupby('mesh_id').vertex_index.agg(['size',lambda x: x.astype(int).min(),lambda x:x.astype(int).max()]); g.columns=['size','min','max']
assert (g.loc[read.mesh_id,'size'].values==read.vertex_count.astype(int).values).all()
assert (g['min']==0).all() and (g['max']==g['size']-1).all()
assert not set(unread.mesh_id)&set(v.mesh_id)
assert set(p.assignment_origin)=={'unknown'}
a=a.merge(m,on='material_id').merge(s,on='mesh_id'); a['prefab_index']=a.part_key.str.split(':').str[0]; a=a.merge(f,on='prefab_index')
q=a.pivot(index='part_key',columns='role',values='shader_name'); dif=q[q.Main_native!=q.LOD]; alias=q[q.Main_native!=q.Main_alias]
print('counts', {n:len(d) for n,d in D.items()},'total',sum(map(len,D.values())))
print('native vs lod',len(dif),dif.index.str.split(':').str[1].value_counts().to_dict(), 'alias shader',len(alias))
print(dif.to_string())
for field in ['mesh_id','material_id']:
 z=a.pivot(index='part_key',columns='role',values=field); print(field, 'native alias different',sum(z.Main_native!=z.Main_alias))
print('property states by shader\n',p.merge(m,on='material_id').groupby(['shader_name','property','state']).size().to_string())
b=a[a.role.isin(['Main_native','LOD'])].merge(p[p.state=='effective_texture'],on='material_id')
for role,limit in [('Main_native',2048),('LOD',512)]:
 x=b[b.role==role].copy(); x['w']=x.width.astype(int); x['h']=x.height.astype(int); print('dimensions',role,len(x), 'max',x.w.max(),x.h.max(),'over',sum((x.w>limit)|(x.h>limit)),'rectangular',sum(x.w!=x.h),'unique textures over',x[(x.w>limit)|(x.h>limit)].texture_id.nunique()); print(x[(x.w>limit)|(x.h>limit)][['prefab_name','shader_name','property','width','height']].drop_duplicates().head(12).to_string(index=False))
wire=a[a.shader_name=='Custom/Net/Electricity']; print('wire assoc',len(wire),'mesh count',wire.mesh_id.nunique(),'examples',wire[wire.prefab_index.isin(['273','276'])][['part_key','role','mesh_id','name_y','material_id','name_x','shader_name']].to_string(index=False))
for mesh in wire[wire.prefab_index.isin(['273','276'])].mesh_id.unique():
 x=v[v.mesh_id==mesh]; print('wire mesh',mesh,len(x), {c:(x[c].replace('',float('nan')).astype(float).min(),x[c].replace('',float('nan')).astype(float).max()) for c in ['x','y','z','u','v','r8','g8','b8','a8']})
print('MAGENTA',sum((v.r8=='255')&(v.g8=='0')&(v.b8=='255')))
print('PILOT',a[(a.prefab_index.isin(['0','273','276'])) & (a.role=='Main_native')][['part_key','shader_name','material_id','mesh_id']].to_string(index=False))
print('sha256', {i.name:hashlib.sha256(i.read_bytes()).hexdigest() for i in root.iterdir() if i.is_file()})
