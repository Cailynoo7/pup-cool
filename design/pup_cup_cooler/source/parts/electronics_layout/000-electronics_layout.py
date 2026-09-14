# Evidence-backed electronics envelopes and service-oriented layout.
from math import sin,cos,radians
CONTACT_MOUNT=Pos(0,1.4168190507046061,3.131276117980878)*Rot(X=24.857483337642385)
# Compact protected 1S LiPo pack at the frozen Build186 battery center and pitch.
# Fixed purchased-part envelope: Adafruit 3898 / PKCELL LIPO 801735, 36 x 17 x 7.8 mm.
battery_x=param('battery_x',-9.5); battery_y=param('battery_y',10.5); battery_z=param('battery_z',-11.0); battery_pitch=param('battery_pitch',-12.0)
BATTERY_T=7.8; BATTERY_W=17.0; BATTERY_L=36.0
battery_local=Pos(battery_x,battery_y,battery_z)*Rot(X=battery_pitch)*Box(BATTERY_T,BATTERY_W,BATTERY_L)
# Main PCB remains inside the torso; external controls use short wired interface boards.
main_pcb_height=param('main_pcb_height',34.0); main_pcb_depth=param('main_pcb_depth',16.0); main_pcb_thickness=param('main_pcb_thickness',1.6)
main_pcb_x=param('main_pcb_x',3.0); main_pcb_y=param('main_pcb_y',11.0); main_pcb_z=param('main_pcb_z',-7.5)
main_pcb=Pos(main_pcb_x,main_pcb_y,main_pcb_z)*Box(main_pcb_thickness,main_pcb_depth,main_pcb_height)
# Bottom USB-C interface board remains at the Build186 recessed position.
usb_pcb_width=param('usb_pcb_width',14.0); usb_pcb_height=param('usb_pcb_height',10.0); usb_pcb_thickness=param('usb_pcb_thickness',1.6)
usb_pcb_x=param('usb_pcb_x',0.0); usb_pcb_y=param('usb_pcb_y',22.0); usb_pcb_z=param('usb_pcb_z',-34.0)
usb_pcb=Pos(usb_pcb_x,usb_pcb_y,usb_pcb_z)*Box(usb_pcb_width,usb_pcb_thickness,usb_pcb_height)
USB_W=9.0; USB_L=7.35; USB_H=3.2
usb_connector_y=usb_pcb_y-usb_pcb_thickness/2-USB_H/2
usb_connector=Pos(usb_pcb_x,usb_connector_y,usb_pcb_z-3.6)*Box(USB_W,USB_H,USB_L)
# Rear switch interface board lies just inside the existing button opening.
switch_pcb_width=param('switch_pcb_width',8.0); switch_pcb_height=param('switch_pcb_height',7.0); switch_pcb_thickness=param('switch_pcb_thickness',1.6)
switch_pcb_y=param('switch_pcb_y',27.0); switch_z=param('switch_z',-4.0)
switch_pcb=Pos(0,switch_pcb_y,switch_z)*Box(switch_pcb_width,switch_pcb_thickness,switch_pcb_height)
SW_NORMAL=2.0; SW_DEPTH=3.9; SW_WIDTH=3.0
user_switch=Pos(0,switch_pcb_y+switch_pcb_thickness/2+SW_DEPTH/2,switch_z)*Box(SW_NORMAL,SW_DEPTH,SW_WIDTH)
button_cap_diameter=param('button_cap_diameter',8.0); button_cap_depth=param('button_cap_depth',2.0)
button_cap=Pos(0.0,32.0,switch_z)*Rot(X=90)*Cylinder(button_cap_diameter/2,button_cap_depth)
# JST PH header sits on the internal main-board edge and mates toward the service throat.
JST_NORMAL=5.5; JST_DEPTH=8.6; JST_WIDTH=7.9
jst_z=param('jst_z',-1.0)
header_x=main_pcb_x+main_pcb_thickness/2+JST_NORMAL/2
battery_header=Pos(header_x,main_pcb_y+main_pcb_depth/2-JST_DEPTH/2,jst_z)*Box(JST_NORMAL,JST_DEPTH,JST_WIDTH)
# Harness service envelopes; selected pack has a short preinstalled lead and JST-PH plug.
harness_diameter=param('harness_diameter',2.0); wire_r=harness_diameter/2
pitch_rad=radians(battery_pitch); axis=Vector(0,-sin(pitch_rad),cos(pitch_rad))
batt_end=Vector(battery_x,battery_y,battery_z)+axis*(BATTERY_L/2)
batt_path=Bezier(batt_end,batt_end+Vector(0,2,0.5),Vector(header_x,18.5,jst_z+2),Vector(header_x,19.0,jst_z))
battery_harness=sweep(Plane(origin=batt_path.position_at(0),z_dir=batt_path.tangent_at(0))*Circle(wire_r),path=batt_path)
usb_path=Bezier((0,usb_pcb_y,-28.8),(4,17,-27),(4,13,-25),(main_pcb_x,11,-23.5))
usb_harness=sweep(Plane(origin=usb_path.position_at(0),z_dir=usb_path.tangent_at(0))*Circle(wire_r),path=usb_path)
switch_path=Bezier((0,switch_pcb_y-1,-4),(2,20,-7),(main_pcb_x,14,-8),(main_pcb_x,11,-8))
switch_harness=sweep(Plane(origin=switch_path.position_at(0),z_dir=switch_path.tangent_at(0))*Circle(wire_r),path=switch_path)
fan_path=Bezier((-8.0,18.0,37.0),(-12,12,31),(-12,10,23),(-5,10,12))
fan_harness=sweep(Plane(origin=fan_path.position_at(0),z_dir=fan_path.tangent_at(0))*Circle(wire_r),path=fan_path)
wire_harnesses=Compound([battery_harness,usb_harness,switch_harness,fan_harness])
print('BATTERY_SERVICE_END',round(batt_end.X,3),round(batt_end.Y,3),round(batt_end.Z,3),'BOARD_BATTERY_GAP',round(main_pcb.distance_to(battery_local),4))
publish('battery_pack',CONTACT_MOUNT*battery_local,'400mAh protected LiPo')
publish('main_pcb',CONTACT_MOUNT*main_pcb,'Main PCB')
publish('usb_pcb',CONTACT_MOUNT*usb_pcb,'USB PCB')
publish('usb_connector',CONTACT_MOUNT*usb_connector,'USB-C port')
publish('switch_pcb',CONTACT_MOUNT*switch_pcb,'Switch PCB')
publish('user_switch',CONTACT_MOUNT*user_switch,'Rear switch')
publish('button_cap',CONTACT_MOUNT*button_cap,'Button cap')
publish('battery_header',CONTACT_MOUNT*battery_header,'Battery header')
publish('wire_harnesses',CONTACT_MOUNT*wire_harnesses,'Wire harnesses')