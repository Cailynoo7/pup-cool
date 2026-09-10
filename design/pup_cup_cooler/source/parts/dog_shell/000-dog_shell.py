# Seated puppy: front paws above, two forward hind legs braced below.
from math import sin,cos,radians
head_width=param('head_width',46.0); head_depth=param('head_depth',36.0); head_height=param('head_height',40.0)
torso_width=param('torso_width',36.0); torso_depth=param('torso_depth',50.0); torso_height=param('torso_height',41.0)
shell_wall=param('shell_wall',2.2); shell_head_y=param('shell_head_y',16.0); shell_head_z=param('shell_head_z',29.0)
shell_body_y=param('shell_body_y',30.0); shell_bottom_drop=param('shell_bottom_drop',13.0)
muzzle_width=param('muzzle_width',28.0); muzzle_depth=param('muzzle_depth',18.0); muzzle_height=param('muzzle_height',18.0)
paw_spacing=param('paw_spacing',27.0); paw_width=param('paw_width',12.0)
shell_paw_reach=param('shell_paw_reach',23.0); shell_paw_height=param('shell_paw_height',11.0)
shell_ear_height=param('shell_ear_height',27.0); shell_ear_width=param('shell_ear_width',10.0); shell_ear_depth=param('shell_ear_depth',15.0); shell_ear_x=param('shell_ear_x',23.0)
outlet_width=param('outlet_width',18.0); outlet_height=param('outlet_height',5.0); outlet_angle=param('outlet_angle',25.0)
eye_spacing=param('eye_spacing',17.0); eye_width=param('eye_width',5.5); nose_width=param('nose_width',8.0); nose_height=param('nose_height',5.5)
button_hole_diameter=param('button_hole_diameter',8.4); usb_cutout_width=param('usb_cutout_width',9.2); usb_cutout_height=param('usb_cutout_height',3.6)
shell_tail_radius=param('shell_tail_radius',3.5); shell_eye_z=param('shell_eye_z',36.5); shell_mouth_z=param('shell_mouth_z',19.0); shell_toe_groove=param('shell_toe_groove',0.7)
shell_seated_lean_deg=param('shell_seated_lean_deg',15.0)
shell_seated_body_z=param('shell_seated_body_z',-10.0)
shell_seated_height=param('shell_seated_height',55.0)
shell_seat_z=param('shell_seat_z',-40.0)
shell_hind_spacing=param('shell_hind_spacing',27.0)
shell_hind_reach=param('shell_hind_reach',32.0)
shell_hind_width=param('shell_hind_width',15.0)
shell_hind_height=param('shell_hind_height',16.0)
shell_hind_y=param('shell_hind_y',14.0)
def rounded(w,d,h,r):
    b=Box(w,d,h); return fillet(b.edges(),r)
# Torso axis leans inward (positive X rotation moves its top toward negative Y).
body=Pos(0,shell_body_y-5,shell_seated_body_z)*Rot(X=shell_seated_lean_deg)*rounded(torso_width,torso_depth*.64,shell_seated_height,14)
rump=Pos(0,shell_body_y,shell_seat_z+11)*rounded(torso_width+1,30,24,10)
head=Pos(0,shell_head_y,shell_head_z)*rounded(head_width,head_depth,head_height,15)
muzzle=Pos(0,-1,23)*rounded(muzzle_width,muzzle_depth,muzzle_height,8)
shell=head+body+rump+muzzle
# Nominal cup from reference_mug: ID80, wall3.5, center Y=-40.
CUP_R=40.0; CUP_OUTER_R=43.5
cup_tool=Pos(0,-CUP_R,-35)*Cylinder(CUP_OUTER_R,70)
seat_cut=Pos(0,25,shell_seat_z-50)*Box(140,160,100)
contact_pieces=[]
for s in (-1,1):
    ear=Pos(s*shell_ear_x,shell_head_y+1,27)*Rot(Y=s*10)*rounded(shell_ear_width,shell_ear_depth,shell_ear_height,4.8)
    arm=Pos(s*paw_spacing/2,10,10)*Rot(X=-30)*rounded(paw_width,20,14,5.5)
    paw=Pos(s*paw_spacing/2,0,3)*rounded(paw_width+1,shell_paw_reach,shell_paw_height,5)
    # Plump seated thighs, then two independent legs pointing FORWARD toward cup.
    thigh=Pos(s*shell_hind_spacing/2,shell_body_y-4,shell_seat_z+14)*rounded(18,23,25,8)
    foot=Pos(s*shell_hind_spacing/2,shell_hind_y,shell_seat_z+shell_hind_height/2-1)*rounded(shell_hind_width,shell_hind_reach,shell_hind_height,6.5)
    foot=foot-cup_tool-seat_cut
    contact_pieces.append(foot)
    shell=shell+ear+arm+paw+thigh+foot
# The two hind feet retain cylindrical contact faces, not just a visual gap.
shell=shell-seat_cut
# Keep upper hooks, but remove all lower intrusion into solid cup envelope.
ring=Pos(0,-40,-15)*(Cylinder(43.85,30)-Cylinder(39.65,32))
shell=shell-ring
# Re-add foot faces if upper ring reaches their top; feet contact below Z=-24.
# Tail follows the rump instead of remaining up at old lying-body location.
ty=shell_body_y+13; tz=shell_seat_z+17
tail=Pos(0,ty,tz)*Rot(X=20)*Cylinder(shell_tail_radius,13)
tail=tail+Pos(0,ty-2.22,tz+6.11)*Sphere(shell_tail_radius)+Pos(0,ty+2.22,tz-6.11)*Sphere(shell_tail_radius)
shell=shell+tail
for x in (-eye_spacing/2,eye_spacing/2): shell=shell-Pos(x,-2,shell_eye_z)*Sphere(eye_width/2)
shell=shell+Pos(0,-8.8,27.3)*rounded(nose_width,5,nose_height,2.3)
a=radians(outlet_angle)
p=Plane(origin=(0,-12,shell_mouth_z),x_dir=(1,0,0),z_dir=(0,cos(a),sin(a)))
shell=shell-extrude(p*SlotOverall(outlet_width,outlet_height),amount=23)
for s in (-1,1):
    for dx in (-2,2):
        shell=shell-Pos(s*paw_spacing/2+dx,-8,8.3)*Box(shell_toe_groove,7,2)
        shell=shell-Pos(s*shell_hind_spacing/2+dx,8,shell_seat_z+shell_hind_height-1)*Box(shell_toe_groove,7,2)
for x in (-7,0,7):
    p=Plane(origin=(x,shell_head_y+head_depth/2+1,34),x_dir=(1,0,0),z_dir=(0,-1,0))
    shell=shell-extrude(p*SlotOverall(9,2,rotation=90),amount=7)
# Rear back button, reachable away from cup, and bottom-rump Type-C.
p=Plane(origin=(0,shell_body_y+15,-4),x_dir=(1,0,0),z_dir=(0,-1,0))
shell=shell-extrude(p*Circle(button_hole_diameter/2),amount=8)
p=Plane(origin=(0,shell_body_y,shell_seat_z-1))
shell=shell-extrude(p*SlotOverall(usb_cutout_width,usb_cutout_height),amount=7)
assert len(shell.solids())==1, 'Seated puppy must stay connected'
# Named per-foot contact faces measured against nominal reference cylinder.
for i,foot in enumerate(contact_pieces):
    contact=foot.distance_to(cup_tool)
    assert contact<0.0001, 'Hind foot is not touching the cup'
    print('hind foot',i,'cup clearance mm',contact)
publish('rigid_shell',shell,'Seated puppy bracing cup')