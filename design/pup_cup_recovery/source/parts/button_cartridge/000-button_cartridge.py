# Centered clip-in button cartridge; fixed guide, T-drive and switch interface.
cartridge_x=param('cartridge_x',0)
cartridge_z=param('cartridge_z',-4.5)
cartridge_surface_y=param('cartridge_surface_y',29.5)
cartridge_flange_width=param('cartridge_flange_width',11.4)
cartridge_flange_height=param('cartridge_flange_height',11.4)
cartridge_flange_thickness=param('cartridge_flange_thickness',1.2)
cartridge_flange_corner_radius=param('cartridge_flange_corner_radius',2)
cartridge_guide_outer_width=param('cartridge_guide_outer_width',6.4)
cartridge_guide_outer_height=param('cartridge_guide_outer_height',5.8)
cartridge_guide_bore_width=param('cartridge_guide_bore_width',4)
cartridge_guide_bore_height=param('cartridge_guide_bore_height',3.4)
cartridge_sleeve_length=param('cartridge_sleeve_length',3.4)
cartridge_clip_arm_thickness=param('cartridge_clip_arm_thickness',0.7)
cartridge_clip_arm_length=param('cartridge_clip_arm_length',4.5)
cartridge_clip_arm_width=param('cartridge_clip_arm_width',2.4)
cartridge_clip_spacing=param('cartridge_clip_spacing',7)
cartridge_clip_hook_overhang=param('cartridge_clip_hook_overhang',0.45)
cartridge_clip_hook_depth=param('cartridge_clip_hook_depth',1.2)
button_cap_diameter=param('button_cap_diameter',8)
button_cap_thickness=param('button_cap_thickness',1)
button_cap_surface_gap=param('button_cap_surface_gap',0.5)
button_cap_flush_extension=param('button_cap_flush_extension',1.6)
button_cap_dome_height=param('button_cap_dome_height',0.2) # retained legacy control; no independent spherical dome in matched-skin mode
back_button_skin_roundness=param('back_button_skin_roundness',0.455)
back_button_edge_round=param('back_button_edge_round',0.12)
button_slider_width=param('button_slider_width',3.6)
button_slider_height=param('button_slider_height',3)
button_slider_neck_width=param('button_slider_neck_width',3.1)
button_slider_neck_height=param('button_slider_neck_height',2.5)
button_pretravel_gap=param('button_pretravel_gap',0.15)
button_travel=param('button_travel',0.4)
button_switch_face_y=param('button_switch_face_y',24.6)
drive_clip_outer_width=param('drive_clip_outer_width',5.2)
drive_clip_outer_height=param('drive_clip_outer_height',4.6)
drive_clip_inner_width=param('drive_clip_inner_width',3.2)
drive_clip_inner_height=param('drive_clip_inner_height',2.6)
drive_clip_thickness=param('drive_clip_thickness',0.8)
drive_clip_battery_relief_x=param('drive_clip_battery_relief_x',-0.75)
drive_arm_thickness=param('drive_arm_thickness',1)
drive_arm_root_height=param('drive_arm_root_height',3)
drive_arm_tip_height=param('drive_arm_tip_height',1.7)
drive_arm_root_clear_x=param('drive_arm_root_clear_x',1.9)
drive_arm_tip_start_x=param('drive_arm_tip_start_x',3.75)
drive_arm_tip_end_x=param('drive_arm_tip_end_x',4.55)
stem_tip_y=button_switch_face_y+button_pretravel_gap
flange_inner_y=cartridge_surface_y
flange_plane=Plane(origin=(cartridge_x,flange_inner_y,cartridge_z),x_dir=(1,0,0),z_dir=(0,-1,0))
flange_profile=RectangleRounded(cartridge_flange_width,cartridge_flange_height,cartridge_flange_corner_radius)
flange=extrude(flange_plane*flange_profile,amount=-cartridge_flange_thickness)
flange_bore=Pos(cartridge_x,flange_inner_y+cartridge_flange_thickness/2,cartridge_z)*Box(cartridge_guide_bore_width,cartridge_flange_thickness+0.4,cartridge_guide_height if False else cartridge_guide_bore_height)
flange=flange-flange_bore
guide_outer=Pos(cartridge_x,flange_inner_y-cartridge_sleeve_length/2,cartridge_z)*Box(cartridge_guide_outer_width,cartridge_sleeve_length,cartridge_guide_outer_height)
guide_inner=Pos(cartridge_x,flange_inner_y-cartridge_sleeve_length/2,cartridge_z)*Box(cartridge_guide_bore_width,cartridge_sleeve_length+0.4,cartridge_guide_bore_height)
keyed_guide=guide_outer-guide_inner
button_guide=flange+keyed_guide
arm_center_y=flange_inner_y-cartridge_clip_arm_length/2
for sz in (-1,1):
 arm_z=cartridge_z+sz*cartridge_clip_spacing/2
 arm=Pos(cartridge_x,arm_center_y,arm_z)*Box(cartridge_clip_arm_width,cartridge_clip_arm_length,cartridge_clip_arm_thickness)
 hook_z=cartridge_z+sz*(cartridge_clip_spacing/2+cartridge_clip_arm_thickness/2+cartridge_clip_hook_overhang/2-0.05)
 hook_y=flange_inner_y-cartridge_clip_arm_length+cartridge_clip_hook_depth/2
 hook=Pos(cartridge_x,hook_y,hook_z)*Box(cartridge_clip_arm_width,cartridge_clip_hook_depth,cartridge_clip_hook_overhang+0.1)
 hook=chamfer(hook.edges(),0.18)
 button_guide=button_guide+arm+hook
assert cartridge_clip_arm_length/cartridge_clip_arm_thickness>=6
assert button_guide.is_valid and len(button_guide.solids())==1
flange_outer_y=flange_inner_y+cartridge_flange_thickness
cap_inner_y=flange_outer_y+button_cap_surface_gap+button_cap_flush_extension
# Geometric interface copied exactly from dog_shell Build68 body stations, not a purchased asset.
# Surface validation must compare this witness loft to dog_shell whenever its stations change.
# All station dimensions are frozen interface references; only the matched corner-roundness is adjustable.
BACK_SKIN_STATIONS=[(1,18,14,3),(3,32,25,3),(8,44,33,2),(14,44,34,1),(20,42,33,0),(26,38,32,0),(32,36,32,0),(40,36,32,0),(44,36,32,0),(50,32,28,0),(56,20,16,0)]
BACK_SKIN_SEAT_Z=-40.0
BACK_SKIN_CENTER_Y=17.5
BACK_SKIN_HIP_SETBACK=1.5
skin_profiles=[]
for dz,w,d,dy in BACK_SKIN_STATIONS:
 z=BACK_SKIN_SEAT_Z+dz-max(0,(8-dz)/7)
 cy=BACK_SKIN_CENTER_Y+dy+BACK_SKIN_HIP_SETBACK*min(1,max(0,(-z-8)/12))
 skin_profiles.append(Plane(origin=(0,cy,z))*RectangleRounded(w,d,min(w,d)*back_button_skin_roundness))
back_skin_witness=loft(skin_profiles)
# Extend only the cap backing into existing aperture space, without shortening or relocating the slider.
cap_rear_y=cap_inner_y-button_cap_thickness
cap_plane=Plane(origin=(cartridge_x,cap_rear_y,cartridge_z),x_dir=(1,0,0),z_dir=(0,1,0))
cap_blank=extrude(cap_plane*Circle(button_cap_diameter/2),amount=button_cap_diameter)
button_cap=back_skin_witness.intersect(cap_blank)
assert button_cap and button_cap.is_valid and len(button_cap.solids())==1
button_cap=fillet([e for e in button_cap.edges() if e.geom_type!=GeomType.LINE],back_button_edge_round)
assert button_cap.bounding_box().max.Y-cap_rear_y>button_cap_thickness
assert cap_rear_y-flange_outer_y-button_travel>0.5
clip_rear_y=stem_tip_y+drive_clip_thickness
stem_rear_y=cap_inner_y+0.2
slider_main=Pos(cartridge_x,(stem_rear_y+clip_rear_y)/2,cartridge_z)*Box(button_slider_width,stem_rear_y-clip_rear_y,button_slider_height)
slider_neck=Pos(cartridge_x,(clip_rear_y+stem_tip_y)/2,cartridge_z)*Box(button_slider_neck_width,clip_rear_y-stem_tip_y,button_slider_neck_height)
back_button=button_cap+slider_main+slider_neck
assert back_button.is_valid and len(back_button.solids())==1
clip_center_y=stem_tip_y+drive_clip_thickness/2
clip_outer=Pos(cartridge_x,clip_center_y,cartridge_z)*Box(drive_clip_outer_width,drive_clip_thickness,drive_clip_outer_height)
clip_inner=Pos(cartridge_x,clip_center_y,cartridge_z)*Box(drive_clip_inner_width,drive_clip_thickness+0.2,drive_clip_inner_height)
button_retainer=clip_outer-clip_inner
clip_left_edge=cartridge_x-drive_clip_outer_width/2
entry_slot=Pos((clip_left_edge+drive_clip_battery_relief_x)/2,clip_center_y,cartridge_z)*Box(drive_clip_battery_relief_x-clip_left_edge+0.1,drive_clip_thickness+0.3,drive_clip_outer_height+0.2)
button_retainer=button_retainer-entry_slot
arm_center_y=stem_tip_y+drive_arm_thickness/2
root_arm=Pos((drive_arm_root_clear_x+drive_arm_tip_start_x)/2,arm_center_y,cartridge_z)*Box(drive_arm_tip_start_x-drive_arm_root_clear_x,drive_arm_thickness,drive_arm_root_height)
tip_arm=Pos((drive_arm_tip_start_x+drive_arm_tip_end_x)/2,arm_center_y,cartridge_z)*Box(drive_arm_tip_end_x-drive_arm_tip_start_x,drive_arm_thickness,drive_arm_tip_height)
button_retainer=button_retainer+root_arm+tip_arm
assert button_retainer.is_valid and len(button_retainer.solids())==1
assert button_slider_width+0.4<=cartridge_guide_bore_width
assert button_slider_height+0.4<=cartridge_guide_bore_height
assert button_slider_neck_width<drive_clip_inner_width
assert button_slider_neck_height<drive_clip_inner_height
assert drive_clip_battery_relief_x<0
assert drive_arm_root_clear_x>button_slider_width/2-0.15
assert button_pretravel_gap<button_travel
assert button_cap_surface_gap>button_travel
assert button_cap_dome_height>0 and button_cap_dome_height<0.5
print('MATCHED_SKIN_BUTTON','DIAMETER',button_cap_diameter,'EDGE_ROUND',back_button_edge_round,'ROUNDNESS',back_button_skin_roundness,'CAP_REAR_Y',cap_rear_y)
print('T_DRIVE','FACE_Y',stem_tip_y,'SWITCH_Y',button_switch_face_y,'PRETRAVEL',button_pretravel_gap,'TRAVEL',button_travel)
publish('button_guide',button_guide,'Keyed button guide')
publish('back_button',back_button,'Back-skin matched button')
publish('button_retainer',button_retainer,'T-drive clip')