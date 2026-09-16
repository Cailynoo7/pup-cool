# Lower-back removable electronics cover. The original curved back surface and
# tail are captured as one removable part; no face or chest seam is introduced.
lower_cover_width=param('lower_cover_width',27.0)
lower_cover_height=param('lower_cover_height',42.0)
lower_cover_center_z=param('lower_cover_center_z',-7.5)
lower_cover_corner_radius=param('lower_cover_corner_radius',6.0)
lower_cover_perimeter_gap=param('lower_cover_perimeter_gap',0.25)
lower_cover_capture_depth=param('lower_cover_capture_depth',28.0)
lower_cover_cut_depth=param('lower_cover_cut_depth',36.0)
lower_cover_tongue_width=param('lower_cover_tongue_width',5.0)
lower_cover_tongue_depth=param('lower_cover_tongue_depth',3.0)
lower_cover_tongue_height=param('lower_cover_tongue_height',1.2)
lower_cover_tongue_spacing=param('lower_cover_tongue_spacing',14.0)
lower_cover_latch_width=param('lower_cover_latch_width',5.0)
lower_cover_latch_arm_length=param('lower_cover_latch_arm_length',8.0)
lower_cover_latch_arm_thickness=param('lower_cover_latch_arm_thickness',0.9)
lower_cover_latch_undercut=param('lower_cover_latch_undercut',0.45)
lower_cover_latch_clearance=param('lower_cover_latch_clearance',0.25)
LOWER_REAR_TOOL_Y=50.0
lower_plane=Plane(origin=(0,LOWER_REAR_TOOL_Y,lower_cover_center_z),x_dir=(1,0,0),z_dir=(0,-1,0))
lower_cover_profile=RectangleRounded(lower_cover_width,lower_cover_height,lower_cover_corner_radius)
lower_open_profile=RectangleRounded(lower_cover_width+2*lower_cover_perimeter_gap,lower_cover_height+2*lower_cover_perimeter_gap,lower_cover_corner_radius+lower_cover_perimeter_gap)
lower_cover_capture=extrude(lower_plane*lower_cover_profile,amount=lower_cover_capture_depth)
lower_opening_tool=extrude(lower_plane*lower_open_profile,amount=lower_cover_cut_depth)
lower_back_cover=retained_shell.intersect(lower_cover_capture)
lower_service_shell=retained_shell-lower_opening_tool
assert lower_back_cover and lower_back_cover.is_valid and len(lower_back_cover.solids())==1
assert lower_service_shell.is_valid and len(lower_service_shell.solids())==1
# Two concealed upper tongues locate the curved cover before the lower latch snaps.
lower_inner_y=LOWER_REAR_TOOL_Y-lower_cover_capture_depth
lower_top_z=lower_cover_center_z+lower_cover_height/2-0.1
for x in (-lower_cover_tongue_spacing/2,lower_cover_tongue_spacing/2):
 tongue=Pos(x,lower_inner_y+lower_cover_tongue_depth/2,lower_top_z)*Box(lower_cover_tongue_width,lower_cover_tongue_depth,lower_cover_tongue_height)
 pocket=Pos(x,lower_inner_y+lower_cover_tongue_depth/2,lower_top_z)*Box(lower_cover_tongue_width+0.5,lower_cover_tongue_depth+0.5,lower_cover_tongue_height+0.5)
 lower_back_cover=lower_back_cover+tongue
 lower_service_shell=lower_service_shell-pocket
# Bottom internal cantilever latch; tail provides the external pull handle.
lower_bottom_z=lower_cover_center_z-lower_cover_height/2+1.8
latch_root=Pos(0,lower_inner_y+0.5,lower_bottom_z+6.8)*Box(lower_cover_latch_width,1.2,1.4)
latch_arm=Pos(0,lower_inner_y-0.15,lower_bottom_z+3.4)*Box(lower_cover_latch_width,lower_cover_latch_arm_thickness,lower_cover_latch_arm_length)
latch_hook=Pos(0,lower_inner_y-0.80,lower_bottom_z)*Box(lower_cover_latch_width,lower_cover_latch_undercut,1.2)
lower_back_cover=lower_back_cover+latch_root+latch_arm+latch_hook
lower_latch_pocket=Pos(0,lower_inner_y-0.80,lower_bottom_z)*Box(lower_cover_latch_width+2*lower_cover_latch_clearance,lower_cover_latch_undercut+2*lower_cover_latch_clearance,1.2+2*lower_cover_latch_clearance)
lower_service_shell=lower_service_shell-lower_latch_pocket
assert lower_cover_latch_arm_length/lower_cover_latch_arm_thickness>=6
# Clear the real rectangular component envelopes to the new rear opening. This
# also removes the small corner conflict found by the Build320 section check.
battery_loading_void=battery_frame*Box(BATTERY_T+0.6,BATTERY_W+0.6,BATTERY_L+0.6)
pcb_loading_void=pcb_frame*Box(PCB_STOCK+0.4,PCB_W+0.6,PCB_L+0.6)
lower_service_shell=lower_service_shell-battery_loading_void-pcb_loading_void
assert lower_back_cover.is_valid and len(lower_back_cover.solids())==1
assert lower_service_shell.is_valid and len(lower_service_shell.solids())==1
# Discrete straight rearward insertion/removal test. +Y is rearward.
def straight_path_max_hit(part):
 hits=[]
 for dy in (0,4,8,12,16,20,24,28,32):
  hits.append(volume_of((Pos(0,dy,0)*part).intersect(lower_service_shell)))
 return max(hits),hits
battery_path_max,battery_path_hits=straight_path_max_hit(battery_part)
pcb_path_max,pcb_path_hits=straight_path_max_hit(pcb_part)
print('LOWER_BACK_COVER','OPENING',lower_cover_width+2*lower_cover_perimeter_gap,lower_cover_height+2*lower_cover_perimeter_gap,'COVER',lower_cover_width,lower_cover_height,'GAP',lower_cover_perimeter_gap,'LATCH_RATIO',lower_cover_latch_arm_length/lower_cover_latch_arm_thickness)
print('LOWER_BACK_PATH','BATTERY',battery_path_hits,'PCB',pcb_path_hits)
retained_shell=lower_service_shell
service_shell.wrapped=lower_service_shell.wrapped
shell.wrapped=lower_service_shell.wrapped
publish('lower_back_cover',contact_mount*lower_back_cover,'Lower back cover')