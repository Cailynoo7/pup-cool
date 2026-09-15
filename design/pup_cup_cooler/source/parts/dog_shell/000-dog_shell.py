from math import sin,cos,radians,sqrt,asin,acos,degrees,hypot
head_width=param('head_width',46.0); head_depth=param('head_depth',36.0); head_height=param('head_height',40.0)
torso_width=param('torso_width',36.0); torso_depth=param('torso_depth',50.0); torso_height=param('torso_height',41.0)
shell_wall=param('shell_wall',2.2); shell_head_y=param('shell_head_y',16.0); shell_head_z=param('shell_head_z',29.0)
shell_body_y=param('shell_body_y',30.0); shell_bottom_drop=param('shell_bottom_drop',13.0)
muzzle_width=param('muzzle_width',28.0); muzzle_depth=param('muzzle_depth',18.0); muzzle_height=param('muzzle_height',18.0)
paw_spacing=param('paw_spacing',27.0); paw_width=param('paw_width',12.0)
shell_paw_reach=param('shell_paw_reach',23.0); shell_paw_height=param('shell_paw_height',11.0)
shell_ear_height=param('shell_ear_height',27.0); shell_ear_width=param('shell_ear_width',10.0); shell_ear_depth=param('shell_ear_depth',15.0); shell_ear_x=param('shell_ear_x',23.0)
outlet_width=param('outlet_width',18.0); outlet_height=param('outlet_height',5.0); outlet_angle=param('outlet_angle',25.0)
eye_spacing=param('eye_spacing',17.0); eye_width=param('eye_width',5.5); nose_width=param('nose_width',8.0); nose_height=param('nose_height',5.5)
button_hole_diameter=param('button_hole_diameter',0.001); usb_cutout_width=param('usb_cutout_width',9.2); usb_cutout_height=param('usb_cutout_height',3.6)
shell_tail_radius=param('shell_tail_radius',3.5); shell_eye_z=param('shell_eye_z',36.5); shell_mouth_z=param('shell_mouth_z',19.0)
shell_seated_body_z=param('shell_seated_body_z',-10.0); shell_seated_height=param('shell_seated_height',55.0); shell_seat_z=param('shell_seat_z',-40.0)
shell_hind_spacing=param('shell_hind_spacing',27.0); shell_hind_reach=param('shell_hind_reach',32.0); shell_hind_width=param('shell_hind_width',15.0); shell_hind_height=param('shell_hind_height',16.0); shell_hind_y=param('shell_hind_y',14.0)
shell_hind_toe_extension=param('shell_hind_toe_extension',12.0); shell_torso_setback=param('shell_torso_setback',1.5); shell_mount_angle=param('shell_mount_angle',25.0)
def rounded(w,d,h,r):
 b=Box(w,d,h); return fillet(b.edges(),r)
def on_surface(edge,shape):
 return min(f.distance_to(Vertex(*edge.position_at(.5))) for f in shape.faces())<1e-5
from OCP.BRepOffsetAPI import BRepOffsetAPI_ThruSections
def fair_loft(profiles):
 builder=BRepOffsetAPI_ThruSections(True,False,1e-6); builder.SetMaxDegree(3)
 for profile in profiles: builder.AddWire(profile.faces()[0].outer_wire().wrapped)
 builder.Build(); result=Solid(builder.Shape()); assert result.is_valid
 return result
rigid_shell_lower_width=param('rigid_shell_lower_width',40.0); rigid_shell_lower_depth=param('rigid_shell_lower_depth',32.0); rigid_shell_lower_height=param('rigid_shell_lower_height',28.0)
rigid_shell_lower_round=param('rigid_shell_lower_round',12.0); rigid_shell_lower_join=param('rigid_shell_lower_join',2.0)
rigid_shell_hip_bulge=param('rigid_shell_hip_bulge',4.0); rigid_shell_hip_rear_offset=param('rigid_shell_hip_rear_offset',2.0)
rigid_shell_hip_setback=param('rigid_shell_hip_setback',1.5); rigid_shell_hip_bottom_lift=param('rigid_shell_hip_bottom_lift',1.0)
rigid_shell_redline_front=param('rigid_shell_redline_front',0.0); rigid_shell_redline_rear=param('rigid_shell_redline_rear',4.0)
rigid_shell_front_low_z=param('rigid_shell_front_low_z',-14.0); rigid_shell_front_peak_z=param('rigid_shell_front_peak_z',0.0); rigid_shell_front_high_z=param('rigid_shell_front_high_z',14.0)
rigid_shell_rear_low_z=param('rigid_shell_rear_low_z',-32.0); rigid_shell_rear_peak_z=param('rigid_shell_rear_peak_z',-14.0); rigid_shell_rear_high_z=param('rigid_shell_rear_high_z',10.0)
rigid_shell_tail_rear_shift=param('rigid_shell_tail_rear_shift',4.0); rigid_shell_redline_hip_blend=param('rigid_shell_redline_hip_blend',0.6)
rigid_shell_belly_side_fullness=param('rigid_shell_belly_side_fullness',3.0)
rigid_shell_belly_front_fullness=param('rigid_shell_belly_front_fullness',0.6)
rigid_shell_belly_round_ratio=param('rigid_shell_belly_round_ratio',0.495)
rigid_shell_belly_low_z=param('rigid_shell_belly_low_z',-37.0)
rigid_shell_belly_peak_z=param('rigid_shell_belly_peak_z',-24.0)
rigid_shell_belly_high_z=param('rigid_shell_belly_high_z',4.0)
def smooth5(t):
 t=max(0,min(1,t)); return t*t*t*(10-15*t+6*t*t)
def window_weight(z,low,peak,high):
 if z<=peak:return smooth5((z-low)/(peak-low))
 return 1-smooth5((z-peak)/(high-peak))
hsections=[]
for dz,w,d,dy in [(1,18,14,3),(3,32,25,3),(8,rigid_shell_lower_width+rigid_shell_hip_bulge,rigid_shell_lower_depth+1,2),(14,rigid_shell_lower_width+rigid_shell_hip_bulge,rigid_shell_lower_depth+2,1),(20,rigid_shell_lower_width+2,rigid_shell_lower_depth+1,0),(26,torso_width+2,torso_depth*.64,0),(32,torso_width,torso_depth*.64,0),(40,torso_width,torso_depth*.64,0),(44,torso_width,torso_depth*.64,0),(50,torso_width-4,torso_depth*.56,0),(56,torso_width-16,torso_depth*.32,0)]:
 z=shell_seat_z+dz-rigid_shell_hip_bottom_lift*max(0,(8-dz)/7)
 cy=shell_head_y+shell_torso_setback+dy*rigid_shell_hip_rear_offset/2+rigid_shell_hip_setback*min(1,max(0,(-z-8)/12))
 front=rigid_shell_redline_front*window_weight(z,rigid_shell_front_low_z,rigid_shell_front_peak_z,rigid_shell_front_high_z)
 rear=rigid_shell_redline_rear*window_weight(z,rigid_shell_rear_low_z,rigid_shell_rear_peak_z,rigid_shell_rear_high_z)
 belly=window_weight(z,rigid_shell_belly_low_z,rigid_shell_belly_peak_z,rigid_shell_belly_high_z)
 # Reshape the original sections: broad side fullness and shorter flat segments.
 w=w+2*rigid_shell_belly_side_fullness*belly
 front=front+rigid_shell_belly_front_fullness*belly
 section_depth=d+front+rear
 section_radius=(1-belly)*min(w,d)*0.43+belly*min(w,section_depth)*rigid_shell_belly_round_ratio
 hsections.append(Plane(origin=(0,cy+(rear-front)/2,z))*RectangleRounded(w,section_depth,section_radius))
body=loft(hsections)
rigid_shell_bottom_edge_soft=param('rigid_shell_bottom_edge_soft',0.8)
bottom_edges=[e for e in body.edges() if abs(e.bounding_box().min.Z-shell_seat_z)<1e-5 and abs(e.bounding_box().max.Z-shell_seat_z)<1e-5]
body=fillet(bottom_edges,rigid_shell_bottom_edge_soft)
rigid_shell_head_narrowing=param('rigid_shell_head_narrowing',6.0); rigid_shell_head_round=param('rigid_shell_head_round',17.8)
head=Pos(0,shell_head_y,shell_head_z)*rounded(head_width-rigid_shell_head_narrowing,head_depth,head_height,rigid_shell_head_round)
rigid_shell_muzzle_depth_factor=param('rigid_shell_muzzle_depth_factor',0.8); rigid_shell_muzzle_width_factor=param('rigid_shell_muzzle_width_factor',0.9)
md=muzzle_depth*rigid_shell_muzzle_depth_factor; muzzle_shift=muzzle_depth-md
rigid_shell_outlet_width_factor=param('rigid_shell_outlet_width_factor',0.85)
rigid_shell_muzzle_front_round=param('rigid_shell_muzzle_front_round',8.5)
rigid_shell_muzzle_y=param('rigid_shell_muzzle_y',0.8); rigid_shell_muzzle_z=param('rigid_shell_muzzle_z',23.0)
muzzle_depth_round=min(8,md/2-0.1); muzzle_depth_scale=muzzle_depth_round/rigid_shell_muzzle_front_round
muzzle_blank=rounded(muzzle_width*rigid_shell_muzzle_width_factor,md/muzzle_depth_scale,muzzle_height,rigid_shell_muzzle_front_round)
muzzle_blank=muzzle_blank.transform_geometry(Matrix([[1,0,0,0],[0,muzzle_depth_scale,0,0],[0,0,1,0],[0,0,0,1]]))
assert len(muzzle_blank.faces())==26 and len(muzzle_blank.edges())==48
muzzle=Pos(0,rigid_shell_muzzle_y,rigid_shell_muzzle_z)*muzzle_blank
rigid_shell_neck_blend=param('rigid_shell_neck_blend',2.0)
neck=head+body
neck_edges=[e for e in neck.edges() if on_surface(e,head) and on_surface(e,body)]
assert len(neck_edges)==16
neck=fillet(neck_edges,rigid_shell_neck_blend); shell=neck+muzzle
MUG_R=40.0; MUG_OUTER=43.5
rr=min(shell_hind_width,shell_hind_height)/2; ss=shell_hind_reach+shell_hind_toe_extension-2*rr
foot_y=shell_hind_y-shell_hind_toe_extension/2; fz=shell_seat_z+rr; ay=radians(shell_mount_angle)
my=-40+sqrt((MUG_OUTER+rr)**2-(shell_hind_spacing/2)**2)-((foot_y-ss/2)*cos(ay)-fz*sin(ay)); mz=3.0
mount=Pos(0,my,mz)*Rot(X=shell_mount_angle)
rigid_shell_hook_radius=param('rigid_shell_hook_radius',4.0); rigid_shell_hook_bend_radius=param('rigid_shell_hook_bend_radius',6.0)
rigid_shell_hook_tip_drop=param('rigid_shell_hook_tip_drop',7.0); rigid_shell_hook_outer_reach=param('rigid_shell_hook_outer_reach',50.0)
rigid_shell_hook_bend_start=param('rigid_shell_hook_bend_start',39.0); rigid_shell_hook_drop_ratio=param('rigid_shell_hook_drop_ratio',0.5)
rigid_shell_forearm_length_ratio=param('rigid_shell_forearm_length_ratio',0.85); rigid_shell_hook_end_extension=param('rigid_shell_hook_end_extension',6.0)
rigid_shell_contact_tip_depth=param('rigid_shell_contact_tip_depth',5.5)
rigid_shell_hip_blend=param('rigid_shell_hip_blend',1.5); rigid_shell_ankle_blend=param('rigid_shell_ankle_blend',1.5)
rigid_shell_shoulder_x=param('rigid_shell_shoulder_x',14.0); rigid_shell_shoulder_y=param('rigid_shell_shoulder_y',14.0); rigid_shell_shoulder_z=param('rigid_shell_shoulder_z',20.0)
rigid_shell_shoulder_radius=param('rigid_shell_shoulder_radius',7.0)
rigid_shell_root_dx=param('rigid_shell_root_dx',3.0); rigid_shell_root_dy=param('rigid_shell_root_dy',9.0); rigid_shell_root_dz=param('rigid_shell_root_dz',-12.0)
rigid_shell_root_radius_reduction=param('rigid_shell_root_radius_reduction',4.0); rigid_shell_limb_thickness_factor=param('rigid_shell_limb_thickness_factor',1.3)
rigid_shell_ear_root_inset=param('rigid_shell_ear_root_inset',4.0); rigid_shell_ear_tip_outset=param('rigid_shell_ear_tip_outset',9.0)
rigid_shell_ear_root_z=param('rigid_shell_ear_root_z',43.0); rigid_shell_ear_span=param('rigid_shell_ear_span',23.0)
rigid_shell_ear_root_width=param('rigid_shell_ear_root_width',5.0); rigid_shell_ear_root_depth=param('rigid_shell_ear_root_depth',7.0)
rigid_shell_ear_tip_fillet=param('rigid_shell_ear_tip_fillet',1.5); rigid_shell_arm_head_setdown=param('rigid_shell_arm_head_setdown',3.0)
rigid_shell_ear_full_width=param('rigid_shell_ear_full_width',12.0); rigid_shell_ear_full_depth=param('rigid_shell_ear_full_depth',18.0)
rigid_shell_ear_close_x=param('rigid_shell_ear_close_x',19.0); rigid_shell_ear_center_z=param('rigid_shell_ear_center_z',30.0)
rigid_shell_ear_inward_angle=param('rigid_shell_ear_inward_angle',8.0); rigid_shell_straight_root_reach=param('rigid_shell_straight_root_reach',8.0)
rigid_shell_ear_cushion_round=param('rigid_shell_ear_cushion_round',5.8)
rigid_shell_arm_raise_angle=param('rigid_shell_arm_raise_angle',15.0); rigid_shell_hook_curl_reduction=param('rigid_shell_hook_curl_reduction',0.4)
rigid_shell_ear_root_blend=param('rigid_shell_ear_root_blend',0.6); rigid_shell_ear_end_round=param('rigid_shell_ear_end_round',0.8); rigid_shell_ear_top_x=param('rigid_shell_ear_top_x',16.0)
rigid_shell_arm_extra_raise=param('rigid_shell_arm_extra_raise',6.0); rigid_shell_ear_lower_scale=param('rigid_shell_ear_lower_scale',0.9); rigid_shell_ear_blend_extra=param('rigid_shell_ear_blend_extra',0.3)
rigid_shell_ear_embed=param('rigid_shell_ear_embed',4.0); rigid_shell_ear_lower_extension=param('rigid_shell_ear_lower_extension',3.0)
rigid_shell_ear_root_raise=param('rigid_shell_ear_root_raise',2.0); rigid_shell_ear_thickening=param('rigid_shell_ear_thickening',1.08)
rigid_shell_ear_tip_out=param('rigid_shell_ear_tip_out',1.0); rigid_shell_ear_root_extra=param('rigid_shell_ear_root_extra',1.2)
rigid_shell_shoulder_soft=param('rigid_shell_shoulder_soft',1.5); rigid_shell_hip_soft_extra=param('rigid_shell_hip_soft_extra',1.0)
rigid_shell_arm_root_y_factor=param('rigid_shell_arm_root_y_factor',1.56); rigid_shell_arm_root_z_factor=param('rigid_shell_arm_root_z_factor',1.56)
rigid_shell_cap_blend=param('rigid_shell_cap_blend',1.0); rigid_shell_wrist_blend=param('rigid_shell_wrist_blend',1.0)
r=rigid_shell_hook_radius*rigid_shell_limb_thickness_factor; br=rigid_shell_hook_bend_radius-rigid_shell_hook_curl_reduction; bs=rigid_shell_hook_bend_start
phi=radians(rigid_shell_arm_raise_angle+rigid_shell_arm_extra_raise)
target_drop=(rigid_shell_hook_tip_drop+rigid_shell_hook_radius)*rigid_shell_hook_drop_ratio
lo=-r+0.01; hi=br-r-0.01
for _ in range(50):
 mid=(lo+hi)/2; ba=acos(1-(r+mid)/br); depth=r-(bs-br*sin(ba)-MUG_R)*sin(phi)+mid*cos(phi)
 if depth>target_drop: hi=mid
 else: lo=mid
drop=(lo+hi)/2
feet=[]; uppers=[]; arms=[]; ears=[]; roots=[]
for s in (-1,):
 erz=rigid_shell_ear_root_z; etz=erz-rigid_shell_ear_span
 ep=[]; ex=rigid_shell_ear_close_x; rx=rigid_shell_ear_full_width/2*rigid_shell_ear_lower_scale; ry=rigid_shell_ear_full_depth/2*rigid_shell_ear_lower_scale
 for x,z,a,b in [(ex,etz,.5,.7),(ex+.8,etz+2,rx*3.5/5.4,ry*5/8.1),(ex+1,etz+7,rx,ry),(ex-1,erz-8,4,6),(rigid_shell_ear_top_x-2,erz-2,rigid_shell_ear_root_width/2,rigid_shell_ear_root_depth/2),(rigid_shell_ear_top_x-rigid_shell_ear_embed,erz,1,1.4)]:
  z=z-rigid_shell_ear_lower_extension*max(0,(erz-8-z)/(rigid_shell_ear_span-8)); x=x+rigid_shell_ear_tip_out*max(0,(25.4-z)/(25.4-17)); z=z+rigid_shell_ear_root_raise*max(0,(z-25.4)/(43-25.4))
  ep.append(Plane(origin=(s*x,shell_head_y+1,z))*Ellipse(a*rigid_shell_ear_thickening+rigid_shell_ear_root_extra*max(0,(z-30)/15),b+rigid_shell_ear_root_extra*max(0,(z-30)/15)))
 ear=loft(ep); ears.extend([ear,ear.mirror(Plane.YZ)])
 theta=asin(s*paw_spacing/2/41.75)
 hp=Plane(origin=(0,-40,0),x_dir=(sin(theta),cos(theta),0),z_dir=(cos(theta),-sin(theta),0))
 bend=acos(1-(r+drop)/br); curve=RadiusArc((bs,r),(bs-br*sin(bend),-drop),-br)
 path=hp*(Line((rigid_shell_hook_outer_reach,r),(bs,r))+curve); start=path.position_at(0)
 wrist=(mount.inverse()*Vertex(*start)).center(); root_world=start-path.tangent_at(0)*rigid_shell_straight_root_reach
 shoulder=(mount.inverse()*Vertex(*root_world)).center(); sr=(rigid_shell_shoulder_radius-rigid_shell_root_radius_reduction)*rigid_shell_limb_thickness_factor
 spine=Line(wrist,shoulder); pivot=Vector(MUG_R*sin(theta),-40+MUG_R*cos(theta),0)
 tilt=Pos(pivot)*Rot(Z=-degrees(theta))*Rot(X=degrees(phi))*Rot(Z=degrees(theta))*Pos(-pivot); transform=mount.inverse()*tilt*mount
 final_root=(transform*Vertex(*shoulder)).center(); roots.extend([final_root,Vector(-final_root.X,final_root.Y,final_root.Z)])
 def yz_matrix(center,fy,fz,fx=1):
  return Matrix([[fx,0,0,center.X*(1-fx)],[0,fy,0,center.Y*(1-fy)],[0,0,fz,center.Z*(1-fz)],[0,0,0,1]])
 rigid_shell_arm_root_x_factor=param('rigid_shell_arm_root_x_factor',0.8)
 rigid_shell_arm_root_y_increment=param('rigid_shell_arm_root_y_increment',1.1)
 rigid_shell_arm_root_z_increment=param('rigid_shell_arm_root_z_increment',1.1)
 sections=[]
 for t in [0,.2,.4,.65,.85,1]:
  center=(transform*Vertex(*spine.position_at(t))).center(); profile=transform*(Plane(origin=spine.position_at(t),z_dir=spine.tangent_at(t))*Circle(r+(sr-r)*t))
  blend=max(0,(t-.2)/.8); blend=blend*blend*(3-2*blend)
  sections.append(profile.transform_geometry(yz_matrix(center,1+(rigid_shell_arm_root_y_factor*rigid_shell_arm_root_y_increment-1)*blend,1+(rigid_shell_arm_root_z_factor*rigid_shell_arm_root_z_increment-1)*blend,1+(rigid_shell_arm_root_x_factor-1)*blend)))
 cap=(Pos(final_root)*Sphere(sr)).transform_geometry(yz_matrix(final_root,rigid_shell_arm_root_y_factor*rigid_shell_arm_root_y_increment,rigid_shell_arm_root_z_factor*rigid_shell_arm_root_z_increment,rigid_shell_arm_root_x_factor))
 final_arm=fair_loft(sections)+cap
 cap_edges=[e for e in final_arm.edges() if e.geom_type==GeomType.BSPLINE and on_surface(e,cap)]
 final_arm=fillet(cap_edges,rigid_shell_cap_blend)
 reduction=(rigid_shell_hook_outer_reach-bs)*(1-rigid_shell_forearm_length_ratio)
 newcurve=RadiusArc((bs+reduction,r),(bs+reduction-br*sin(bend),-drop),-br)
 hook_end=Line(newcurve.position_at(1),newcurve.position_at(1)+newcurve.tangent_at(1)*rigid_shell_hook_end_extension)
 shortened_path=hp*(Line((rigid_shell_hook_outer_reach,r),(bs+reduction,r))+newcurve+hook_end)
 shortened_hook=sweep(Plane(origin=start,z_dir=shortened_path.tangent_at(0))*Circle(r),path=shortened_path)+Pos(shortened_path.position_at(1))*Sphere(r)+Pos(start)*Sphere(r)
 final_hook=mount.inverse()*tilt*shortened_hook; local_hook_path=mount.inverse()*tilt*shortened_path
 upper=final_arm+final_hook
 wrist_edges=[e for e in upper.edges() if on_surface(e,final_hook) and on_surface(e,final_arm)]
 assert len(wrist_edges)==4
 upper=fillet(wrist_edges,rigid_shell_wrist_blend)
 assert final_arm.distance_to(head)>0.5
 assert abs((rigid_shell_hook_outer_reach-bs-reduction)/(rigid_shell_hook_outer_reach-bs)-rigid_shell_forearm_length_ratio)<1e-10
 arms.extend([final_arm,final_arm.mirror(Plane.YZ)]); uppers.extend([upper,upper.mirror(Plane.YZ)])
 foot=Rot(X=90)*Cylinder(rr,ss); foot=foot+Pos(0,-ss/2,0)*Sphere(rr)+Pos(0,ss/2,0)*Sphere(rr)
 foot=Pos(s*shell_hind_spacing/2,foot_y,fz)*foot
 sole_width=param('rigid_shell_hind_sole_width',14.0); sole_height=param('rigid_shell_hind_sole_height',19.0); ankle_y=param('rigid_shell_hind_ankle_y',0.0); sole_round=param('rigid_shell_hind_sole_round',1.0)
 foot_pose=Pos(0,1.4168190507046061,3.131276117980878)*Rot(X=24.857483337642385)
 foot_mug=Pos(0,-40,-32.5)*Cylinder(MUG_OUTER,65)-Pos(0,-40,-29.5)*Cylinder(MUG_R,63)
 retained=foot.intersect(Pos(0,ankle_y+50,0)*Box(100,100,150))
 def sole_front(reach):
  profiles=[]
  for t in [0,.1,.25,.5,.75,.9,1]:
   w=t*t*t*(10-15*t+6*t*t); rx=rr+(sole_width/2-rr)*w; rz=rr+(sole_height/2-rr)*w
   profiles.append(Plane(origin=(s*shell_hind_spacing/2,ankle_y-reach*t,shell_seat_z+rz),x_dir=(1,0,0),z_dir=(0,-1,0))*Ellipse(rx,rz))
  fore=fair_loft(profiles); es=[e for e in fore.edges() if abs(e.bounding_box().min.Y-(ankle_y-reach))<1e-4 and abs(e.bounding_box().max.Y-(ankle_y-reach))<1e-4]
  assert len(es)>0; return fillet(es,sole_round)
 low,high=6.0,14.0
 assert (foot_pose*sole_front(low)).distance_to(foot_mug)>1e-5
 assert (foot_pose*sole_front(high)).distance_to(foot_mug)<1e-5
 for _ in range(25):
  mid=(low+high)/2
  if (foot_pose*sole_front(mid)).distance_to(foot_mug)>1e-7:low=mid
  else:high=mid
 reach=low;fore=sole_front(reach);foot=retained+fore
 assert foot.is_valid and len(foot.solids())==1 and abs(fore.bounding_box().min.Z-shell_seat_z)<1e-5
 feet.extend([foot,foot.mirror(Plane.YZ)]); shell=shell+foot+foot.mirror(Plane.YZ)
rigid_shell_hip_local_radius=param('rigid_shell_hip_local_radius',1.2); rigid_shell_hip_local_z=param('rigid_shell_hip_local_z',-36.0)
local_edges=[e for e in shell.edges() if e.length>1 and on_surface(e,body) and any(on_surface(e,f) for f in feet)]
assert len(local_edges)>4 and len(local_edges)%2==0,('hip seam selection',len(local_edges))
print('FULL_HIP_SEAM_EDGES',len(local_edges))
shell=fillet(local_edges,rigid_shell_redline_hip_blend)
assert shell.is_valid and len(shell.solids())==1
for upper in uppers:
 base_shell=shell; joined=base_shell+upper
 arm_body_edges=[e for e in joined.edges() if on_surface(e,base_shell) and on_surface(e,upper) and e.center().Y>13.5 and e.length>1]
 assert len(arm_body_edges)>0
 shell=fillet(arm_body_edges,rigid_shell_shoulder_soft)
 assert shell.is_valid and len(shell.solids())==1
import numpy as np
rigid_shell_tail_axis_length=param('rigid_shell_tail_axis_length',8.0); rigid_shell_tail_out_angle=param('rigid_shell_tail_out_angle',25.0)
rigid_shell_tail_root_y=param('rigid_shell_tail_root_y',34.0); rigid_shell_tail_root_z=param('rigid_shell_tail_root_z',-29.0)
rigid_shell_tail_curve=param('rigid_shell_tail_curve',5.0); rigid_shell_tail_tip_radius=param('rigid_shell_tail_tip_radius',0.45); rigid_shell_tail_outward=param('rigid_shell_tail_outward',2.0)
tstart=Vector(0,rigid_shell_tail_root_y+rigid_shell_tail_outward+rigid_shell_tail_rear_shift,rigid_shell_tail_root_z); tend=tstart+Vector(0,rigid_shell_tail_curve,rigid_shell_tail_axis_length)
tpath=Bezier(tstart,tstart+Vector(0,0,rigid_shell_tail_axis_length*.65),tend); tsections=[]
for t,scale in [(0,1),(.35,.9),(.7,.5),(1,rigid_shell_tail_tip_radius/shell_tail_radius)]: tsections.append(Plane(origin=tpath.position_at(t),z_dir=tpath.tangent_at(t))*Circle(shell_tail_radius*scale))
tail=loft(tsections)+Pos(tstart)*Sphere(shell_tail_radius)+Pos(tend)*Sphere(rigid_shell_tail_tip_radius); shell=shell+tail
rigid_shell_nose_depth=param('rigid_shell_nose_depth',5.0); rigid_shell_nose_y=param('rigid_shell_nose_y',-5.2); rigid_shell_nose_z=param('rigid_shell_nose_z',27.3); rigid_shell_nose_lower_ratio=param('rigid_shell_nose_lower_ratio',0.55)
npf=[]
for t,wx,dy in [(0,.15,.18),(.13,rigid_shell_nose_lower_ratio,.68),(.40,.86,.96),(.70,1,1),(.90,.87,.80),(1,.55,.30)]: npf.append(Plane(origin=(0,rigid_shell_nose_y,rigid_shell_nose_z+(t-.5)*nose_height))*Ellipse(nose_width*wx/2,rigid_shell_nose_depth*dy/2))
nose=loft(npf); shell=shell+nose
a=radians(outlet_angle-shell_mount_angle)
p=Plane(origin=(0,-12,shell_mouth_z),x_dir=(1,0,0),z_dir=(0,cos(a),sin(a))); shell=shell-extrude(p*SlotOverall(outlet_width*rigid_shell_outlet_width_factor,outlet_height),amount=23)
intake_count=param('rigid_shell_intake_count',8); intake_length=param('rigid_shell_intake_length',7.0); intake_width=param('rigid_shell_intake_width',2.0); intake_radius=param('rigid_shell_intake_radius',8.5)
intake_center_x=param('rigid_shell_intake_center_x',0.0); intake_center_z=param('rigid_shell_intake_center_z',29.0); intake_phase=param('rigid_shell_intake_phase',0.0); intake_depth=param('rigid_shell_intake_depth',7.0)
assert int(intake_count)==8 and intake_length>intake_width>0
intake_tools=[]
for i in range(int(intake_count)):
 angle=intake_phase+i*360/intake_count; th=radians(angle)
 p=Plane(origin=(intake_center_x+intake_radius*cos(th),shell_head_y+head_depth/2+1,intake_center_z+intake_radius*sin(th)),x_dir=(1,0,0),z_dir=(0,-1,0))
 tool=extrude(p*SlotOverall(intake_length,intake_width,rotation=angle),amount=intake_depth)
 assert all(tool.distance_to(other)>0 for other in intake_tools)
 removed=shell.intersect(tool); assert removed and sum(q.volume for q in removed.solids())>1
 intake_tools.append(tool); shell=shell-tool
assert len(intake_tools)==8
p=Plane(origin=(0,shell_head_y+5,shell_seat_z-1)); shell=shell-extrude(p*SlotOverall(usb_cutout_width,usb_cutout_height),amount=7)
for ear in ears: shell=shell+ear
assert len(shell.solids())==1 and shell.is_valid
assert abs(uppers[0].volume-uppers[1].volume)<1e-6 and abs(body.bounding_box().min.Z-shell_seat_z)<0.0001
from scipy.optimize import brentq,minimize_scalar
hook_tip=local_hook_path.position_at(1)
def contact_pose(angle):
 t=radians(angle); yy=-40+sqrt((MUG_OUTER+rr)**2-(shell_hind_spacing/2)**2)-((foot_y-ss/2)*cos(t)-fz*sin(t)); zz=r-rigid_shell_contact_tip_depth-hook_tip.Y*sin(t)-hook_tip.Z*cos(t)
 return Pos(0,yy,zz)*Rot(X=angle),yy,zz
def rim_residual(angle):
 loc,_,_=contact_pose(angle); world_path=loc*local_hook_path
 def distance_at(t):
  v=world_path.position_at(float(t)); rho=hypot(v.X,v.Y+40)
  return hypot(max(MUG_R-rho,0,rho-MUG_OUTER),max(v.Z,0))
 return min(minimize_scalar(distance_at,bounds=(lo,hi),method='bounded').fun for lo,hi in zip(np.linspace(0,1,21)[:-1],np.linspace(0,1,21)[1:]))-r
solved_angle=brentq(rim_residual,15,30,xtol=1e-10); contact_mount,solved_y,solved_z=contact_pose(solved_angle)
assert abs(solved_angle-24.857483337642385)<1e-8
contact_mug=Pos(0,-40,-32.5)*Cylinder(MUG_OUTER,65)-Pos(0,-40,-29.5)*Cylinder(MUG_R,63)
for name,obj in [('left_paw',uppers[0]),('right_paw',uppers[1]),('left_foot',feet[0]),('right_foot',feet[1]),('body',shell)]:
 placed=contact_mount*obj; common=placed.intersect(contact_mug); overlap=sum(q.volume for q in common.solids()) if common else 0; gap=placed.distance_to(contact_mug)
 assert overlap<1e-6 and gap<1e-5,(name,gap,overlap)
 print('CONTACT',name,'gap_mm',gap,'overlap_mm3',overlap)
for upper in uppers: assert abs((contact_mount*upper).bounding_box().min.Z+rigid_shell_contact_tip_depth)<1e-4
for foot in feet: assert foot.is_valid and abs(foot.bounding_box().min.Z-shell_seat_z)<1e-5
print('REDLINE_FRONT_REAR',rigid_shell_redline_front,rigid_shell_redline_rear,'TAIL_SHIFT',rigid_shell_tail_rear_shift)
publish('rigid_shell',shell,'Rounded belly torso')