import bpy, bmesh,sys,json,statistics
v=sys.argv[-1]
s=bpy.context.scene
o=s.objects['Envelope']; c=o.modifiers[0];o.modifiers[-1].show_viewport=False
assert c.settings.use_pressure and c.settings.use_pressure_volume and not c.point_cache.is_baked
if v=='off':c.settings.use_pressure=False
if v=='combo':c.settings.pressure_factor*=.9
if v in ('reduced','combo'):
 for f,k in [(1,1.),(7,1.),(18,1.22),(34,1.99),(49,2.97),(63,3.79),(75,4.18),(85,4.03),(96,4.03)]:
  c.settings.target_volume=o['rest_volume_m3']*(1+(k-1)*.75)
  c.settings.keyframe_insert(data_path='target_volume',frame=f,group='Air charge')
idx=o.vertex_groups['Bound lip'].index
pins=[p.index for p in o.data.vertices for g in p.groups if g.group==idx and g.weight>.999]
vol=[];drift=[];extent=[]
for frame in range(1,97):
 s.frame_set(frame);bpy.context.view_layer.update();me=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
 extent.append([min(p.co.z for p in me.vertices),max(p.co.z for p in me.vertices)]);b=bmesh.new();b.from_mesh(me);assert all(e.is_manifold for e in b.edges);vol.append(b.calc_volume(signed=True));b.free()
 drift.append(max((me.vertices[j].co-o.data.vertices[j].co).length for j in pins))
json.dump(dict(bounds_z=extent,volumes=vol,ratio=statistics.mean(vol[-6:])/vol[0],max_pin=max(drift)),open(v+'.json','w'))
