# Read-only cad.inspect eval body for the recorded candidate; does not publish geometry.
import numpy as np, json
from manifold3d import Mesh,Manifold
p=part("dog_shell")
def sm(shape):
 if not hasattr(shape,"tessellate"):shape=Compound(list(shape))
 vs,fs=shape.tessellate(.02)
 xyz=np.array([[v.X,v.Y,v.Z] for v in vs])
 u,inv=np.unique(np.round(xyz,5),axis=0,return_inverse=True)
 t=inv[np.asarray(fs,dtype=np.int64)]
 t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])]
 m=Manifold(Mesh(vert_properties=u.astype(np.float32),tri_verts=t.astype(np.uint32)))
 assert str(m.status()).endswith("NoError"),str(m.status())
 return m
def local(name):
 return object(name).translate((0,-.31952956691384315,-2.8808291927031418)).rotate(Axis.X,-27.3641357421875)
base=sm(p.lower_back_cover.cut(p.latch_arm,p.latch_hook))
def arm(d):
 sections=[]
 for f in [0,.25,.5,.75,1]:
  x=p.detent_x-d*f*f*(3-f)/2
  z=p.detent_top-f*p.lower_detent_beam_l
  sections.append(Plane(origin=(x,p.detent_y,z))*Rectangle(p.lower_detent_beam_t,p.lower_detent_beam_w))
 return sm(loft(sections))
hook=sm(p.latch_hook)
fixed_names=["rigid_shell","rear_cover","fan_axial_stops","delta_blower","pcb_fullspeed_draft_review","fan_carrier","fan_isolators","battery_pack","usb_c_receptacle"]
fixed={n:sm(local(n)) for n in fixed_names}
cart_names=["back_button","button_guide","button_retainer"]
cart=sm(local(cart_names[0]))
for n in cart_names[1:]:cart+=sm(local(n))
shell=fixed["rigid_shell"]
release=[]
for d in np.arange(0,.5001,.05):
 mover=base+arm(float(d))+hook.translate((-float(d),0,0))
 release.append([round(float(d),3),(mover^shell).volume()])
released=base+arm(.5)+hook.translate((-.5,0,0))+cart
maxima={n:[0,0] for n in fixed}
for dy in np.arange(0,32.0001,.25):
 moving=released.translate((0,float(dy),0))
 for n,st in fixed.items():
  v=(moving^st).volume()
  if v>maxima[n][1]:maxima[n]=[round(float(dy),3),v]
free_return=base+arm(0)+hook+cart
return_hit=max((free_return.translate((0,float(y),0))^shell).volume() for y in np.arange(7,32.001,.25))
nominal=base+arm(0)+hook+cart
locked=[]
for dy in np.arange(0,1.0001,.05):locked.append([round(float(dy),3),(nominal.translate((0,float(dy),0))^shell).volume()])
rays=[]
for z in [-28,-26,-24,-22]:
 for x in [-7,-6,6,7]:
  try:
   section=p.lower_back_cover.intersect(Edge.make_line((x,10,z),(x,45,z)))
   segments=[e.length for e in section.edges()]
   rays.append([x,z,segments])
  except Exception as e:rays.append([x,z,str(e)])
tail_missing=p.tail.cut(p.lower_service_shell)
guards=[p.volume_of(g.cut(p.body)) for g in [p.slot_guard,p.keeper_guard]]
print("WALL_AND_TAIL",json.dumps({"tail_missing_mm3":p.volume_of(tail_missing),"guards_outside_mm3":guards,"cover_y_ray_wall_lengths_mm":rays,"locked_path_y_volume":locked}))
print(json.dumps({"release_in_place_mm_volume":release,"held_release_cover_plus_cartridge_path_mm":32,"step_mm":.25,"tessellation_mm":.02,"max_overlap_by_fixed":maxima,"recovered_arm_after_7mm_max_overlap":return_hit,"start_bbox":released.bounding_box(),"end_bbox":released.translate((0,32,0)).bounding_box(),"fixed_shell_bbox":shell.bounding_box()}))

