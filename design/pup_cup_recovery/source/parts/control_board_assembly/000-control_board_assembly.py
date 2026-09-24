# Mechanical PCB reference with datasheet-based Panasonic EVQP7A01P and TYPE-C-31-M-12 placement.
control_board_center_x=param('control_board_center_x',2.65)
control_board_center_y=param('control_board_center_y',18)
control_board_center_z=param('control_board_center_z',-7.5)
control_board_button_z=param('control_board_button_z',-4.5)
control_board_switch_face_y=param('control_board_switch_face_y',24.6)
control_board_notch_width=param('control_board_notch_width',6.5)
control_board_notch_inner_y=param('control_board_notch_inner_y',23.9)
control_board_lower_rear_relief_inner_y=param('control_board_lower_rear_relief_inner_y',18.8)
control_board_lower_rear_relief_top_z=param('control_board_lower_rear_relief_top_z',-19)
usb_c_center_x=param('usb_c_center_x',0)
usb_c_center_y=param('usb_c_center_y',20.2)
usb_c_board_edge_gap=param('usb_c_board_edge_gap',1.55)
PCB_THICKNESS=1.6
PCB_WIDTH_Y=16.0
PCB_LENGTH_Z=36.0
SW_BODY_HEIGHT_X=1.35
SW_BODY_DEPTH_Y=2.9
SW_BODY_WIDTH_Z=3.5
SW_OVERALL_DEPTH_Y=3.55
SW_PUSH_PLATE_WIDTH_Z=1.7
SW_PUSH_PLATE_HEIGHT_X=1.1
SW_TRAVEL=0.2
SW_TRAVEL_POCKET_DEPTH=0.25
SW_TRAVEL_POCKET_CLEARANCE=0.1
USB_SHELL_WIDTH_X=9.0
USB_SHELL_HEIGHT_Y=3.2
USB_SHELL_LENGTH_Z=7.35
USB_OPEN_WIDTH_X=7.8
USB_OPEN_HEIGHT_Y=2.2
USB_TONGUE_WIDTH_X=6.2
USB_TONGUE_HEIGHT_Y=0.65
USB_TONGUE_LENGTH_Z=4.8
def local_volume(shape):
 return sum(s.volume for s in shape.solids()) if shape else 0
board_rear_y=control_board_center_y+PCB_WIDTH_Y/2
board_bottom_z=control_board_center_z-PCB_LENGTH_Z/2
board=Pos(control_board_center_x,control_board_center_y,control_board_center_z)*Box(PCB_THICKNESS,PCB_WIDTH_Y,PCB_LENGTH_Z)
notch_depth=board_rear_y-control_board_notch_inner_y
notch=Pos(control_board_center_x,control_board_notch_inner_y+notch_depth/2,control_board_button_z)*Box(PCB_THICKNESS+0.4,notch_depth+0.2,control_board_notch_width)
relief_depth=board_rear_y-control_board_lower_rear_relief_inner_y
relief_height=control_board_lower_rear_relief_top_z-board_bottom_z
lower_rear_relief=Pos(control_board_center_x,control_board_lower_rear_relief_inner_y+relief_depth/2,board_bottom_z+relief_height/2)*Box(PCB_THICKNESS+0.4,relief_depth+0.2,relief_height+0.2)
control_board=board-notch-lower_rear_relief
assert control_board.is_valid and len(control_board.solids())==1
board_plus_x=control_board_center_x+PCB_THICKNESS/2
plate_projection=SW_OVERALL_DEPTH_Y-SW_BODY_DEPTH_Y
body_front_y=control_board_switch_face_y-plate_projection
body_center_y=body_front_y-SW_BODY_DEPTH_Y/2
tactile_switch_body=Pos(board_plus_x+SW_BODY_HEIGHT_X/2,body_center_y,control_board_button_z)*Box(SW_BODY_HEIGHT_X,SW_BODY_DEPTH_Y,SW_BODY_WIDTH_Z)
travel_pocket=Pos(board_plus_x+SW_PUSH_PLATE_HEIGHT_X/2,body_front_y-SW_TRAVEL_POCKET_DEPTH/2,control_board_button_z)*Box(SW_PUSH_PLATE_HEIGHT_X+SW_TRAVEL_POCKET_CLEARANCE,SW_TRAVEL_POCKET_DEPTH+0.02,SW_PUSH_PLATE_WIDTH_Z+SW_TRAVEL_POCKET_CLEARANCE)
tactile_switch_body=tactile_switch_body-travel_pocket
tactile_switch_actuator=Pos(board_plus_x+SW_PUSH_PLATE_HEIGHT_X/2,control_board_switch_face_y-plate_projection/2,control_board_button_z)*Box(SW_PUSH_PLATE_HEIGHT_X,plate_projection,SW_PUSH_PLATE_WIDTH_Z)
usb_rear_z=board_bottom_z-usb_c_board_edge_gap
usb_front_z=usb_rear_z-USB_SHELL_LENGTH_Z
usb_center_z=(usb_front_z+usb_rear_z)/2
usb_outer=Pos(usb_c_center_x,usb_c_center_y,usb_center_z)*Box(USB_SHELL_WIDTH_X,USB_SHELL_HEIGHT_Y,USB_SHELL_LENGTH_Z)
usb_outer=fillet(usb_outer.edges(),0.55)
usb_inner_length=USB_SHELL_LENGTH_Z-0.55
usb_inner=Pos(usb_c_center_x,usb_c_center_y,usb_front_z+usb_inner_length/2-0.05)*Box(USB_OPEN_WIDTH_X,USB_OPEN_HEIGHT_Y,usb_inner_length+0.1)
usb_shell=usb_outer-usb_inner
usb_insert=Pos(usb_c_center_x,usb_c_center_y,usb_rear_z-0.45)*Box(USB_OPEN_WIDTH_X,USB_OPEN_HEIGHT_Y-0.15,0.9)
usb_tongue_front=usb_front_z+0.35
usb_tongue_rear=usb_tongue_front+USB_TONGUE_LENGTH_Z
usb_tongue=Pos(usb_c_center_x,usb_c_center_y,(usb_tongue_front+usb_tongue_rear)/2)*Box(USB_TONGUE_WIDTH_X,USB_TONGUE_HEIGHT_Y,USB_TONGUE_LENGTH_Z)
# Rear dielectric bridge is behind the visible mouth and connects shell, tongue and rear insert into one rigid body.
usb_bridge_front=usb_tongue_rear-0.1
usb_bridge_rear=usb_rear_z
usb_bridge=Pos(usb_c_center_x,usb_c_center_y,(usb_bridge_front+usb_bridge_rear)/2)*Box(0.8,USB_SHELL_HEIGHT_Y,usb_bridge_rear-usb_bridge_front)
usb_c_receptacle=usb_shell+usb_bridge
usb_c_receptacle=usb_c_receptacle+usb_tongue
usb_c_receptacle=usb_c_receptacle+usb_insert
assert tactile_switch_body.is_valid and tactile_switch_actuator.is_valid
assert usb_c_receptacle.is_valid and len(usb_c_receptacle.solids())==1
assert 24.0 <= control_board_switch_face_y <= 24.6  # PCB/button linkage adjustment range
assert local_volume(control_board.intersect(tactile_switch_body))<0.001
assert local_volume(control_board.intersect(tactile_switch_actuator))<0.001
assert local_volume(control_board.intersect(usb_c_receptacle))<0.001
print('CONTROL_BOARD','CENTER',control_board_center_x,control_board_center_y,control_board_center_z,'BUTTON_NOTCH',control_board_notch_width,notch_depth,'LOWER_REAR_RELIEF',relief_depth,relief_height)
print('EVQP7A01P','BODY',SW_BODY_HEIGHT_X,SW_BODY_DEPTH_Y,SW_BODY_WIDTH_Z,'FACE_Y',control_board_switch_face_y,'TRAVEL',SW_TRAVEL,'POCKET',SW_TRAVEL_POCKET_DEPTH,'BOARD_FACE_X',board_plus_x)
print('TYPE_C_31_M_12','SHELL',USB_SHELL_WIDTH_X,USB_SHELL_LENGTH_Z,USB_SHELL_HEIGHT_Y,'CENTER',usb_c_center_x,usb_c_center_y,usb_center_z,'FRONT_Z',usb_front_z,'PCB_GAP',usb_c_board_edge_gap,'SOLIDS',len(usb_c_receptacle.solids()))
publish('control_board',control_board,'Control board')
publish('tactile_switch_body',tactile_switch_body,'Switch body')
publish('tactile_switch_actuator',tactile_switch_actuator,'Switch actuator')
publish('usb_c_receptacle',usb_c_receptacle,'TYPE-C-31-M-12 USB-C receptacle')