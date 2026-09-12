from build123d import *
from pathlib import Path
import json,os,hashlib
src=Path('design/pup_cup_cooler/source/parts/dog_shell/000-dog_shell.py')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='611e33f8c2b0d5f9b31fb56e030bd239fb9ca33ecfe7c198e352724c69ff754f'
p=json.loads(Path('design/pup_cup_cooler/source/design.json').read_text())['parameters']['dog_shell']
n=globals().copy();n.update(param=lambda k,v:p.get(k,v),publish=lambda *a:None)
exec(src.read_text(),n)
shell=n['shell']; outer=Shell(shell.faces())
print('HEAD',[(k,n[k]) for k in ['head_width','head_depth','head_height','rigid_shell_head_narrowing','rigid_shell_head_round','shell_head_y','shell_head_z']],flush=True)

asset=Path('product/references/BSB0205HP-00EFG.STP')
assert hashlib.sha256(asset.read_bytes()).hexdigest()=='de83d0ca6f68d0274550f5a000151aa02ead03fc7336e5b15fef70207d8dc03a'
nominal=import_step(str(asset))
rows=[]
def vol(o):return sum(a.volume for a in o.solids())
for y in [19]:
 fan=Pos(0,y,29)*Box(20.2,5.38,20.2)
 real=Pos(-22,y-2.3625,29)*nominal
 front=Pos(0,y-4.19,29)*Box(20.2,3,20.2)
 rear=Pos(0,y+4.19,29)*Box(20.2,3,20.2)
 # Points approximate drawing exit corner; real wire exit datum absent in STEP.
 pts=[(-10,y,38),(-12,y,38),(-12,y,21),(-10,19,14),(-6,20,6),(-6,20,0)]
 pieces=[];length=0
 for a,b in zip(pts,pts[1:]):
  direction=Vector(b)-Vector(a);length+=direction.length
  pieces.append(Plane(origin=a,z_dir=direction)*Cylinder(1,direction.length,align=(Align.CENTER,Align.CENTER,Align.MIN)))
 for pnt in pts:pieces.append(Pos(*pnt)*Sphere(1))
 route=pieces[0].fuse(*pieces[1:])
 allair=front.fuse(rear)
 row={'y':y,'points':pts,'route_radius_mm':1,'centerline_length_mm':length,'route_solids':len(route.solids()),'route_outside_mm3':vol(route-shell),'route_surface_distance_mm':outer.distance_to(route),'air_surface_distance_mm':min(outer.distance_to(front),outer.distance_to(rear)),'air_outside_mm3':vol(allair-shell),'route_air_overlap_mm3':vol(route&allair),'route_max_box_overlap_mm3':vol(route&fan),'route_nominal_step_overlap_mm3':vol(route&real)}
 rows.append(row);print(row,flush=True)

def facts(o):
 v=0 if o is None else vol(o)
 if v<1e-9:return {'volume_mm3':v}
 b=o.bounding_box()
 return {'volume_mm3':v,'min_xyz':list(b.min),'max_xyz':list(b.max)}
detail={'total':facts(route&real),'pieces':[],'bodies':[]}
for i,piece in enumerate(pieces):
  detail['pieces'].append({'index':i,'kind':'segment' if i<5 else 'node','intersection':facts(piece&real)})
for i,body in enumerate(real.solids()):detail['bodies'].append({'index':i,'intersection':facts(route&body)})
print(json.dumps(detail,indent=2))
Path(os.environ['TMPDIR'],'delta-overlap-detail.json').write_text(json.dumps(detail,indent=2))
