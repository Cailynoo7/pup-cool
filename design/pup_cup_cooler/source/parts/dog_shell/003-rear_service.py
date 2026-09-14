# Rear maintenance opening and removable cover. The cover is extracted from
# the original head surface so the eight intake capsules and Q-style contour
# remain exactly where they were.
rear_cover_width=param('rear_cover_width',29.0)
rear_cover_height=param('rear_cover_height',31.0)
rear_cover_corner_radius=param('rear_cover_corner_radius',6.25)
rear_cover_perimeter_gap=param('rear_cover_perimeter_gap',0.25)
rear_cover_cut_depth=param('rear_cover_cut_depth',22.0)
rear_cover_capture_depth=param('rear_cover_capture_depth',20.5)
rear_cover_center_z=param('rear_cover_center_z',29.0)
rear_cover_top_tongue_width=param('rear_cover_top_tongue_width',5.0)
rear_cover_top_tongue_depth=param('rear_cover_top_tongue_depth',3.0)
rear_cover_top_tongue_height=param('rear_cover_top_tongue_height',1.2)
rear_cover_top_tongue_spacing=param('rear_cover_top_tongue_spacing',14.0)
rear_cover_latch_width=param('rear_cover_latch_width',5.0)
rear_cover_latch_arm_length=param('rear_cover_latch_arm_length',8.0)
rear_cover_latch_arm_thickness=param('rear_cover_latch_arm_thickness',0.9)
rear_cover_latch_undercut=param('rear_cover_latch_undercut',0.45)
rear_cover_latch_clearance=param('rear_cover_latch_clearance',0.25)
fan_axial_stop_width=param('fan_axial_stop_width',3.5)
fan_axial_stop_height=param('fan_axial_stop_height',4.0)
fan_axial_stop_depth=param('fan_axial_stop_depth',1.2)
fan_axial_stop_installed_gap=param('fan_axial_stop_installed_gap',0.05)
fan_axial_stop_x=param('fan_axial_stop_x',6.0)
fan_axial_stop_z=param('fan_axial_stop_z',-5.0)
REAR_TOOL_Y=40.0
rear_plane=Plane(origin=(0,REAR_TOOL_Y,rear_cover_center_z),x_dir=(1,0,0),z_dir=(0,-1,0))
opening_profile=RectangleRounded(rear_cover_width+2*rear_cover_perimeter_gap,rear_cover_height+2*rear_cover_perimeter_gap,rear_cover_corner_radius+rear_cover_perimeter_gap)
cover_profile=RectangleRounded(rear_cover_width,rear_cover_height,rear_cover_corner_radius)
opening_tool=extrude(rear_plane*opening_profile,amount=rear_cover_cut_depth)
cover_capture=extrude(rear_plane*cover_profile,amount=rear_cover_capture_depth)
rear_cover=shell.intersect(cover_capture)
service_shell=shell-opening_tool
assert rear_cover and rear_cover.is_valid and len(rear_cover.solids())==1
assert service_shell.is_valid and len(service_shell.solids())==1
# Two hidden upper tongues enter clearance pockets first.
tongue_z=rear_cover_center_z+rear_cover_height/2-0.1
for x in (-rear_cover_top_tongue_spacing/2,rear_cover_top_tongue_spacing/2):
 tongue=Pos(x,REAR_TOOL_Y-rear_cover_capture_depth+rear_cover_top_tongue_depth/2,tongue_z)*Box(rear_cover_top_tongue_width,rear_cover_top_tongue_depth,rear_cover_top_tongue_height)
 pocket=Pos(x,REAR_TOOL_Y-rear_cover_capture_depth+rear_cover_top_tongue_depth/2,tongue_z)*Box(rear_cover_top_tongue_width+0.5,rear_cover_top_tongue_depth+0.5,rear_cover_top_tongue_height+0.5)
 rear_cover=rear_cover+tongue
 service_shell=service_shell-pocket
# Bottom internal cantilever latch.
latch_inner_y=REAR_TOOL_Y-rear_cover_capture_depth
latch_bottom_z=rear_cover_center_z-rear_cover_height/2+1.8
root=Pos(0,latch_inner_y-0.4,latch_bottom_z+6.8)*Box(rear_cover_latch_width,1.2,1.4)
arm=Pos(0,latch_inner_y-1.05,latch_bottom_z+3.4)*Box(rear_cover_latch_width,rear_cover_latch_arm_thickness,rear_cover_latch_arm_length)
hook=Pos(0,latch_inner_y-1.70,latch_bottom_z)*Box(rear_cover_latch_width,rear_cover_latch_undercut,1.2)
rear_cover=rear_cover+root+arm+hook
latch_pocket=Pos(0,latch_inner_y-1.70,latch_bottom_z)*Box(rear_cover_latch_width+2*rear_cover_latch_clearance,rear_cover_latch_undercut+2*rear_cover_latch_clearance,1.2+2*rear_cover_latch_clearance)
service_shell=service_shell-latch_pocket
# No battery, PCB, switch, connector body, carrier, liner, harness cavity, or
# rear-button patch is modeled in this structural baseline. The original bottom
# USB-C shell cutout remains in the preceding dog-shell cell.
assert service_shell.is_valid and len(service_shell.solids())==1
# Two removable TPU axial-stop pads for the retained blower system.
FAN_FRAME=Pos(0.0,16.5810107580242,29.645123771972028)*Rot(X=-35.0)
FAN_REAR_Y=2.6375
stop_center_y=FAN_REAR_Y+fan_axial_stop_installed_gap+fan_axial_stop_depth/2
stop_parts=[]
for x in (-fan_axial_stop_x,fan_axial_stop_x):
 stop=Pos(x,stop_center_y,fan_axial_stop_z)*Box(fan_axial_stop_width,fan_axial_stop_depth,fan_axial_stop_height)
 stop=stop.moved(FAN_FRAME)
 rear_cover=rear_cover-stop
 stop_parts.append(stop)
axial_stops=Compound(stop_parts)
assert rear_cover.is_valid and len(rear_cover.solids())==1
assert service_shell.is_valid and len(service_shell.solids())==1
print('REAR_COVER','OPENING',rear_cover_width+2*rear_cover_perimeter_gap,rear_cover_height+2*rear_cover_perimeter_gap,'COVER',rear_cover_width,rear_cover_height,'GAP',rear_cover_perimeter_gap,'LATCH_RATIO',rear_cover_latch_arm_length/rear_cover_latch_arm_thickness,'UNDERCUT',rear_cover_latch_undercut,'AXIAL_STOP_AREA',2*fan_axial_stop_width*fan_axial_stop_height,'TORSO_ELECTRONICS_CAVITIES',0,'REAR_BUTTON_OPENING',0,'BOTTOM_USB_C_OPENING',1,'EXTERNAL_INTERFACE_PATCHES',0)
shell.wrapped=service_shell.wrapped
publish('rear_cover',contact_mount*rear_cover,'Rear cover')
publish('fan_axial_stops',contact_mount*axial_stops,'Fan axial stops')