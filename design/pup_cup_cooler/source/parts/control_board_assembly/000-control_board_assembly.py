# Mechanical PCB reference and datasheet-based Panasonic EVQP7A01P placement.
# Purchased dimensions are fixed constants from Panasonic EVQP7/P3/9P7 drawing.
control_board_center_x=param('control_board_center_x',2.65)
control_board_center_y=param('control_board_center_y',18.0)
control_board_center_z=param('control_board_center_z',-7.5)
control_board_button_z=param('control_board_button_z',-4.5)
control_board_switch_face_y=param('control_board_switch_face_y',24.6)
control_board_notch_width=param('control_board_notch_width',6.5)
control_board_notch_inner_y=param('control_board_notch_inner_y',23.9)
control_board_lower_rear_relief_inner_y=param('control_board_lower_rear_relief_inner_y',18.8)
control_board_lower_rear_relief_top_z=param('control_board_lower_rear_relief_top_z',-19.0)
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
assert tactile_switch_body.is_valid and tactile_switch_actuator.is_valid
assert abs(control_board_switch_face_y-24.6)<0.001
assert local_volume(control_board.intersect(tactile_switch_body))<0.001
assert local_volume(control_board.intersect(tactile_switch_actuator))<0.001
print('CONTROL_BOARD','CENTER',control_board_center_x,control_board_center_y,control_board_center_z,'BUTTON_NOTCH',control_board_notch_width,notch_depth,'LOWER_REAR_RELIEF',relief_depth,relief_height)
print('EVQP7A01P','BODY',SW_BODY_HEIGHT_X,SW_BODY_DEPTH_Y,SW_BODY_WIDTH_Z,'FACE_Y',control_board_switch_face_y,'TRAVEL',SW_TRAVEL,'POCKET',SW_TRAVEL_POCKET_DEPTH,'BOARD_FACE_X',board_plus_x)
publish('control_board',control_board,'Control board')
publish('tactile_switch_body',tactile_switch_body,'Switch body')
publish('tactile_switch_actuator',tactile_switch_actuator,'Switch actuator')