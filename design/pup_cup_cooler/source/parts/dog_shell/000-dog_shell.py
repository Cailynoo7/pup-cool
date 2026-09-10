# Q版小狗刚性主壳；Y<0朝杯内，杯壁局部切平面为Y=0
shell_width = param("shell_width", 54.0)
shell_depth = param("shell_depth", 67.0)
shell_top_height = param("shell_top_height", 52.0)
shell_bottom_drop = param("shell_bottom_drop", 13.0)
shell_wall = param("shell_wall", 2.2)
head_width = param("head_width", 46.0)
head_depth = param("head_depth", 36.0)
head_height = param("head_height", 40.0)
torso_width = param("torso_width", 36.0)
torso_depth = param("torso_depth", 50.0)
torso_height = param("torso_height", 41.0)
muzzle_width = param("muzzle_width", 28.0)
muzzle_depth = param("muzzle_depth", 18.0)
muzzle_height = param("muzzle_height", 18.0)
paw_spacing = param("paw_spacing", 27.0)
paw_width = param("paw_width", 9.0)
rim_slot_depth = param("rim_slot_depth", 5.5)
rim_slot_height = param("rim_slot_height", 17.0)
outlet_width = param("outlet_width", 18.0)
outlet_height = param("outlet_height", 5.0)
outlet_angle = param("outlet_angle", 25.0)
eye_spacing = param("eye_spacing", 16.0)
eye_width = param("eye_width", 5.5)
eye_height = param("eye_height", 7.0)
nose_width = param("nose_width", 8.0)
nose_height = param("nose_height", 5.5)
grip_pad_depth = param("grip_pad_depth", 1.5)
button_hole_diameter = param("button_hole_diameter", 8.4)
button_cap_diameter = param("button_cap_diameter", 8.0)
usb_cutout_width = param("usb_cutout_width", 9.2)
usb_cutout_height = param("usb_cutout_height", 3.6)

body = Pos(0, 31, 14.5) * scale(Sphere(1), by=(torso_width/2, torso_depth/2, torso_height/2))
head = Pos(0, 12, 32) * scale(Sphere(1), by=(head_width/2, head_depth/2, head_height/2))
muzzle = Pos(0, -2, 25) * scale(Sphere(1), by=(muzzle_width/2, muzzle_depth/2, muzzle_height/2))
left_ear = Pos(-20, 14, 32) * Rot(Y=-12) * scale(Sphere(1), by=(8, 7, 14))
right_ear = Pos(20, 14, 32) * Rot(Y=12) * scale(Sphere(1), by=(8, 7, 14))
shell = body + head + muzzle + left_ear + right_ear
for x in (-paw_spacing/2, paw_spacing/2):
    upper_paw = Pos(x, 4.0, 11.0) * scale(Sphere(1), by=(paw_width/2, 9.0, 11.0))
    hanging_paw = Pos(x, 7.0, -2.5) * scale(Sphere(1), by=(paw_width/2, 5.5, 11.0))
    shell = shell + upper_paw + hanging_paw
    rim_slot = Pos(x, 2.0, -5.0) * Box(paw_width-1.6, rim_slot_depth, rim_slot_height)
    shell = shell - rim_slot
    grip_bulge = Pos(x, 4.8, -3.5) * scale(Sphere(1), by=((paw_width-2.0)/2, grip_pad_depth, 5.0))
    shell = shell + grip_bulge
mouth_duct = Pos(0, 3, 26) * Rot(X=-outlet_angle) * Box(outlet_width, 30.0, outlet_height)
shell = shell - mouth_duct
for x in (-8.0, 0.0, 8.0):
    inlet = Pos(x, 28.5, 36) * Rot(X=90) * Cylinder(2.1, 7.0)
    shell = shell - inlet
for x in (-eye_spacing/2, eye_spacing/2):
    eye_recess = Pos(x, -5.0, 35.5) * scale(Sphere(1), by=(eye_width/2, 2.0, eye_height/2))
    shell = shell - eye_recess
nose = Pos(0, -11.0, 27.0) * scale(Sphere(1), by=(nose_width/2, 2.0, nose_height/2))
shell = shell + nose
button_cut = Pos(0, 32, 34) * Cylinder(button_hole_diameter/2, 8.0)
shell = shell - button_cut
button_collar = Pos(0, 32, 35.0) * Cylinder(4.5, 1.2)
button_cap = Pos(0, 32, 36.1) * Cylinder(button_cap_diameter/2, 2.0)
shell = shell + button_collar + button_cap
# USB-C底面开口采用圆端槽轮廓，而非普通矩形
usb_profile = SlotOverall(usb_cutout_width, usb_cutout_height)
usb_cut = Pos(0, 38, -7.0) * extrude(usb_profile, amount=5.0)
shell = shell - usb_cut
publish("rigid_shell", shell, "Dog shell")