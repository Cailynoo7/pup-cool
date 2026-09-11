from math import sin,cos,radians,sqrt,asin,acos,degrees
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
button_hole_diameter=param('button_hole_diameter',8.4); usb_cutout_width=param('usb_cutout_width',9.2); usb_cutout_height=param('usb_cutout_height',3.6)
shell_tail_radius=param('shell_tail_radius',3.5); shell_eye_z=param('shell_eye_z',36.5); shell_mouth_z=param('shell_mouth_z',19.0)
shell_seated_body_z=param('shell_seated_body_z',-10.0); shell_seated_height=param('shell_seated_height',55.0); shell_seat_z=param('shell_seat_z',-40.0)
shell_hind_spacing=param('shell_hind_spacing',27.0); shell_hind_reach=param('shell_hind_reach',32.0); shell_hind_width=param('shell_hind_width',15.0); shell_hind_height=param('shell_hind_height',16.0); shell_hind_y=param('shell_hind_y',14.0)
shell_hind_toe_extension=param('shell_hind_toe_extension',12.0); shell_torso_setback=param('shell_torso_setback',1.5); shell_mount_angle=param('shell_mount_angle',25.0)
def rounded(w,d,h,r):
 b=Box(w,d,h); return fillet(b.edges(),r)
rigid_shell_lower_width=param('rigid_shell_lower_width',40.0); rigid_shell_lower_depth=param('rigid_shell_lower_depth',32.0); rigid_shell_lower_height=param('rigid_shell_lower_height',28.0)
rigid_shell_lower_round=param('rigid_shell_lower_round',12.0); rigid_shell_lower_join=param('rigid_shell_lower_join',2.0)
rigid_shell_hip_bulge=param('rigid_shell_hip_bulge',4.0)
rigid_shell_hip_rear_offset=param('rigid_shell_hip_rear_offset',2.0)
rigid_shell_hip_setback=param('rigid_shell_hip_setback',1.5)
rigid_shell_hip_bottom_lift=param('rigid_shell_hip_bottom_lift',1.0)
hsections=[]
for dz,w,d,dy in [(1,18,14,3),(3,32,25,3),(8,rigid_shell_lower_width+rigid_shell_hip_bulge,rigid_shell_lower_depth+1,2),(14,rigid_shell_lower_width+rigid_shell_hip_bulge,rigid_shell_lower_depth+2,1),(20,rigid_shell_lower_width+2,rigid_shell_lower_depth+1,0),(26,torso_width+2,torso_depth*.64,0),(32,torso_width,torso_depth*.64,0),(40,torso_width,torso_depth*.64,0),(44,torso_width,torso_depth*.64,0),(50,torso_width-4,torso_depth*.56,0),(56,torso_width-16,torso_depth*.32,0)]:
 z=shell_seat_z+dz-rigid_shell_hip_bottom_lift*max(0,(8-dz)/7)
 cy=shell_head_y+shell_torso_setback+dy*rigid_shell_hip_rear_offset/2+rigid_shell_hip_setback*min(1,max(0,(-z-8)/12))
 hsections.append(Plane(origin=(0,cy,z))*RectangleRounded(w,d,min(w,d)*0.43))
body=loft(hsections)
rigid_shell_head_narrowing=param('rigid_shell_head_narrowing',6.0); rigid_shell_head_round=param('rigid_shell_head_round',17.8)
head=Pos(0,shell_head_y,shell_head_z)*rounded(head_width-rigid_shell_head_narrowing,head_depth,head_height,rigid_shell_head_round)
rigid_shell_muzzle_depth_factor=param('rigid_shell_muzzle_depth_factor',0.8); rigid_shell_muzzle_width_factor=param('rigid_shell_muzzle_width_factor',0.9)
md=muzzle_depth*rigid_shell_muzzle_depth_factor; muzzle_shift=muzzle_depth-md
rigid_shell_outlet_width_factor=param('rigid_shell_outlet_width_factor',0.85)
muzzle=Pos(0,-1+muzzle_shift/2,23)*rounded(muzzle_width*rigid_shell_muzzle_width_factor,md,muzzle_height,min(8,md/2-0.1))
shell=head+body+muzzle
MUG_R=40.0; MUG_OUTER=43.5 # project reference mug
rr=min(shell_hind_width,shell_hind_height)/2; ss=shell_hind_reach+shell_hind_toe_extension-2*rr
foot_y=shell_hind_y-shell_hind_toe_extension/2; fz=shell_seat_z+rr; ay=radians(shell_mount_angle)
my=-40+sqrt((MUG_OUTER+rr)**2-(shell_hind_spacing/2)**2)-((foot_y-ss/2)*cos(ay)-fz*sin(ay)); mz=3.0
mount=Pos(0,my,mz)*Rot(X=shell_mount_angle)
rigid_shell_hook_radius=param('rigid_shell_hook_radius',4.0); rigid_shell_hook_bend_radius=param('rigid_shell_hook_bend_radius',6.0)
rigid_shell_hook_tip_drop=param('rigid_shell_hook_tip_drop',7.0); rigid_shell_hook_outer_reach=param('rigid_shell_hook_outer_reach',50.0)
rigid_shell_hook_bend_start=param('rigid_shell_hook_bend_start',39.0); rigid_shell_hook_drop_ratio=param('rigid_shell_hook_drop_ratio',0.5)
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
rigid_shell_ear_embed=param('rigid_shell_ear_embed',4.0)
rigid_shell_ear_lower_extension=param('rigid_shell_ear_lower_extension',3.0)
rigid_shell_ear_root_raise=param('rigid_shell_ear_root_raise',2.0)
rigid_shell_ear_thickening=param('rigid_shell_ear_thickening',1.08)
rigid_shell_ear_tip_out=param('rigid_shell_ear_tip_out',1.0)
rigid_shell_ear_root_extra=param('rigid_shell_ear_root_extra',1.2)
rigid_shell_shoulder_soft=param('rigid_shell_shoulder_soft',1.5)
rigid_shell_hip_soft_extra=param('rigid_shell_hip_soft_extra',1.0)
rigid_shell_toe_scale=param('rigid_shell_toe_scale',0.8)
rigid_shell_sole_trim=param('rigid_shell_sole_trim',1.0)
rigid_shell_foot_root_y=param('rigid_shell_foot_root_y',25.0)
rigid_shell_foot_root_rise=param('rigid_shell_foot_root_rise',4.0)
rigid_shell_toe_join_round=param('rigid_shell_toe_join_round',0.8)
rigid_shell_foot_root_blend=param('rigid_shell_foot_root_blend',1.0)
r=rigid_shell_hook_radius*rigid_shell_limb_thickness_factor; br=rigid_shell_hook_bend_radius-rigid_shell_hook_curl_reduction; bs=rigid_shell_hook_bend_start
phi=radians(rigid_shell_arm_raise_angle+rigid_shell_arm_extra_raise)
target_drop=(rigid_shell_hook_tip_drop+rigid_shell_hook_radius)*rigid_shell_hook_drop_ratio
lo=-r+0.01; hi=br-r-0.01
for _ in range(50):
 mid=(lo+hi)/2; ba=acos(1-(r+mid)/br)
 depth=r-(bs-br*sin(ba)-MUG_R)*sin(phi)+mid*cos(phi)
 if depth>target_drop: hi=mid
 else: lo=mid
drop=(lo+hi)/2
feet=[]; uppers=[]; arms=[]; ears=[]; roots=[]; contacts=[]
for s in (-1,):
 erz=rigid_shell_ear_root_z; etz=erz-rigid_shell_ear_span
 ep=[]; ex=rigid_shell_ear_close_x; rx=rigid_shell_ear_full_width/2*rigid_shell_ear_lower_scale; ry=rigid_shell_ear_full_depth/2*rigid_shell_ear_lower_scale
 for x,z,a,b in [(ex,etz,.5,.7),(ex+.8,etz+2,rx*3.5/5.4,ry*5/8.1),(ex+1,etz+7,rx,ry),(ex-1,erz-8,4,6),(rigid_shell_ear_top_x-2,erz-2,rigid_shell_ear_root_width/2,rigid_shell_ear_root_depth/2),(rigid_shell_ear_top_x-rigid_shell_ear_embed,erz,1,1.4)]:
  z=z-rigid_shell_ear_lower_extension*max(0,(erz-8-z)/(rigid_shell_ear_span-8))
  x=x+rigid_shell_ear_tip_out*max(0,(25.4-z)/(25.4-17))
  z=z+rigid_shell_ear_root_raise*max(0,(z-25.4)/(43-25.4))
  ep.append(Plane(origin=(s*x,shell_head_y+1,z))*Ellipse(a*rigid_shell_ear_thickening+rigid_shell_ear_root_extra*max(0,(z-30)/15),b+rigid_shell_ear_root_extra*max(0,(z-30)/15)))
 ear=loft(ep); ears.extend([ear,ear.mirror(Plane.YZ)])
 theta=asin(s*paw_spacing/2/41.75)
 hp=Plane(origin=(0,-40,0),x_dir=(sin(theta),cos(theta),0),z_dir=(cos(theta),-sin(theta),0))
 bend=acos(1-(r+drop)/br); curve=RadiusArc((bs,r),(bs-br*sin(bend),-drop),-br)
 path=hp*(Line((rigid_shell_hook_outer_reach,r),(bs,r))+curve); start=path.position_at(0)
 hook=sweep(Plane(origin=start,z_dir=path.tangent_at(0))*Circle(r),path=path)+Pos(path.position_at(1))*Sphere(r)+Pos(start)*Sphere(r)
 wrist=(mount.inverse()*Vertex(*start)).center(); root_world=start-path.tangent_at(0)*rigid_shell_straight_root_reach
 shoulder=(mount.inverse()*Vertex(*root_world)).center(); sr=(rigid_shell_shoulder_radius-rigid_shell_root_radius_reduction)*rigid_shell_limb_thickness_factor
 spine=Line(wrist,shoulder); sections=[]
 for t in [0,0.33,0.7,1]: sections.append(Plane(origin=spine.position_at(t),z_dir=spine.tangent_at(t))*Circle(r+(sr-r)*t))
 arm=loft(sections)+Pos(shoulder)*Sphere(sr)
 pivot=Vector(MUG_R*sin(theta),-40+MUG_R*cos(theta),0)
 tilt=Pos(pivot)*Rot(Z=-degrees(theta))*Rot(X=degrees(phi))*Rot(Z=degrees(theta))*Pos(-pivot)
 final_arm=mount.inverse()*tilt*mount*arm; upper=mount.inverse()*tilt*(mount*arm+hook)
 final_root=(mount.inverse()*tilt*mount*Vertex(*shoulder)).center(); roots.extend([final_root,Vector(-final_root.X,final_root.Y,final_root.Z)])
 assert final_arm.distance_to(head)>0.5
 assert abs((mount*upper).bounding_box().min.Z+target_drop)<0.0001
 arms.extend([final_arm,final_arm.mirror(Plane.YZ)]); uppers.extend([upper,upper.mirror(Plane.YZ)])
 # Preserve the exact old cup tangent point, not the old toe centre.
 old_c=Vector(s*shell_hind_spacing/2,foot_y-ss/2,fz)
 old_world=(mount*Vertex(*old_c)).center()
 normal_world=Vector(old_world.X,old_world.Y+40,0).normalized()
 normal_local=Vector(normal_world.X,normal_world.Y*cos(ay),-normal_world.Y*sin(ay))
 contact=old_c-normal_local*rr
 contacts.extend([contact,Vector(-contact.X,contact.Y,contact.Z)])
 tr=rr*rigid_shell_toe_scale; tc=contact+normal_local*tr
 toe=Pos(tc)*Sphere(tr)
 sec=[]
 for y,x,cz,rx,rz in [(tc.Y+1,tc.X,tc.Z,tr*.97,tr*.97),(tc.Y+3,tc.X,tc.Z,tr,tr),(1,s*shell_hind_spacing/2,fz,rr*.9,rr+rigid_shell_sole_trim),(9,s*shell_hind_spacing/2,fz,rr,rr+rigid_shell_sole_trim),(17,s*shell_hind_spacing/2,fz+1,rr,rr),(rigid_shell_foot_root_y,s*(shell_hind_spacing/2-2),fz+rigid_shell_foot_root_rise,rr*.7,rr*.8)]:
  sec.append(Plane(origin=(x,y,cz),x_dir=(1,0,0),z_dir=(0,-1,0))*Ellipse(rx,rz))
 foot=loft(sec)+toe
 foot=foot.intersect(Pos(0,0,shell_seat_z+50)*Box(150,150,100))
 toe_edges=[e for e in foot.edges() if e.geom_type==GeomType.BSPLINE and e.center().Y<0]
 foot=fillet(toe_edges,rigid_shell_toe_join_round)
 assert foot.is_valid
 feet.extend([foot,foot.mirror(Plane.YZ)])
rigid_shell_tail_axis_length=param('rigid_shell_tail_axis_length',8.0); rigid_shell_tail_out_angle=param('rigid_shell_tail_out_angle',25.0)
rigid_shell_tail_root_y=param('rigid_shell_tail_root_y',34.0); rigid_shell_tail_root_z=param('rigid_shell_tail_root_z',-27.0)
rigid_shell_tail_curve=param('rigid_shell_tail_curve',5.0); rigid_shell_tail_tip_radius=param('rigid_shell_tail_tip_radius',0.45)
tstart=Vector(0,rigid_shell_tail_root_y,rigid_shell_tail_root_z); tend=tstart+Vector(0,rigid_shell_tail_curve,rigid_shell_tail_axis_length)
tpath=Bezier(tstart,tstart+Vector(0,0,rigid_shell_tail_axis_length*.65),tend); tsections=[]
for t,scale in [(0,1),(.35,.9),(.7,.5),(1,rigid_shell_tail_tip_radius/shell_tail_radius)]: tsections.append(Plane(origin=tpath.position_at(t),z_dir=tpath.tangent_at(t))*Circle(shell_tail_radius*scale))
tail=loft(tsections)+Pos(tstart)*Sphere(shell_tail_radius)+Pos(tend)*Sphere(rigid_shell_tail_tip_radius)
shell=shell+tail
shell=shell+Pos(0,-8.8+muzzle_shift,27.3)*rounded(nose_width,5,nose_height,2.3)
a=radians(outlet_angle-shell_mount_angle)
p=Plane(origin=(0,-12,shell_mouth_z),x_dir=(1,0,0),z_dir=(0,cos(a),sin(a))); shell=shell-extrude(p*SlotOverall(outlet_width*rigid_shell_outlet_width_factor,outlet_height),amount=23)
for x in (-7,0,7):
 p=Plane(origin=(x,shell_head_y+head_depth/2+1,34),x_dir=(1,0,0),z_dir=(0,-1,0)); shell=shell-extrude(p*SlotOverall(9,2,rotation=90),amount=7)
p=Plane(origin=(0,shell_head_y+17,-4),x_dir=(1,0,0),z_dir=(0,-1,0)); shell=shell-extrude(p*Circle(button_hole_diameter/2),amount=8)
p=Plane(origin=(0,shell_head_y+5,shell_seat_z-1)); shell=shell-extrude(p*SlotOverall(usb_cutout_width,usb_cutout_height),amount=7)
for upper in uppers: shell=shell+upper
shoulder_edges=[e for e in shell.edges() if e.geom_type==GeomType.BSPLINE and abs(e.center().X)>10 and 3<e.center().Z<6 and 15<e.center().Y<18 and any(e.distance_to(u)<1e-5 for u in uppers)]
assert len(shoulder_edges)==2
shell=fillet(shoulder_edges,rigid_shell_shoulder_soft)
for foot in feet: shell=shell+foot
for ear in ears: shell=shell+ear
root_edges=[e for e in shell.edges() if e.geom_type==GeomType.BSPLINE and -39<e.center().Z<-24 and abs(e.center().X)>4 and e.center().Y>0 and min(f.distance_to(Vertex(*e.position_at(.5))) for f in body.faces())<1e-5 and min(f.distance_to(Vertex(*e.position_at(.5))) for foot in feet for f in foot.faces())<1e-5]
assert len(root_edges)==12
shell=fillet(root_edges,rigid_shell_foot_root_blend)
assert len(shell.solids())==1 and shell.is_valid
assert abs(uppers[0].volume-uppers[1].volume)<1e-6
assert abs(body.bounding_box().min.Z-shell_seat_z)<0.0001
wall=Pos(0,-40,-35)*Cylinder(MUG_OUTER,70)
for foot,contact in zip(feet,contacts):
 assert (mount*foot).distance_to(wall)<0.0001
 assert min(f.distance_to(Vertex(*contact)) for f in shell.faces())<0.0001
 assert abs(foot.bounding_box().min.Z-shell_seat_z)<0.0001
 assert sum(f.area for f in foot.faces() if f.geom_type==GeomType.PLANE and abs(f.center().Z-shell_seat_z)<0.0001)>50
print('toe diameter',2*tr,'toe centre lift',tc.Z-fz,'toe bottom clearance',tc.Z-tr-shell_seat_z,'root blends',len(root_edges))
publish('rigid_shell',shell,'Soft flat sole toes')