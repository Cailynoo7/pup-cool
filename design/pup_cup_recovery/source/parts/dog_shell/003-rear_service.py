# Rear maintenance opening and removable cover. The cover is extracted from
# the original head surface so the eight intake capsules and Q-style contour
# remain exactly where they were.
rear_cover_width=param('rear_cover_width',29)
rear_cover_height=param('rear_cover_height',31)
rear_cover_corner_radius=param('rear_cover_corner_radius',6.25)
rear_cover_perimeter_gap=param('rear_cover_perimeter_gap',0.25)
rear_cover_cut_depth=param('rear_cover_cut_depth',22)
rear_cover_capture_depth=param('rear_cover_capture_depth',20.5)
rear_cover_center_z=param('rear_cover_center_z',29)
rear_cover_top_tongue_width=param('rear_cover_top_tongue_width',5)
rear_cover_top_tongue_depth=param('rear_cover_top_tongue_depth',3)
rear_cover_top_tongue_height=param('rear_cover_top_tongue_height',1.2)
rear_cover_top_tongue_spacing=param('rear_cover_top_tongue_spacing',14)
rear_cover_latch_width=param('rear_cover_latch_width',5)
rear_cover_latch_arm_length=param('rear_cover_latch_arm_length',8)
rear_cover_latch_arm_thickness=param('rear_cover_latch_arm_thickness',0.9)
rear_cover_latch_undercut=param('rear_cover_latch_undercut',0.45)
rear_cover_latch_clearance=param('rear_cover_latch_clearance',0.25)
fan_axial_stop_width=param('fan_axial_stop_width',3.5)
fan_axial_stop_height=param('fan_axial_stop_height',4)
fan_axial_stop_depth=param('fan_axial_stop_depth',4.35)
fan_axial_stop_installed_gap=param('fan_axial_stop_installed_gap',0.05)
fan_axial_stop_x=param('fan_axial_stop_x',6)
fan_axial_stop_z=param('fan_axial_stop_z',-5)
# Adjustable cavity layout; purchased component envelopes remain fixed constants.
electronics_cavity_clearance=param('electronics_cavity_clearance',0.5)
# Use the restored battery's single layout authority so cavity and pack cannot drift apart.
original_battery_layout=part('battery_pack')
electronics_cavity_battery_x=original_battery_layout.battery_pack_center_x
electronics_cavity_battery_y=original_battery_layout.battery_pack_center_y
electronics_cavity_battery_z=original_battery_layout.battery_pack_center_z
electronics_cavity_battery_pitch=original_battery_layout.battery_pack_pitch_deg
electronics_cavity_pcb_x=param('electronics_cavity_pcb_x',2.65)
electronics_cavity_pcb_y=param('electronics_cavity_pcb_y',18)
electronics_cavity_pcb_z=param('electronics_cavity_pcb_z',-7.5)
electronics_service_throat_width=param('electronics_service_throat_width',22)
electronics_service_throat_depth=param('electronics_service_throat_depth',8)
electronics_service_throat_height=param('electronics_service_throat_height',32)
usb_service_channel_width=param('usb_service_channel_width',12)
usb_service_channel_depth=param('usb_service_channel_depth',8)
usb_service_channel_height=param('usb_service_channel_height',18)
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
# Component-specific internal cavities. Battery and PCB cutting tools must stay
# fully contained by the existing exterior shell. Only the service throat and
# USB channel may meet their already-authorized openings.
BATTERY_T=7.8; BATTERY_W=17.0; BATTERY_L=36.0
PCB_T=5.5; PCB_W=16.0; PCB_L=36.0
MIN_OUTER_WALL_MM=2.0 # FDM electronics enclosure requirement.
# Native draft STEP J2 body bounds, rigidly mapped into dog-local frame.
# Source: pup-control-fit-2026-11-30.step, SHA ae24b275...3dff3f.
lower_cover_j2_clearance=param('lower_cover_j2_clearance',0.3)
J2_REVIEW_CENTER=(6.2855,21.1599996,4.4999873)
J2_REVIEW_SIZE=(5.5010002,8.6000002,7.9)
j2_cover_relief=Pos(*J2_REVIEW_CENTER)*rounded(*(d+2*lower_cover_j2_clearance for d in J2_REVIEW_SIZE),0.2)
j2_outer_guard=Pos(*J2_REVIEW_CENTER)*rounded(*(d+2*(lower_cover_j2_clearance+MIN_OUTER_WALL_MM) for d in J2_REVIEW_SIZE),0.2)
battery_void=Pos(electronics_cavity_battery_x,electronics_cavity_battery_y,electronics_cavity_battery_z)*Rot(X=electronics_cavity_battery_pitch)*rounded(BATTERY_T+2*electronics_cavity_clearance,BATTERY_W+2*electronics_cavity_clearance,BATTERY_L+2*electronics_cavity_clearance,2.0)
pcb_void=Pos(electronics_cavity_pcb_x,electronics_cavity_pcb_y,electronics_cavity_pcb_z)*rounded(PCB_T+2*electronics_cavity_clearance,PCB_W+2*electronics_cavity_clearance,PCB_L+2*electronics_cavity_clearance,1.5)
battery_wall_guard=Pos(electronics_cavity_battery_x,electronics_cavity_battery_y,electronics_cavity_battery_z)*Rot(X=electronics_cavity_battery_pitch)*rounded(BATTERY_T+2*electronics_cavity_clearance+2*MIN_OUTER_WALL_MM,BATTERY_W+2*electronics_cavity_clearance+2*MIN_OUTER_WALL_MM,BATTERY_L+2*electronics_cavity_clearance+2*MIN_OUTER_WALL_MM,2.0)
pcb_wall_guard=Pos(electronics_cavity_pcb_x,electronics_cavity_pcb_y,electronics_cavity_pcb_z)*rounded(PCB_T+2*electronics_cavity_clearance+2*MIN_OUTER_WALL_MM,PCB_W+2*electronics_cavity_clearance+2*MIN_OUTER_WALL_MM,PCB_L+2*electronics_cavity_clearance+2*MIN_OUTER_WALL_MM,1.5)
usb_void=Pos(0.0,20.2,-31.5)*rounded(15.2,6.0,11.2,1.2)
service_throat=Pos(0,20.0,-2.0)*rounded(electronics_service_throat_width,electronics_service_throat_depth,electronics_service_throat_height,2.0)
usb_channel=Pos(0,17.0,-24.0)*rounded(usb_service_channel_width,usb_service_channel_depth,usb_service_channel_height,1.5)
def volume_of(shape):
 return sum(s.volume for s in shape.solids()) if shape else 0
battery_outside=volume_of(battery_void-shell)
pcb_outside=volume_of(pcb_void-shell)
battery_guard_outside=volume_of(battery_wall_guard-shell)
pcb_guard_outside=volume_of(pcb_wall_guard-shell)
cavity_overlap=volume_of(battery_void.intersect(pcb_void))
battery_service_link=volume_of(battery_void.intersect(service_throat))
pcb_service_link=volume_of(pcb_void.intersect(service_throat))
usb_cavity_link=volume_of(usb_void.intersect(usb_channel))
assert battery_outside<0.001,('battery cavity breaches exterior',battery_outside)
assert pcb_outside<0.001,('pcb cavity breaches exterior',pcb_outside)
assert battery_guard_outside<0.001,('battery outer wall below 2mm',battery_guard_outside)
assert pcb_guard_outside<0.001,('pcb outer wall below 2mm',pcb_guard_outside)
j2_guard_outside=volume_of(j2_outer_guard-shell)
assert j2_guard_outside<0.001,('J2 relief outer wall below 2mm',j2_guard_outside)
print('J2_COVER_RELIEF','CLEARANCE',lower_cover_j2_clearance,'OUTER_WALL_GUARD',MIN_OUTER_WALL_MM,'GUARD_OUTSIDE_MM3',j2_guard_outside)
assert cavity_overlap<0.001,('battery and pcb cavities overlap',cavity_overlap)
assert battery_service_link>1 and pcb_service_link>1
assert usb_cavity_link>1
electronics_void=battery_void+pcb_void+usb_void+service_throat+usb_channel
void_in_shell=service_shell.intersect(electronics_void)
removed_electronics_volume=volume_of(void_in_shell)
assert removed_electronics_volume>7000
service_shell=service_shell-electronics_void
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
print('REAR_COVER','OPENING',rear_cover_width+2*rear_cover_perimeter_gap,rear_cover_height+2*rear_cover_perimeter_gap,'COVER',rear_cover_width,rear_cover_height,'GAP',rear_cover_perimeter_gap,'LATCH_RATIO',rear_cover_latch_arm_length/rear_cover_latch_arm_thickness,'UNDERCUT',rear_cover_latch_undercut,'AXIAL_STOP_AREA',2*fan_axial_stop_width*fan_axial_stop_height)
print('ELECTRONICS_CAVITY','REMOVED_MM3',round(removed_electronics_volume,2),'CLEARANCE',electronics_cavity_clearance,'BATTERY_OUTSIDE_MM3',battery_outside,'PCB_OUTSIDE_MM3',pcb_outside,'BATTERY_2MM_GUARD_OUTSIDE',battery_guard_outside,'PCB_2MM_GUARD_OUTSIDE',pcb_guard_outside,'CAVITY_OVERLAP',cavity_overlap,'BATTERY_SERVICE_LINK',battery_service_link,'PCB_SERVICE_LINK',pcb_service_link,'USB_LINK',usb_cavity_link)
shell.wrapped=service_shell.wrapped
rear_cover_product=contact_mount*rear_cover
rear_cover_product.color=dog_finish_color
publish('rear_cover',rear_cover_product,'Rear cover')
publish('fan_axial_stops',contact_mount*axial_stops,'Fan axial stops')