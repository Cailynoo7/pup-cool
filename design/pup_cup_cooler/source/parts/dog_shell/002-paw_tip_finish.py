rigid_shell_paw_force_flatten=param('rigid_shell_paw_force_flatten',0.8)
rigid_shell_paw_tip_width_scale=param('rigid_shell_paw_tip_width_scale',0.92)
published_shell=shell
base_tip=shortened_path.position_at(1)
base_tan=shortened_path.tangent_at(1)
local_tip=(mount.inverse()*tilt*Vertex(*base_tip)).center()
local_probe=(mount.inverse()*tilt*Vertex(*(base_tip+base_tan))).center()
u=local_probe-local_tip
ul=sqrt(u.X**2+u.Y**2+u.Z**2); u=Vector(u.X/ul,u.Y/ul,u.Z/ul)
wv=Vector(cos(theta),-sin(theta),0)
local_w_probe=(mount.inverse()*tilt*Vertex(*(base_tip+wv))).center(); wv=local_w_probe-local_tip
wl=sqrt(wv.X**2+wv.Y**2+wv.Z**2); wv=Vector(wv.X/wl,wv.Y/wl,wv.Z/wl)
v=Vector(wv.Y*u.Z-wv.Z*u.Y,wv.Z*u.X-wv.X*u.Z,wv.X*u.Y-wv.Y*u.X)
vl=sqrt(v.X**2+v.Y**2+v.Z**2); v=Vector(v.X/vl,v.Y/vl,v.Z/vl)
su=rigid_shell_paw_force_flatten; sv=1.0; sw=rigid_shell_paw_tip_width_scale
a00=su*u.X*u.X+sv*v.X*v.X+sw*wv.X*wv.X; a01=su*u.X*u.Y+sv*v.X*v.Y+sw*wv.X*wv.Y; a02=su*u.X*u.Z+sv*v.X*v.Z+sw*wv.X*wv.Z
a10=su*u.Y*u.X+sv*v.Y*v.X+sw*wv.Y*wv.X; a11=su*u.Y*u.Y+sv*v.Y*v.Y+sw*wv.Y*wv.Y; a12=su*u.Y*u.Z+sv*v.Y*v.Z+sw*wv.Y*wv.Z
a20=su*u.Z*u.X+sv*v.Z*v.X+sw*wv.Z*wv.X; a21=su*u.Z*u.Y+sv*v.Z*v.Y+sw*wv.Z*wv.Y; a22=su*u.Z*u.Z+sv*v.Z*v.Z+sw*wv.Z*wv.Z
for tip in [local_tip,Vector(-local_tip.X,local_tip.Y,local_tip.Z)]:
 side=-1 if tip.X<0 else 1
 side_u=Vector(side*abs(u.X),u.Y,u.Z)
 center=tip-side_u*(r*0.12)
 tx=center.X-(a00*center.X+a01*center.Y+a02*center.Z); ty=center.Y-(a10*center.X+a11*center.Y+a12*center.Z); tz=center.Z-(a20*center.X+a21*center.Y+a22*center.Z)
 cap=(Pos(center)*Sphere(r)).transform_geometry(Matrix([[a00,a01,a02,tx],[a10,a11,a12,ty],[a20,a21,a22,tz],[0,0,0,1]]))
 cutter=Pos(tip)*Sphere(r*1.01)
 shell=(shell-cutter)+cap
assert shell.is_valid and len(shell.solids())==1
published_shell.wrapped=shell.wrapped