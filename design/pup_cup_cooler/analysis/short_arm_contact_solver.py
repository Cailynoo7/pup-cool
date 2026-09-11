from pathlib import Path
import json,build123d as b
from math import *
from scipy.optimize import brentq,minimize_scalar
import numpy as np
p=json.loads(Path('design/pup_cup_cooler/source/design.json').read_text())['parameters']['dog_shell']
s=Path('design/pup_cup_cooler/source/parts/dog_shell/000-dog_shell.py').read_text()
import hashlib
assert hashlib.sha256(s.encode()).hexdigest()=='f8fa1b6de99cc5aa72f79954db106c2279669565ee790b58ec9c4c31668ad62f', 'Solver requires B77 source; rebind after reviewing geometry changes'
s=s.replace('final_hook=mount.inverse()*tilt*hook', '''reduction=(rigid_shell_hook_outer_reach-bs)*0.15
 newcurve=RadiusArc((bs+reduction,r),(bs+reduction-br*sin(bend),-drop),-br)
 shortened_path=hp*(Line((rigid_shell_hook_outer_reach,r),(bs+reduction,r))+newcurve)
 shortened_hook=sweep(Plane(origin=start,z_dir=shortened_path.tangent_at(0))*Circle(r),path=shortened_path)+Pos(shortened_path.position_at(1))*Sphere(r)+Pos(start)*Sphere(r)
 final_hook=mount.inverse()*tilt*shortened_hook''')
s=s.replace('assert abs((mount*upper).bounding_box().min.Z+target_drop)<0.0001','assert abs((rigid_shell_hook_outer_reach-(bs+reduction))/(rigid_shell_hook_outer_reach-bs)-0.85)<1e-10')
n={k:getattr(b,k) for k in dir(b) if not k.startswith('_')};n.update(param=lambda k,v:p.get(k,v),publish=lambda *a:None);exec(s,n)
print('shortened full shell',n['shell'].is_valid,len(n['shell'].solids()),flush=True)
m={k:getattr(b,k) for k in dir(b) if not k.startswith('_')};m.update(param=lambda k,v:v,publish=lambda *a:None);exec(Path('design/pup_cup_cooler/source/parts/reference_mug/000-reference_mug.py').read_text(),m);mug=m['mug'];localpath=n['mount'].inverse()*n['tilt']*n['shortened_path'];r=n['r'];end=localpath.position_at(1)
def pose(a,depth):
 t=radians(a);my=-40+sqrt((43.5+n['rr'])**2-(p['shell_hind_spacing']/2)**2)-((n['foot_y']-n['ss']/2)*cos(t)-n['fz']*sin(t));mz=-depth+r-end.Y*sin(t)-end.Z*cos(t);return b.Pos(0,my,mz)*b.Rot(X=a),my,mz

def gap(a,depth):
 loc,_,_=pose(a,depth);w=loc*localpath
 def f(t):
  v=w.position_at(float(t));rho=hypot(v.X,v.Y+40);return hypot(max(40-rho,0,rho-43.5),max(v.Z,0))
 return min(minimize_scalar(f,bounds=(lo,hi),method='bounded').fun for lo,hi in zip(np.linspace(0,1,21)[:-1],np.linspace(0,1,21)[1:]))-r
cases=[('preserve_depth',brentq(lambda a:gap(a,5.5),25,30),5.5),('reverse_2deg',23,brentq(lambda d:gap(23,d),0,5.5)),('depth_3p5',brentq(lambda a:gap(a,3.5),23,27),3.5)]
out=[]
for label,a,depth in cases:
 loc,my,mz=pose(a,depth);checks=[]
 for name,obj in [('body',n['shell']),('left_paw',n['uppers'][0]),('right_paw',n['uppers'][1]),('left_foot',n['feet'][0]),('right_foot',n['feet'][1])]:
  w=loc*obj;inter=w.intersect(mug);v=sum(x.volume for x in inter.solids()) if inter else 0;checks.append({'part':name,'distance':w.distance_to(mug),'overlap':v})
 row={'label':label,'angle_deg':a,'delta_deg':a-25,'tip_depth_mm':depth,'position_mm':[0,my,mz],'checks':checks};out.append(row);print(json.dumps(row),flush=True)
print(json.dumps(out,indent=2))
