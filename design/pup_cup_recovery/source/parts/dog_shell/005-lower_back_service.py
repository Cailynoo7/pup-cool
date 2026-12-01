# Lower-back cover separates around a stationary tail island; outer tail geometry is unchanged.
lower_cover_width=param('lower_cover_width',25.5)
lower_cover_height=param('lower_cover_height',40)
lower_cover_center_z=param('lower_cover_center_z',-9.5)
lower_cover_corner_radius=param('lower_cover_corner_radius',3.5)
lower_cover_perimeter_gap=param('lower_cover_perimeter_gap',0.25)
lower_cover_capture_depth=param('lower_cover_capture_depth',28)
lower_cover_cut_depth=param('lower_cover_cut_depth',38)
lower_cover_tongue_width=param('lower_cover_tongue_width',5)
lower_cover_tongue_depth=param('lower_cover_tongue_depth',3)
lower_cover_tongue_height=param('lower_cover_tongue_height',1.2)
lower_cover_tongue_spacing=param('lower_cover_tongue_spacing',13)
lower_cover_latch_x=param('lower_cover_latch_x',8)
lower_cover_latch_width=param('lower_cover_latch_width',5)
button_cartridge_window_width=param('button_cartridge_window_width',9)
button_cartridge_window_height=param('button_cartridge_window_height',9)
button_cartridge_corner_radius=param('button_cartridge_corner_radius',1.5)
button_cartridge_x=param('button_cartridge_x',0)
button_cartridge_z=param('button_cartridge_z',-4.5)
button_cartridge_recess_width=param('button_cartridge_recess_width',11.8)
button_cartridge_recess_height=param('button_cartridge_recess_height',11.8)
button_cartridge_recess_radius=param('button_cartridge_recess_radius',2.2)
button_cartridge_recess_floor_y=param('button_cartridge_recess_floor_y',24)
button_cartridge_recess_outer_y=param('button_cartridge_recess_outer_y',31.5)
button_cartridge_aperture_diameter=param('button_cartridge_aperture_diameter',9)
usb_extraction_clearance=param('usb_extraction_clearance',0.2)
usb_extraction_travel=param('usb_extraction_travel',24)
usb_retainer_clearance=param('usb_retainer_clearance',0.2)
usb_retainer_wall=param('usb_retainer_wall',1.2)
usb_retainer_width=param('usb_retainer_width',3.8)
usb_retainer_back_depth=param('usb_retainer_back_depth',1.6)
usb_retainer_stop_depth=param('usb_retainer_stop_depth',3.8)
LOWER_REAR_TOOL_Y=50.0
lower_plane=Plane(origin=(0,LOWER_REAR_TOOL_Y,lower_cover_center_z),x_dir=(1,0,0),z_dir=(0,-1,0))
lower_cover_profile=RectangleRounded(lower_cover_width,lower_cover_height,lower_cover_corner_radius)
lower_open_profile=RectangleRounded(lower_cover_width+2*lower_cover_perimeter_gap,lower_cover_height+2*lower_cover_perimeter_gap,lower_cover_corner_radius+lower_cover_perimeter_gap)
lower_cover_capture=extrude(lower_plane*lower_cover_profile,amount=lower_cover_capture_depth)
lower_opening_tool=extrude(lower_plane*lower_open_profile,amount=lower_cover_cut_depth)
lower_back_cover=retained_shell.intersect(lower_cover_capture)
lower_service_shell=retained_shell-lower_opening_tool
# The tail and the projected stationary root island remain on the fixed shell.
# A conservative XZ projection makes the cover channel open along its +Y exit.
tail_seam_clearance=param('tail_seam_clearance',0.30)
tail_projection_chord=0.01
projection_vertices,_=tail.tessellate(tail_projection_chord)
USB_BODY_X=9.0; USB_BODY_Y=3.2; USB_BODY_Z=7.35
USB_CENTER_X=0.0; USB_CENTER_Y=20.2; USB_CENTER_Z=-30.725
saddle_proj_xmax=USB_CENTER_X+USB_BODY_X/2-usb_retainer_clearance
saddle_proj_xmin=saddle_proj_xmax-usb_retainer_width
saddle_proj_zmin=USB_CENTER_Z-(USB_BODY_Z-0.6)/2
saddle_proj_zmax=USB_CENTER_Z+USB_BODY_Z/2+usb_retainer_clearance+usb_retainer_wall
projection_points=sorted(set([(round(v.X,6),round(v.Z,6)) for v in projection_vertices]+[(x,z) for x in (saddle_proj_xmin,saddle_proj_xmax) for z in (saddle_proj_zmin,saddle_proj_zmax)]))
def projection_cross(o,a,b):
 return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
projection_lower=[]
for point in projection_points:
 while len(projection_lower)>=2 and projection_cross(projection_lower[-2],projection_lower[-1],point)<=0: projection_lower.pop()
 projection_lower.append(point)
projection_upper=[]
for point in reversed(projection_points):
 while len(projection_upper)>=2 and projection_cross(projection_upper[-2],projection_upper[-1],point)<=0: projection_upper.pop()
 projection_upper.append(point)
tail_projection_outline=projection_lower[:-1]+projection_upper[:-1]
tail_projection_profile=Polygon(*tail_projection_outline,align=None)
# A 0.02 mm projection allowance bounds the negative tool, never the tail solid.
tail_island_profile=offset(tail_projection_profile,amount=2*tail_projection_chord)
tail_channel_profile=offset(tail_projection_profile,amount=tail_seam_clearance+2*tail_projection_chord)
tail_partition_plane=Plane(origin=(0,LOWER_REAR_TOOL_Y,0),x_dir=(1,0,0),z_dir=(0,-1,0))
tail_island_tool=extrude(tail_partition_plane*tail_island_profile,amount=lower_cover_cut_depth)
tail_channel_tool=extrude(tail_partition_plane*tail_channel_profile,amount=lower_cover_cut_depth)
tail_fixed_island=retained_shell.intersect(tail_island_tool)
lower_back_cover=lower_back_cover-tail_channel_tool
lower_service_shell=lower_service_shell+tail_fixed_island+tail
assert volume_of(tail-lower_service_shell)<0.001, 'complete original tail must remain on fixed shell'
assert volume_of(lower_back_cover.intersect(tail))<0.001
print('FIXED_TAIL','SEAM_CLEARANCE',tail_seam_clearance,'PROJECTION_CHORD',tail_projection_chord,'ISLAND_MM3',volume_of(tail_fixed_island))
assert lower_back_cover and lower_back_cover.is_valid and len(lower_back_cover.solids())==1
assert lower_service_shell.is_valid and len(lower_service_shell.solids())==1
lower_inner_y=LOWER_REAR_TOOL_Y-lower_cover_capture_depth
# Upper tabs guide the cover; they no longer catch the closed header on withdrawal.
lower_tongue_recess=param('lower_tongue_recess',0.4)
lower_top_z=lower_cover_center_z+lower_cover_height/2-0.1-lower_tongue_recess
for x in (-lower_cover_tongue_spacing/2,lower_cover_tongue_spacing/2):
 tongue=Pos(x,lower_inner_y+lower_cover_tongue_depth/2,lower_top_z)*Box(lower_cover_tongue_width,lower_cover_tongue_depth,lower_cover_tongue_height)
 pocket=Pos(x,lower_inner_y+lower_cover_tongue_depth/2,lower_top_z)*Box(lower_cover_tongue_width+0.5,lower_cover_tongue_depth+0.5,lower_cover_tongue_height+0.5)
 lower_back_cover=lower_back_cover+tongue
 lower_service_shell=lower_service_shell-pocket
lower_bottom_z=lower_cover_center_z-lower_cover_height/2+1.8
# Side-flexing internal detent: root fixed, tip moves toward -X on both ramps.
# Freeform replacement of the legacy non-engaging hook; no exterior access hole.
lower_detent_beam_t=param('lower_detent_beam_t',1.0)
lower_detent_beam_l=param('lower_detent_beam_l',10.0)
lower_detent_beam_w=param('lower_detent_beam_w',5.0)
lower_detent_projection=param('lower_detent_projection',0.5)
lower_detent_release=param('lower_detent_release',0.5)
lower_detent_gap=param('lower_detent_gap',0.2)
lower_keeper_y_gap=param('lower_keeper_y_gap',0.1)
lower_keeper_depth=param('lower_keeper_depth',1.5)
lower_keeper_anchor_x=param('lower_keeper_anchor_x',14.2)
detent_x=lower_cover_latch_x
detent_y=lower_inner_y
detent_bottom=lower_bottom_z-0.6
detent_top=detent_bottom+lower_detent_beam_l
beam_front=detent_y-lower_detent_beam_w/2
beam_back=detent_y+lower_detent_beam_w/2
beam_right=detent_x+lower_detent_beam_t/2
keeper_start=beam_right+lower_detent_gap
keeper_front=beam_back+lower_keeper_y_gap
# A blind slot leaves the full outer skin intact while allowing free tip travel.
slot_left=detent_x-lower_detent_beam_t/2-lower_detent_release-lower_detent_gap
slot_right=beam_right+lower_detent_gap
flex_slot=Pos((slot_left+slot_right)/2,detent_y,(detent_bottom-0.3+detent_top)/2)*Box(slot_right-slot_left,lower_detent_beam_w+0.6,lower_detent_beam_l+0.3)
keeper=Pos((keeper_start+lower_keeper_anchor_x)/2,keeper_front+lower_keeper_depth/2,lower_bottom_z)*Box(lower_keeper_anchor_x-keeper_start,lower_keeper_depth,1.2)
keeper_channel_front=lower_inner_y-0.3
keeper_channel_back=keeper_front+lower_keeper_depth+0.2
keeper_clearance=Pos((keeper_start+lower_keeper_anchor_x)/2,(keeper_channel_front+keeper_channel_back)/2,lower_bottom_z)*Box(lower_keeper_anchor_x-keeper_start+0.4,keeper_channel_back-keeper_channel_front,1.6)
# These cut/add operations must stay behind the unchanged exterior by >=2mm.
slot_guard=Pos((slot_left+slot_right)/2,detent_y,(detent_bottom-0.3+detent_top)/2)*Box(slot_right-slot_left+4,lower_detent_beam_w+4.6,lower_detent_beam_l+4.3)
keeper_guard=Pos((keeper_start+lower_keeper_anchor_x)/2,(keeper_channel_front+keeper_channel_back)/2,lower_bottom_z)*Box(lower_keeper_anchor_x-keeper_start+4.4,keeper_channel_back-keeper_channel_front+4,5.6)
assert volume_of(slot_guard-body)<0.001, 'detent slot requires at least 2mm outer skin'
assert volume_of(keeper_guard-body)<0.001, 'keeper pocket requires at least 2mm outer skin'
lower_back_cover=lower_back_cover-flex_slot-keeper_clearance
latch_root=Pos(detent_x,detent_y+0.5,detent_top+0.4)*Box(lower_detent_beam_t+0.4,lower_detent_beam_w,1.4)
latch_arm=Pos(detent_x,detent_y,(detent_bottom+detent_top)/2)*Box(lower_detent_beam_t,lower_detent_beam_w,lower_detent_beam_l)
# 45-degree lead-in and withdrawal ramps provide serviceable elastic release.
hook_profile=Polygon((beam_right-0.05,beam_front),(beam_right,beam_front),(beam_right+lower_detent_projection,beam_front+lower_detent_projection),(beam_right+lower_detent_projection,beam_back-lower_detent_projection),(beam_right,beam_back),(beam_right-0.05,beam_back),align=None)
latch_hook=Pos(0,0,detent_bottom)*extrude(hook_profile,amount=1.2)
lower_back_cover=lower_back_cover+latch_root+latch_arm+latch_hook
lower_service_shell=lower_service_shell+keeper
assert lower_detent_beam_l/lower_detent_beam_t>=6
assert lower_detent_release<=lower_detent_beam_t*0.5
assert lower_detent_projection>lower_detent_gap
print('LOWER_DETENT','ENGAGEMENT_X',lower_detent_projection-lower_detent_gap,'MAX_RELEASE_X',lower_detent_release,'BEAM_STRAIN_SCREEN',1.5*lower_detent_beam_t*lower_detent_release/lower_detent_beam_l**2)
battery_loading_void=battery_frame*Box(BATTERY_T+0.6,BATTERY_W+0.6,BATTERY_L+0.6)
pcb_loading_void=pcb_frame*Box(PCB_STOCK+0.4,PCB_W+0.6,PCB_L+0.6)
cover_loading_relief=battery_loading_void+pcb_loading_void+j2_cover_relief
cover_relief_removed=volume_of(lower_back_cover.intersect(cover_loading_relief))
lower_back_cover=lower_back_cover-cover_loading_relief
lower_service_shell=lower_service_shell-cover_loading_relief
# TYPE-C-31-M-12 extraction corridor: purchased envelope swept along PCB local +Y.
USB_BODY_X=9.0; USB_BODY_Y=3.2; USB_BODY_Z=7.35
USB_CENTER_X=0.0; USB_CENTER_Y=20.2; USB_CENTER_Z=-30.725
usb_extraction_void=Pos(USB_CENTER_X,USB_CENTER_Y+usb_extraction_travel/2,USB_CENTER_Z)*rounded(USB_BODY_X+2*usb_extraction_clearance,USB_BODY_Y+usb_extraction_travel+2*usb_extraction_clearance,USB_BODY_Z+2*usb_extraction_clearance,0.8)
# USB reference and its saddle remain fixed during cover service.
# Do not cut the obsolete moving-USB corridor through the fixed tail island.
usb_sweep_removed=0.0
# Fixed-shell L saddle: rear pad controls plug torque and the cap carries insertion load.
# It occupies only the connector right half to preserve the 0.63 mm battery keepout on the left.
usb_right_edge=USB_CENTER_X+USB_BODY_X/2
usb_retainer_x=usb_right_edge-usb_retainer_clearance-usb_retainer_width/2
usb_rear_y=USB_CENTER_Y+USB_BODY_Y/2
usb_rear_z=USB_CENTER_Z+USB_BODY_Z/2
usb_back_inner_y=usb_rear_y+usb_retainer_clearance
usb_back_pad=Pos(usb_retainer_x,usb_back_inner_y+usb_retainer_back_depth/2,USB_CENTER_Z)*Box(usb_retainer_width,usb_retainer_back_depth,USB_BODY_Z-0.6)
usb_stop_inner_z=usb_rear_z+usb_retainer_clearance
usb_axial_stop=Pos(usb_retainer_x,usb_back_inner_y+usb_retainer_back_depth/2-usb_retainer_stop_depth/2,usb_stop_inner_z+usb_retainer_wall/2)*Box(usb_retainer_width,usb_retainer_stop_depth,usb_retainer_wall)
usb_saddle_bridge_height=param('usb_saddle_bridge_height',2.2)
usb_saddle_bridge=Pos(usb_retainer_x,usb_back_inner_y+usb_retainer_back_depth/2,usb_stop_inner_z)*Box(usb_retainer_width,usb_retainer_back_depth,usb_saddle_bridge_height)
usb_retainer=usb_back_pad.fuse(usb_axial_stop,usb_saddle_bridge)
assert len(usb_retainer.solids())==1
usb_proxy=Pos(USB_CENTER_X,USB_CENTER_Y,USB_CENTER_Z)*rounded(USB_BODY_X,USB_BODY_Y,USB_BODY_Z,0.55)
assert volume_of(usb_retainer.intersect(usb_proxy))<0.001
assert volume_of(usb_retainer.intersect(battery_part))<0.001
assert volume_of(usb_retainer.intersect(pcb_part))<0.001
usb_retainer_anchor_overlap=volume_of(lower_service_shell.intersect(usb_retainer))
assert usb_retainer_anchor_overlap>0.01, 'fixed USB saddle must have a real attachment'
lower_service_shell=lower_service_shell.fuse(usb_retainer)
if isinstance(lower_service_shell,ShapeList):
 print('USB_FIXED_FUSE_SOLIDS',len(lower_service_shell),[s.volume for s in lower_service_shell])
 lower_service_shell=Compound(list(lower_service_shell))
print('FIXED_USB_SADDLE','ANCHOR_OVERLAP_MM3',usb_retainer_anchor_overlap)
assert lower_back_cover.is_valid and len(lower_back_cover.solids())==1
# The rectangular cartridge pocket stops behind the outer skin; only the circular button aperture reaches the exterior.
seat_plane=Plane(origin=(button_cartridge_x,button_cartridge_recess_outer_y,button_cartridge_z),x_dir=(1,0,0),z_dir=(0,-1,0))
seat_profile=RectangleRounded(button_cartridge_recess_width,button_cartridge_recess_height,button_cartridge_recess_radius)
seat_cut=extrude(seat_plane*seat_profile,amount=button_cartridge_recess_outer_y-button_cartridge_recess_floor_y)
window_plane=Plane(origin=(button_cartridge_x,52.0,button_cartridge_z),x_dir=(1,0,0),z_dir=(0,-1,0))
window_profile=Circle(button_cartridge_aperture_diameter/2)
window_cut=extrude(window_plane*window_profile,amount=52.0-button_cartridge_recess_outer_y+0.3)
lower_back_cover=lower_back_cover-seat_cut-window_cut
assert lower_back_cover.is_valid and len(lower_back_cover.solids())==1
assert lower_service_shell.is_valid and len(lower_service_shell.solids())==1
def straight_path_max_hit(part):
 hits=[]
 for dy in (0,4,8,12,16,20,24,28,32):
  hits.append(volume_of((Pos(0,dy,0)*part).intersect(lower_service_shell)))
 return max(hits),hits
battery_path_max,battery_path_hits=straight_path_max_hit(battery_part)
pcb_path_max,pcb_path_hits=straight_path_max_hit(pcb_part)
usb_path_max,usb_path_hits=straight_path_max_hit(usb_proxy)
assert volume_of(lower_service_shell.intersect(usb_proxy))<0.001, 'fixed USB reference must remain clear'
print('FLUSH_BUTTON_SEAT','X',button_cartridge_x,'APERTURE',button_cartridge_aperture_diameter,'INTERNAL_RECESS',button_cartridge_recess_width,button_cartridge_recess_height,'FLOOR_Y',button_cartridge_recess_floor_y,'OUTER_Y',button_cartridge_recess_outer_y)
print('LOWER_BACK_LATCH','X',lower_cover_latch_x,'WIDTH',lower_cover_latch_width)
print('USB_C_RETAINER','X',usb_retainer_x,'WIDTH',usb_retainer_width,'CLEARANCE',usb_retainer_clearance,'WALL',usb_retainer_wall,'BACK_DEPTH',usb_retainer_back_depth,'STOP_DEPTH',usb_retainer_stop_depth)
print('LOWER_BACK_PATH','BATTERY',battery_path_hits,'PCB',pcb_path_hits,'USB',usb_path_hits,'USB_SWEEP_REMOVED_MM3',usb_sweep_removed,'COVER_RELIEF_MM3',cover_relief_removed)
retained_shell=lower_service_shell
service_shell.wrapped=lower_service_shell.wrapped
shell.wrapped=lower_service_shell.wrapped
lower_cover_product=contact_mount*lower_back_cover
lower_cover_product.color=dog_finish_color
publish('lower_back_cover',lower_cover_product,'Tail-clear lower back cover')