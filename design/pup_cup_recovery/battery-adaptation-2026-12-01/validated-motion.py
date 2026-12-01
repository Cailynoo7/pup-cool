import numpy as np,json
from math import acos,cos,sin,radians
from manifold3d import Mesh,Manifold
p=part("dog_shell")
def sm(shape):
 if not hasattr(shape,"tessellate"):shape=Compound(list(shape))
 vs,fs=shape.tessellate(.02)
 xyz=np.array([[v.X,v.Y,v.Z] for v in vs]);u,inv=np.unique(np.round(xyz,5),axis=0,return_inverse=True)
 t=inv[np.asarray(fs,dtype=np.int64)]
 t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])]
 m=Manifold(Mesh(vert_properties=u.astype(np.float32),tri_verts=t.astype(np.uint32)))
 assert str(m.status()).endswith("NoError"),str(m.status())
 return m
def local(name):
 return object(name).translate((0,-.31952956691384315,-2.8808291927031418)).rotate(Axis.X,-27.3641357421875)
def vol(shape):return sum(s.volume for s in shape.solids()) if shape else 0
def tube(path,r):return sweep(Plane(origin=path.position_at(0),z_dir=path.tangent_at(0))*Circle(r),path=path)
def rounded_route(points,radii):
 pts=[Vector(*p) for p in points];pieces=[];last=pts[0]
 for i,radius in enumerate(radii,1):
  u=(pts[i]-pts[i-1]).normalized();v=(pts[i+1]-pts[i]).normalized()
  angle=acos(max(-1,min(1,u.dot(v))))
  dist=radius*__import__("math").tan(angle/2)
  a=pts[i]-u*dist;b=pts[i]+v*dist
  assert dist<(pts[i]-pts[i-1]).length and dist<(pts[i+1]-pts[i]).length
  center=pts[i]+(-u+v).normalized()*(radius/cos(angle/2))
  mid=center+((a-center).normalized()+(b-center).normalized()).normalized()*radius
  if (a-last).length>1e-6:pieces.append(Line(last,a))
  pieces.append(ThreePointArc(a,mid,b));last=b
 if (pts[-1]-last).length>1e-6:pieces.append(Line(last,pts[-1]))
 return Wire([e for s in pieces for e in s.edges()])
def route_tube(path,radius):
 return sweep(Plane(origin=path.position_at(0),z_dir=path.tangent_at(0))*Circle(radius),path=path)
def lead_loop_space(x,width,r,front,y,z,rounding=0):
 seg=[Line((front,z-r),(y,z-r)),ThreePointArc((y,z-r),(y+r,z),(y,z+r)),Line((y,z+r),(front,z+r)),Line((front,z+r),(front,z-r))]
 f=Face(Wire([e for s in seg for e in s.edges()]))
 plane=Plane(origin=(x,0,0),x_dir=(0,1,0),z_dir=(1,0,0))
 result=extrude(plane*f,amount=width)
 return fillet(result.edges(),rounding) if rounding else result

fixed_names=["rigid_shell","rear_cover","fan_axial_stops","delta_blower","pcb_fullspeed_draft_review","fan_carrier","fan_isolators","battery_pack","usb_c_receptacle"]
local_shapes={n:local(n) for n in fixed_names}
fixed={n:sm(s) for n,s in local_shapes.items()}
frame=Pos(p.electronics_cavity_battery_x,p.electronics_cavity_battery_y,p.electronics_cavity_battery_z)*Rot(X=p.electronics_cavity_battery_pitch)
sensor=frame*Pos(-4.85,6,-5)*Box(3,3.8,6)
film=frame*Pos(-3.25,6,-5)*Box(.2,4.4,6.6)
leads=frame*Pos(-4.85,6,7.75)*Box(1.2,3.8,19.5)
sensor_splices=Compound([frame*Pos(-4.85,y,8)*Cylinder(1,8) for y in [4.73,7.27]])
plug=Pos(6.335,23.96,4.5)*Box(4.5,7,5.8)
splices=Compound([Pos(-18,y,-1)*Cylinder(1,8) for y in [31.2,34.2]])
ntcpath=rounded_route([[-18,27,3.5],[-18,24,10.55],[-5,24,10.55]],[3])
batpath=rounded_route([[-18,27,3.5],[-18,24,10.55],[-5,24,10.55],[-5,30.4,4.5],[6.335,29.3,4.5],[6.335,26.81,4.5]],[3,3,3,2.7])
ntcwire=tube(ntcpath,1.3);batwire=tube(batpath,1.1)
loop_path=Wire([ThreePointArc((-16,35,6.19),(-13,38,6.19),(-10,35,6.19))])
loop=tube(loop_path,.9)
extra_shapes={"PH_housing_envelope":plug,"TH1_body":sensor,"TH1_lead_insulation_envelope":leads,"TH1_splice_envelopes":sensor_splices,"battery_splices":splices,"NTC_4wire_corridor":ntcwire,"BAT_2wire_corridor":batwire,"lead_loop_stow_envelope":loop}
extra={n:sm(s) for n,s in extra_shapes.items()}
cart_names=["back_button","button_guide","button_retainer"]
cart_shapes={n:local(n) for n in cart_names}
cart=sm(cart_shapes[cart_names[0]])
for n in cart_names[1:]:cart+=sm(cart_shapes[n])
base_cover=sm(p.lower_back_cover.cut(p.latch_arm,p.latch_hook))
def arm(d):
 secs=[]
 for f in [0,.25,.5,.75,1]:
  x=p.detent_x-d*f*f*(3-f)/2;z=p.detent_top-f*p.lower_detent_beam_l
  secs.append(Plane(origin=(x,p.detent_y,z))*Rectangle(p.lower_detent_beam_t,p.lower_detent_beam_w))
 return sm(loft(secs))
hook=sm(p.latch_hook)
shell=fixed["rigid_shell"]
release=[]
for d in np.arange(0,.5001,.05):
 mover=base_cover+arm(float(d))+hook.translate((-float(d),0,0))
 release.append([round(float(d),3),(mover^shell).volume()])
released=base_cover+arm(.5)+hook.translate((-.5,0,0))+cart
maxima={n:[0,0] for n in {**fixed,**extra}}
for dy in np.arange(0,40.0001,.25):
 moved=released.translate((0,float(dy),0))
 for n,st in {**fixed,**extra}.items():
  v=(moved^st).volume()
  if v>maxima[n][1]:maxima[n]=[round(float(dy),3),v]
restored=base_cover+arm(0)+hook+cart
return_hit=max((restored.translate((0,float(y),0))^shell).volume() for y in np.arange(7,40.001,.25))
locked=[(float(y),(restored.translate((0,float(y),0))^shell).volume()) for y in [.25,.35,.5,1]]
print("COVER_RESULT",json.dumps(dict(release=release,maxima=maxima,arm_return_after_7mm=return_hit,locked_pull=locked)))
# Conservative PH envelope excludes its own known header only; all other board solids remain.
j2box=Pos(6.2855,21.16,4.5)*Box(5.502,8.601,7.901)
pcb_other=fixed["pcb_fullspeed_draft_review"]-sm(j2box)
against_ph={n:m for n,m in fixed.items() if n!="pcb_fullspeed_draft_review"};against_ph["PCB_except_J2"]=pcb_other
tool=sm(Compound([Pos(x,26.21,4.5)*Box(.4,1,3) for x in [3.885,8.785]]))
ph_with_tool=extra["PH_housing_envelope"]+tool
phmax={n:0 for n in against_ph}
for dy in np.arange(0,16.001,.25):
 moved=ph_with_tool.translate((0,float(dy),0))
 for n,st in against_ph.items():phmax[n]=max(phmax[n],(moved^st).volume())
print("PH_WITHDRAW_RESULT",json.dumps(phmax))
# Across at Y+16 keeps the loose plug behind the battery; then lower to the carrying position.
ph2max={n:0 for n in fixed}
for dx in np.arange(0,19.3351,.25):
 moved=extra["PH_housing_envelope"].translate((-float(dx),16,0))
 for n,st in fixed.items():ph2max[n]=max(ph2max[n],(moved^st).volume())
for dz in np.arange(0,9.5001,.25):
 moved=extra["PH_housing_envelope"].translate((-19.335,16,-float(dz)))
 for n,st in fixed.items():ph2max[n]=max(ph2max[n],(moved^st).volume())
# Peel the replaceable thermal fixing and park TH1 0.2mm toward -X before battery service.
parked_sensor=sm(sensor.translate((-.2,0,0)))
parked_leads=sm(leads.translate((-.2,0,0)))
parked_sensor_splices=sm(sensor_splices.translate((-.2,0,0)))
battery_mover=fixed["battery_pack"]+sm(film)+extra["battery_splices"]+extra["lead_loop_stow_envelope"]+extra["PH_housing_envelope"].translate((-19.335,16,-9.5))
battery_against={n:m for n,m in fixed.items() if n!="battery_pack"}
battery_against["parked_TH1"]=parked_sensor;battery_against["parked_TH1_leads"]=parked_leads;battery_against["parked_TH1_splices"]=parked_sensor_splices;battery_against["NTC_corridor"]=extra["NTC_4wire_corridor"]
batmax={n:0 for n in battery_against}
for dy in np.arange(0,40.001,.25):
 moved=battery_mover.translate((0,float(dy),0))
 for n,st in battery_against.items():batmax[n]=max(batmax[n],(moved^st).volume())
print("BATTERY_RESULT",json.dumps(dict(PH_park=ph2max,battery_exit=batmax)))
# PCB and its still-wired, untaped TH1 can be carried together after the battery is removed.
pcb_mover=fixed["pcb_fullspeed_draft_review"]+parked_sensor+parked_leads+parked_sensor_splices
pcb_against={n:m for n,m in fixed.items() if n not in ["battery_pack","pcb_fullspeed_draft_review"]}
pcbmax={n:0 for n in pcb_against}
poses=[(0,float(y),0) for y in np.arange(0,14.001,.25)]
poses += [(float(x),14,0) for x in np.arange(.25,6.5001,.25)]
poses += [(6.5,float(y),0) for y in np.arange(14.25,40.001,.25)]
for shift in poses:
 moved=pcb_mover.translate(shift)
 for n,st in pcb_against.items():pcbmax[n]=max(pcbmax[n],(moved^st).volume())
tail_exposed_lost=p.tail_newly_hidden_volume
tail_missing=vol(p.tail.cut(p.lower_service_shell))

# Final common-frame reference-cup check, including its handle.
outer=Pos(0,-40,-32.5)*Cylinder(43.5,65);inside=Pos(0,-40,-29.5)*Cylinder(40,63)
hp=Plane(origin=(48,-36,-32.5),x_dir=(1,0,0),z_dir=(0,-1,0))
handle=extrude(hp*(SlotOverall(36,24,rotation=90)-SlotOverall(26,14,rotation=90)),amount=8)
cup=sm(Pos(0,0,.001)*((outer+handle)-inside))
real_names=fixed_names+cart_names+["lower_back_cover"]
cup_hits={n:(sm(object(n))^cup).volume() for n in real_names}
probe_static={}
for name,m in extra.items():
 row={}
 for n,st in fixed.items():
  if name=="PH_housing_envelope" and n=="pcb_fullspeed_draft_review":st=pcb_other
  v=(m^st).volume()
  if v>.001:row[n]=v
 for n,sh in cart_shapes.items():
  v=(m^sm(sh)).volume()
  if v>.001:row[n]=v
 v=(m^sm(p.lower_back_cover)).volume()
 if v>.001:row["lower_back_cover"]=v
 probe_static[name]=row
print("FINAL_EXTRA",json.dumps(dict(reference_cup_shared_mm3=cup_hits,probe_static_shared_mm3=probe_static)))

inventory={}
for n in ["rigid_shell","rear_cover","lower_back_cover","fan_carrier","fan_isolators","fan_axial_stops","back_button","button_guide","button_retainer"]:
 sh=object(n);b=sh.bounding_box()
 inventory[n]=dict(solids=len(sh.solids()),size_mm=list(b.size),volume_mm3=vol(sh))
print("VALIDATION_RESULT",json.dumps(dict(revision_parameters=dict(blend_top=p.battery_neck_blend_top,wire_wall=p.wire_wall_measured),precision=dict(mesh_mm=.02,translation_step_mm=.25,vertex_weld_mm=.00001),release_samples=release,cover_path_maxima=maxima,arm_return_after_7mm=return_hit,locked_pull_samples=locked,PH_withdraw_maxima=phmax,PH_park_maxima=ph2max,battery_bundle_exit_maxima=batmax,PCB_TH1_exit_maxima=pcbmax,tail_missing_mm3=tail_missing,exposed_tail_covered_by_expansion_mm3=tail_exposed_lost,wire_route_lengths_mm=dict(NTC=ntcpath.length,BAT=batpath.length),inventory=inventory)))

# Aggregate checks. Cup touching is reported separately as mesh-scale residual.
assert max(v for _,v in release)<1e-6
assert max(v for _,v in maxima.values())<1e-6
assert max(phmax.values())<1e-6 and max(ph2max.values())<1e-6
assert max(batmax.values())<1e-6 and max(pcbmax.values())<1e-6
assert not any(probe_static.values()),probe_static
assert tail_missing<.001 and tail_exposed_lost<.001

