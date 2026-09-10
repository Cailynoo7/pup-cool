# Rounded puppy leaning over the rim; Y negative faces the beverage.
head_width=param('head_width',46.0); head_depth=param('head_depth',36.0); head_height=param('head_height',40.0)
torso_width=param('torso_width',36.0); torso_depth=param('torso_depth',50.0); torso_height=param('torso_height',41.0)
shell_wall=param('shell_wall',2.2); shell_head_y=param('shell_head_y',16.0); shell_head_z=param('shell_head_z',29.0)
shell_body_y=param('shell_body_y',30.0); shell_bottom_drop=param('shell_bottom_drop',13.0)
muzzle_width=param('muzzle_width',28.0); muzzle_depth=param('muzzle_depth',18.0); muzzle_height=param('muzzle_height',18.0)
paw_spacing=param('paw_spacing',27.0); paw_width=param('paw_width',12.0)
shell_paw_reach=param('shell_paw_reach',25.0); shell_paw_height=param('shell_paw_height',11.0)
shell_ear_height=param('shell_ear_height',27.0); shell_ear_width=param('shell_ear_width',10.0); shell_ear_depth=param('shell_ear_depth',15.0)
shell_ear_x=param('shell_ear_x',23.0)
outlet_width=param('outlet_width',18.0); outlet_height=param('outlet_height',5.0); outlet_angle=param('outlet_angle',25.0)
eye_spacing=param('eye_spacing',17.0); eye_width=param('eye_width',5.5)
nose_width=param('nose_width',8.0); nose_height=param('nose_height',5.5)
button_hole_diameter=param('button_hole_diameter',8.4)
usb_cutout_width=param('usb_cutout_width',9.2); usb_cutout_height=param('usb_cutout_height',3.6)
shell_tail_radius=param('shell_tail_radius',3.5)
shell_eye_z=param('shell_eye_z',36.5); shell_mouth_z=param('shell_mouth_z',19.0)
shell_toe_groove=param('shell_toe_groove',0.7)
def rounded(w,d,h,r):
    b=Box(w,d,h); return fillet(b.edges(),r)
head=Pos(0,shell_head_y,shell_head_z)*rounded(head_width,head_depth,head_height,15)
body=Pos(0,shell_body_y,torso_height/2-shell_bottom_drop)*rounded(torso_width,torso_depth,torso_height,16)
muzzle=Pos(0,-1,23)*rounded(muzzle_width,muzzle_depth,muzzle_height,8)
shell=head+body+muzzle
for s in (-1,1):
    ear=Pos(s*shell_ear_x,shell_head_y+1,27)*Rot(Y=s*10)*rounded(shell_ear_width,shell_ear_depth,shell_ear_height,4.8)
    arm=Pos(s*paw_spacing/2,10,10)*Rot(X=-30)*rounded(paw_width,20,14,5.5)
    paw=Pos(s*paw_spacing/2,0,3)*rounded(paw_width+1,shell_paw_reach,shell_paw_height,5)
    rear=Pos(s*13,shell_body_y+9,-3)*rounded(13,19,15,6)
    shell=shell+ear+arm+paw+rear
# Tail as joined round capsules, terminating in a rounded tip.
tail=Pos(0,52,11)*Rot(X=20)*Cylinder(shell_tail_radius,15)
tail=tail+Pos(0,49.44,18.05)*Sphere(shell_tail_radius)+Pos(0,54.56,3.95)*Sphere(shell_tail_radius)
shell=shell+tail
# Saddle fits the nominal cup at each paw, unlike two planar U-slots.
# Nominal reference cup: ID80, wall3.5. Extra0.35 radial clearance.
ring=Pos(0,-40,-15)*(Cylinder(43.85,30)-Cylinder(39.65,32))
shell=shell-ring
# Eyes are small blind recesses, not openings intersected by the mouth.
for x in (-eye_spacing/2,eye_spacing/2):
    shell=shell-Pos(x,-2,shell_eye_z)*Sphere(eye_width/2)
nose=Pos(0,-8.8,27.3)*rounded(nose_width,5,nose_height,2.3)
shell=shell+nose
from math import sin,cos,radians
a=radians(outlet_angle)
p=Plane(origin=(0,-12,shell_mouth_z),x_dir=(1,0,0),z_dir=(0,cos(a),sin(a)))
shell=shell-extrude(p*SlotOverall(outlet_width,outlet_height),amount=23)
# Shallow toe grooves on the rounded front paws.
for s in (-1,1):
    for dx in (-2,2): shell=shell-Pos(s*paw_spacing/2+dx,-8,8.3)*Box(shell_toe_groove,7,2)
# Rear head inlet slots.
for x in (-7,0,7):
    p=Plane(origin=(x,shell_head_y+head_depth/2+1,34),x_dir=(1,0,0),z_dir=(0,-1,0))
    shell=shell-extrude(p*SlotOverall(9,2,rotation=90),amount=7)
# Back button recessed into the rump top; USB-C at the lowest rump surface.
p=Plane(origin=(0,shell_body_y+9,torso_height-shell_bottom_drop+1))
shell=shell-extrude(p*Circle(button_hole_diameter/2),amount=-4)
p=Plane(origin=(0,shell_body_y+7,-shell_bottom_drop-1))
shell=shell-extrude(p*SlotOverall(usb_cutout_width,usb_cutout_height),amount=7)
assert len(shell.solids())==1, str([(s.volume,tuple(s.center())) for s in shell.solids()])
publish('rigid_shell',shell,'Puppy rim perch')