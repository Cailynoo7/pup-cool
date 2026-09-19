# Lower-back removable electronics cover with the complete original tail.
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
lower_cover_latch_x=param('lower_cover_latch_x',8.0)
lower_cover_latch_width=param('lower_cover_latch_width',5.0)
lower_cover_latch_arm_length=param('lower_cover_latch_arm_length',8.0)
lower_cover_latch_arm_thickness=param('lower_cover_latch_arm_thickness',0.9)
lower_cover_latch_undercut=param('lower_cover_latch_undercut',0.45)
lower_cover_latch_clearance=param('lower_cover_latch_clearance',0.25)
button_cartridge_window_width=param('button_cartridge_window_width',9.0)
button_cartridge_window_height=param('button_cartridge_window_height',9.0)
button_cartridge_corner_radius=param('button_cartridge_corner_radius',1.5)
button_cartridge_x=param('button_cartridge_x',0.0)
button_cartridge_z=param('button_cartridge_z',-4.5)
button_cartridge_recess_width=param('button_cartridge_recess_width',11.8)
button_cartridge_recess_height=param('button_cartridge_recess_height',11.8)
button_cartridge_recess_radius=param('button_cartridge_recess_radius',2.2)
button_cartridge_recess_floor_y=param('button_cartridge_recess_floor_y',28.0)
button_cartridge_recess_outer_y=param('button_cartridge_recess_outer_y',30.0)
button_cartridge_aperture_diameter=param('button_cartridge_aperture_diameter',8.4)
usb_extraction_clearance=param('usb_extraction_clearance',0.2)
usb_extraction_travel=param('usb_extraction_travel',24.0)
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
# The perimeter gap crossed the fused tail root and visually removed a slice.
# Assign the complete original tail to the removable cover and remove that same volume from the fixed shell.
lower_back_cover=lower_back_cover+tail
lower_service_shell=lower_service_shell-tail
assert lower_back_cover and lower_back_cover.is_valid and len(lower_back_cover.solids())==1
assert lower_service_shell.is_valid and len(lower_service_shell.solids())==1
lower_inner_y=LOWER_REAR_TOOL_Y-lower_cover_capture_depth
lower_top_z=lower_cover_center_z+lower_cover_height/2-0.1
for x in (-lower_cover_tongue_spacing/2,lower_cover_tongue_spacing/2):
 tongue=Pos(x,lower_inner_y+lower_cover_tongue_depth/2,lower_top_z)*Box(lower_cover_tongue_width,lower_cover_tongue_depth,lower_cover_tongue_height)
 pocket=Pos(x,lower_inner_y+lower_cover_tongue_depth/2,lower_top_z)*Box(lower_cover_tongue_width+0.5,lower_cover_tongue_depth+0.5,lower_cover_tongue_height+0.5)
 lower_back_cover=lower_back_cover+tongue
 lower_service_shell=lower_service_shell-pocket
lower_bottom_z=lower_cover_center_z-lower_cover_height/2+1.8
latch_root=Pos(lower_cover_latch_x,lower_inner_y+0.5,lower_bottom_z+6.8)*Box(lower_cover_latch_width,1.2,1.4)
latch_arm=Pos(lower_cover_latch_x,lower_inner_y-0.15,lower_bottom_z+3.4)*Box(lower_cover_latch_width,lower_cover_latch_arm_thickness,lower_cover_latch_arm_length)
latch_hook=Pos(lower_cover_latch_x,lower_inner_y-0.80,lower_bottom_z)*Box(lower_cover_latch_width,lower_cover_latch_undercut,1.2)
lower_back_cover=lower_back_cover+latch_root+latch_arm+latch_hook
lower_latch_pocket=Pos(lower_cover_latch_x,lower_inner_y-0.80,lower_bottom_z)*Box(lower_cover_latch_width+2*lower_cover_latch_clearance,lower_cover_latch_undercut+2*lower_cover_latch_clearance,1.2+2*lower_cover_latch_clearance)
lower_service_shell=lower_service_shell-lower_latch_pocket
assert lower_cover_latch_arm_length/lower_cover_latch_arm_thickness>=6
assert lower_cover_latch_x+lower_cover_latch_width/2<lower_cover_width/2
battery_loading_void=battery_frame*Box(BATTERY_T+0.6,BATTERY_W+0.6,BATTERY_L+0.6)
pcb_loading_void=pcb_frame*Box(PCB_STOCK+0.4,PCB_W+0.6,PCB_L+0.6)
cover_loading_relief=battery_loading_void+pcb_loading_void
cover_relief_removed=volume_of(lower_back_cover.intersect(cover_loading_relief))
lower_back_cover=lower_back_cover-cover_loading_relief
lower_service_shell=lower_service_shell-cover_loading_relief
# TYPE-C-31-M-12 extraction corridor: purchased envelope swept along PCB local +Y.
USB_BODY_X=9.0; USB_BODY_Y=3.2; USB_BODY_Z=7.35
USB_CENTER_X=0.0; USB_CENTER_Y=20.2; USB_CENTER_Z=-30.725
usb_extraction_void=Pos(USB_CENTER_X,USB_CENTER_Y+usb_extraction_travel/2,USB_CENTER_Z)*rounded(USB_BODY_X+2*usb_extraction_clearance,USB_BODY_Y+usb_extraction_travel+2*usb_extraction_clearance,USB_BODY_Z+2*usb_extraction_clearance,0.8)
usb_sweep_removed=volume_of(lower_service_shell.intersect(usb_extraction_void))
lower_service_shell=lower_service_shell-usb_extraction_void
# Cover-mounted L saddle: rear pad controls plug torque and the cap carries insertion load.
# It occupies only the connector right half to preserve the 0.63 mm battery keepout on the left.
usb_right_edge=USB_CENTER_X+USB_BODY_X/2
usb_retainer_x=usb_right_edge-usb_retainer_clearance-usb_retainer_width/2
usb_rear_y=USB_CENTER_Y+USB_BODY_Y/2
usb_rear_z=USB_CENTER_Z+USB_BODY_Z/2
usb_back_inner_y=usb_rear_y+usb_retainer_clearance
usb_back_pad=Pos(usb_retainer_x,usb_back_inner_y+usb_retainer_back_depth/2,USB_CENTER_Z)*Box(usb_retainer_width,usb_retainer_back_depth,USB_BODY_Z-0.6)
usb_stop_inner_z=usb_rear_z+usb_retainer_clearance
usb_axial_stop=Pos(usb_retainer_x,usb_back_inner_y+usb_retainer_back_depth/2-usb_retainer_stop_depth/2,usb_stop_inner_z+usb_retainer_wall/2)*Box(usb_retainer_width,usb_retainer_stop_depth,usb_retainer_wall)
usb_retainer=usb_back_pad+usb_axial_stop
usb_proxy=Pos(USB_CENTER_X,USB_CENTER_Y,USB_CENTER_Z)*rounded(USB_BODY_X,USB_BODY_Y,USB_BODY_Z,0.55)
assert volume_of(usb_retainer.intersect(usb_proxy))<0.001
assert volume_of(usb_retainer.intersect(battery_part))<0.001
assert volume_of(usb_retainer.intersect(pcb_part))<0.001
lower_back_cover=lower_back_cover+usb_retainer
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
assert usb_path_max<0.001,('USB extraction path blocked',usb_path_hits)
print('FLUSH_BUTTON_SEAT','X',button_cartridge_x,'APERTURE',button_cartridge_aperture_diameter,'INTERNAL_RECESS',button_cartridge_recess_width,button_cartridge_recess_height,'FLOOR_Y',button_cartridge_recess_floor_y,'OUTER_Y',button_cartridge_recess_outer_y)
print('LOWER_BACK_LATCH','X',lower_cover_latch_x,'WIDTH',lower_cover_latch_width)
print('USB_C_RETAINER','X',usb_retainer_x,'WIDTH',usb_retainer_width,'CLEARANCE',usb_retainer_clearance,'WALL',usb_retainer_wall,'BACK_DEPTH',usb_retainer_back_depth,'STOP_DEPTH',usb_retainer_stop_depth)
print('LOWER_BACK_PATH','BATTERY',battery_path_hits,'PCB',pcb_path_hits,'USB',usb_path_hits,'USB_SWEEP_REMOVED_MM3',usb_sweep_removed,'COVER_RELIEF_MM3',cover_relief_removed)
retained_shell=lower_service_shell
service_shell.wrapped=lower_service_shell.wrapped
shell.wrapped=lower_service_shell.wrapped
publish('lower_back_cover',contact_mount*lower_back_cover,'Lower back cover with flush button and USB-C retainer')