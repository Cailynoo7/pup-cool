# Centered clip-in button cartridge with a keyed linear slider and removable T-drive clip.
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
button_cap_dome_height=param('button_cap_dome_height',0.2)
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
flange_bore=Pos(cartridge_x,flange_inner_y+cartridge_flange_thickness/2,cartridge_z)*Box(cartridge_guide_bore_width,cartridge_flange_thickness+0.4,cartridge_guide_bore_height)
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
cap_plane=Plane(origin=(cartridge_x,cap_inner_y,cartridge_z),x_dir=(1,0,0),z_dir=(0,-1,0))
button_cap=extrude(cap_plane*Circle(button_cap_diameter/2),amount=-button_cap_thickness)
button_cap=fillet(button_cap.edges(),0.3)
# Shallow spherical crown follows the rounded back instead of presenting a flat recessed disk.
cap_outer_y=cap_inner_y+button_cap_thickness
cap_radius=button_cap_diameter/2
crown_radius=(cap_radius*cap_radius+button_cap_dome_height*button_cap_dome_height)/(2*button_cap_dome_height)
crown_center_y=cap_outer_y-(crown_radius-button_cap_dome_height)
crown_sphere=Pos(cartridge_x,crown_center_y,cartridge_z)*Sphere(crown_radius)
crown_plane=Plane(origin=(cartridge_x,cap_outer_y-0.05,cartridge_z),x_dir=(1,0,0),z_dir=(0,-1,0))
crown_clip=extrude(crown_plane*Circle(cap_radius),amount=-(button_cap_dome_height+0.1))
button_cap=button_cap+(crown_sphere.intersect(crown_clip))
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
# Full-height -X service opening clears the frozen battery envelope.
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
print('FLUSH_BUTTON','X',cartridge_x,'CAP',button_cap_diameter,'EXTENSION',button_cap_flush_extension,'DOME',button_cap_dome_height,'SLIDER',button_slider_width,button_slider_height,'GUIDE_BORE',cartridge_guide_bore_width,cartridge_guide_bore_height)
print('T_DRIVE','FACE_Y',stem_tip_y,'SWITCH_Y',button_switch_face_y,'PRETRAVEL',button_pretravel_gap,'TIP_X',drive_arm_tip_start_x,drive_arm_tip_end_x,'TIP_Z',drive_arm_tip_height,'TRAVEL',button_travel,'BATTERY_RELIEF_X',drive_clip_battery_relief_x)
publish('button_guide',button_guide,'Keyed button guide')
back_button.color=srgb('#F6E3D5')
publish('back_button',back_button,'Flush curved back button')
publish('button_retainer',button_retainer,'T-drive clip')