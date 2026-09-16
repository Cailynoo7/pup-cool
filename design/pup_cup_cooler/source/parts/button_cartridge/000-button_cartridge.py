# Independent clip-in button cartridge. The cover only supplies a recessed opening.
cartridge_x=param('cartridge_x',2.65)
cartridge_z=param('cartridge_z',-4.5)
cartridge_surface_y=param('cartridge_surface_y',29.5)
cartridge_flange_width=param('cartridge_flange_width',11.4)
cartridge_flange_height=param('cartridge_flange_height',11.4)
cartridge_flange_thickness=param('cartridge_flange_thickness',1.2)
cartridge_flange_corner_radius=param('cartridge_flange_corner_radius',2.0)
cartridge_sleeve_outer_diameter=param('cartridge_sleeve_outer_diameter',5.6)
cartridge_sleeve_bore_diameter=param('cartridge_sleeve_bore_diameter',3.2)
cartridge_sleeve_length=param('cartridge_sleeve_length',3.2)
cartridge_clip_arm_thickness=param('cartridge_clip_arm_thickness',0.7)
cartridge_clip_arm_length=param('cartridge_clip_arm_length',4.5)
cartridge_clip_arm_width=param('cartridge_clip_arm_width',2.4)
cartridge_clip_spacing=param('cartridge_clip_spacing',7.0)
cartridge_clip_hook_overhang=param('cartridge_clip_hook_overhang',0.45)
cartridge_clip_hook_depth=param('cartridge_clip_hook_depth',1.2)
button_cap_diameter=param('button_cap_diameter',8.0)
button_cap_thickness=param('button_cap_thickness',1.0)
button_cap_surface_gap=param('button_cap_surface_gap',0.5)
button_stem_diameter=param('button_stem_diameter',2.8)
button_retainer_groove_diameter=param('button_retainer_groove_diameter',2.5)
button_pretravel_gap=param('button_pretravel_gap',0.15)
button_travel=param('button_travel',0.4)
button_switch_face_y=param('button_switch_face_y',24.6)
button_retainer_outer_diameter=param('button_retainer_outer_diameter',4.6)
button_retainer_thickness=param('button_retainer_thickness',0.8)
stem_tip_y=button_switch_face_y+button_pretravel_gap
flange_inner_y=cartridge_surface_y
flange_plane=Plane(origin=(cartridge_x,flange_inner_y,cartridge_z),x_dir=(1,0,0),z_dir=(0,-1,0))
flange_profile=RectangleRounded(cartridge_flange_width,cartridge_flange_height,cartridge_flange_corner_radius)
flange=extrude(flange_plane*flange_profile,amount=-cartridge_flange_thickness)
flange_bore=extrude(flange_plane*Circle(cartridge_sleeve_bore_diameter/2),amount=-cartridge_flange_thickness-0.4)
flange=flange-flange_bore
sleeve_outer=extrude(flange_plane*Circle(cartridge_sleeve_outer_diameter/2),amount=cartridge_sleeve_length)
sleeve_inner=extrude(flange_plane*Circle(cartridge_sleeve_bore_diameter/2),amount=cartridge_sleeve_length+0.4)
sleeve=sleeve_outer-sleeve_inner
button_guide=flange+sleeve
arm_center_y=flange_inner_y-cartridge_clip_arm_length/2
for sx in (-1,1):
 arm_x=cartridge_x+sx*cartridge_clip_spacing/2
 arm=Pos(arm_x,arm_center_y,cartridge_z)*Box(cartridge_clip_arm_thickness,cartridge_clip_arm_length,cartridge_clip_arm_width)
 hook_x=cartridge_x+sx*(cartridge_clip_spacing/2+cartridge_clip_arm_thickness/2+cartridge_clip_hook_overhang/2-0.05)
 hook_y=flange_inner_y-cartridge_clip_arm_length+cartridge_clip_hook_depth/2
 hook=Pos(hook_x,hook_y,cartridge_z)*Box(cartridge_clip_hook_overhang+0.1,cartridge_clip_hook_depth,cartridge_clip_arm_width)
 hook=chamfer(hook.edges(),0.18)
 button_guide=button_guide+arm+hook
assert cartridge_clip_arm_length/cartridge_clip_arm_thickness>=6
assert button_guide.is_valid and len(button_guide.solids())==1
flange_outer_y=flange_inner_y+cartridge_flange_thickness
cap_inner_y=flange_outer_y+button_cap_surface_gap
cap_plane=Plane(origin=(cartridge_x,cap_inner_y,cartridge_z),x_dir=(1,0,0),z_dir=(0,-1,0))
button_cap=extrude(cap_plane*Circle(button_cap_diameter/2),amount=-button_cap_thickness)
button_cap=fillet(button_cap.edges(),0.3)
stem_rear_y=cap_inner_y+0.2
stem_plane=Plane(origin=(cartridge_x,stem_rear_y,cartridge_z),x_dir=(1,0,0),z_dir=(0,-1,0))
button_stem=extrude(stem_plane*Circle(button_stem_diameter/2),amount=stem_rear_y-stem_tip_y)
retainer_y=flange_inner_y-cartridge_sleeve_length-0.35
retainer_inner_face_y=retainer_y-button_retainer_thickness
retainer_drive_extension=retainer_inner_face_y-stem_tip_y
assert retainer_drive_extension>=0
retainer_total_depth=button_retainer_thickness+retainer_drive_extension
groove_plane=Plane(origin=(cartridge_x,retainer_y,cartridge_z),x_dir=(1,0,0),z_dir=(0,-1,0))
groove_outer=extrude(groove_plane*Circle(button_stem_diameter/2+0.2),amount=button_retainer_thickness)
groove_core=extrude(groove_plane*Circle(button_retainer_groove_diameter/2),amount=button_retainer_thickness+0.1)
button_stem=button_stem-(groove_outer-groove_core)
back_button=button_cap+button_stem
assert back_button.is_valid and len(back_button.solids())==1
# The 0.8 mm C-ring grips only the shaft groove. The deeper drive collar has
# a 3.0 mm sliding bore, so it transfers force without cutting into the 2.8 mm stem.
ring_outer=extrude(groove_plane*Circle(button_retainer_outer_diameter/2),amount=button_retainer_thickness)
ring_inner=extrude(groove_plane*Circle((button_retainer_groove_diameter+0.1)/2),amount=button_retainer_thickness+0.1)
retainer_ring=ring_outer-ring_inner
drive_plane=Plane(origin=(cartridge_x,retainer_inner_face_y,cartridge_z),x_dir=(1,0,0),z_dir=(0,-1,0))
drive_outer=extrude(drive_plane*Circle(button_retainer_outer_diameter/2),amount=retainer_drive_extension)
drive_inner=extrude(drive_plane*Circle((button_stem_diameter+0.2)/2),amount=retainer_drive_extension+0.1)
drive_collar=drive_outer-drive_inner
button_retainer=retainer_ring+drive_collar
retainer_slot=Pos(cartridge_x+button_retainer_outer_diameter/2,retainer_y-retainer_total_depth/2,cartridge_z)*Box(button_retainer_outer_diameter,retainer_total_depth+0.4,1.2)
button_retainer=button_retainer-retainer_slot
assert button_retainer.is_valid and len(button_retainer.solids())==1
assert button_pretravel_gap<button_travel
assert button_cap_surface_gap>button_travel
assert abs((retainer_y-retainer_total_depth)-stem_tip_y)<0.001
assert stem_tip_y-button_travel<button_switch_face_y
print('BUTTON_CARTRIDGE','SURFACE_Y',cartridge_surface_y,'FLANGE_OUTER_Y',flange_outer_y,'SLEEVE_END_Y',flange_inner_y-cartridge_sleeve_length,'CLIP_RATIO',cartridge_clip_arm_length/cartridge_clip_arm_thickness)
print('BUTTON_DRIVE','CAP',button_cap_diameter,'STEM',button_stem_diameter,'DRIVE_FACE_Y',retainer_y-retainer_total_depth,'SWITCH_Y',button_switch_face_y,'PRETRAVEL',button_pretravel_gap,'TRAVEL',button_travel,'OVERTRAVEL',button_travel-button_pretravel_gap-0.2)
publish('button_guide',button_guide,'Button guide')
publish('back_button',back_button,'Back button')
publish('button_retainer',button_retainer,'Drive retainer')