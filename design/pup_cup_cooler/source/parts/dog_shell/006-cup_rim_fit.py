# Compact analytic hidden reliefs plus three removable TPU contact pieces.
# No cup solid is used as a cutter; frozen paws, feet, reference mug and hanging pose do not move.
rim_fore_relief_width=param('rim_fore_relief_width',8.8); rim_fore_relief_depth=param('rim_fore_relief_depth',6.0); rim_fore_relief_height=param('rim_fore_relief_height',5.4)
rim_fore_relief_x=param('rim_fore_relief_x',13.5); rim_fore_relief_y=param('rim_fore_relief_y',-4.0); rim_fore_relief_z=param('rim_fore_relief_z',-2.0)
rim_center_relief_width=param('rim_center_relief_width',20.0); rim_center_relief_depth=param('rim_center_relief_depth',1.2); rim_center_relief_height=param('rim_center_relief_height',1.2)
rim_hind_relief_width=param('rim_hind_relief_width',8.0); rim_hind_relief_depth=param('rim_hind_relief_depth',3.0); rim_hind_relief_height=param('rim_hind_relief_height',5.4)
rim_hind_relief_x=param('rim_hind_relief_x',13.2); rim_hind_relief_y=param('rim_hind_relief_y',2.25); rim_hind_relief_z=param('rim_hind_relief_z',-21.25)
rim_grip_width=param('rim_grip_width',8.0); rim_grip_bridge_depth=param('rim_grip_bridge_depth',8.0); rim_grip_bridge_thickness=param('rim_grip_bridge_thickness',1.5)
rim_grip_outer_leg_thickness=param('rim_grip_outer_leg_thickness',1.6); rim_grip_inner_leg_thickness=param('rim_grip_inner_leg_thickness',1.2); rim_grip_leg_depth=param('rim_grip_leg_depth',7.5)
rim_grip_slot_max=param('rim_grip_slot_max',5.2); rim_grip_finger_reach=param('rim_grip_finger_reach',2.0); rim_grip_finger_thickness=param('rim_grip_finger_thickness',0.65)
rim_grip_lip_depth=param('rim_grip_lip_depth',2.2); rim_grip_lip_height=param('rim_grip_lip_height',2.4)
rim_grip_paw_pad_width=param('rim_grip_paw_pad_width',6.5); rim_grip_paw_pad_depth=param('rim_grip_paw_pad_depth',3.8); rim_grip_paw_pad_thickness=param('rim_grip_paw_pad_thickness',0.8)
rim_grip_paw_pad_spacing=param('rim_grip_paw_pad_spacing',27.0); rim_grip_outer_tangent_y=param('rim_grip_outer_tangent_y',3.5)

def soft_box(w,d,h,r):
 b=Box(w,d,h); return fillet(b.edges(),min(r,w/2-.01,d/2-.01,h/2-.01))

for sx in (-1,1): shell=shell-(contact_mount.inverse()*(Pos(sx*rim_fore_relief_x,rim_fore_relief_y,rim_fore_relief_z)*soft_box(rim_fore_relief_width,rim_fore_relief_depth,rim_fore_relief_height,1.0)))
shell=shell-(contact_mount.inverse()*(Pos(0,-2.8,-0.35)*soft_box(rim_center_relief_width,rim_center_relief_depth,rim_center_relief_height,0.35)))
for sx in (-1,1): shell=shell-(contact_mount.inverse()*(Pos(sx*rim_hind_relief_x,rim_hind_relief_y,rim_hind_relief_z)*soft_box(rim_hind_relief_width,rim_hind_relief_depth,rim_hind_relief_height,0.7)))
assert shell.is_valid and len(shell.solids())==1
outer_y=rim_grip_outer_tangent_y+rim_grip_outer_leg_thickness/2; inner_face=rim_grip_outer_tangent_y-rim_grip_slot_max; inner_y=inner_face-rim_grip_inner_leg_thickness/2
outer_leg=Pos(0,outer_y,-rim_grip_leg_depth/2)*soft_box(rim_grip_width,rim_grip_outer_leg_thickness,rim_grip_leg_depth,0.35)
inner_leg=Pos(0,inner_y,-rim_grip_leg_depth/2)*soft_box(rim_grip_width,rim_grip_inner_leg_thickness,rim_grip_leg_depth,0.3)
bridge=Pos(0,(outer_y+inner_y)/2,rim_grip_bridge_thickness/2)*soft_box(rim_grip_width,rim_grip_bridge_depth,rim_grip_bridge_thickness,0.35)
lip=Pos(0,rim_grip_outer_tangent_y+rim_grip_lip_depth/2,-0.8)*soft_box(rim_grip_width,rim_grip_lip_depth,rim_grip_lip_height,0.45)
central_raw=outer_leg+inner_leg+bridge+lip
for z in (-2.5,-5.2):
 finger=Box(rim_grip_width-1.0,rim_grip_finger_reach,rim_grip_finger_thickness,align=(Align.CENTER,Align.MIN,Align.CENTER)); central_raw=central_raw+Pos(0,inner_face-0.1,z)*finger
pad_raw=[Pos(sx*rim_grip_paw_pad_spacing/2,-0.55,-0.15)*soft_box(rim_grip_paw_pad_width,rim_grip_paw_pad_depth,rim_grip_paw_pad_thickness,0.35) for sx in (-1,1)]
central_local=(contact_mount.inverse()*central_raw)-shell; pad_local=[(contact_mount.inverse()*pad)-shell for pad in pad_raw]
local_grip=Compound(children=[central_local]+pad_local); assert local_grip.is_valid
world_central=contact_mount*central_local; world_pads=[contact_mount*p for p in pad_local]; world_grip=Compound(children=[world_central]+world_pads)
assert central_local.distance_to(shell)<1e-5 and all(p.distance_to(shell)<1e-5 for p in pad_local)
placed_shell=contact_mount*shell
for inner_d in (60.0,70.0,80.0,90.0,100.0):
 for wall in (2.5,5.0):
  ri=inner_d/2; ro=ri+wall; cy=rim_grip_outer_tangent_y-ro; cup=Pos(0,cy,-32.5)*Cylinder(ro,65)-Pos(0,cy,-29.5)*Cylinder(ri,63)
  rigid_common=placed_shell.intersect(cup); rigid_overlap=sum(s.volume for s in rigid_common.solids()) if rigid_common else 0.0
  central_hit=world_central.intersect(cup); central_contact=sum(s.volume for s in central_hit.solids()) if central_hit else 0.0
  paw_contact=0.0
  for pad in world_pads:
   hit=pad.intersect(cup); paw_contact+=sum(s.volume for s in hit.solids()) if hit else 0.0
  intrusion=max(0.0,(rim_grip_outer_tangent_y-wall)-world_grip.bounding_box().min.Y)
  assert rigid_overlap<1e-5,(inner_d,wall,'rigid overlap',rigid_overlap)
  assert central_contact>0.2 and paw_contact>0.2,(inner_d,wall,'TPU contact',central_contact,paw_contact)
  assert intrusion<=12.0+1e-6,(inner_d,wall,'intrusion',intrusion)
  print('RIM_FIT_PASS',inner_d,wall,'central_mm3',central_contact,'paw_mm3',paw_contact,'intrusion_mm',intrusion)
publish('rigid_shell',shell,'Universal rim-clearance shell')
publish('cup_rim_grip',local_grip,'Compact TPU rim set')