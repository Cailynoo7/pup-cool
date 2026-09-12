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

def vol(o):return 0 if o is None else sum(a.volume for a in o.solids())
y=19
real=Pos(-22,y-2.3625,29)*nominal
front=Pos(0,y-4.19,29)*Box(20.2,3,20.2)
rear=Pos(0,y+4.19,29)*Box(20.2,3,20.2)
air=front.fuse(rear)
start=(-10,19,38);start_ball=Pos(*start)*Sphere(1)
tail=[(-12,19,21),(-10,19,14),(-6,20,6),(-6,20,0)]
variants={
 'A_original':[start,(-12,19,38)]+tail,
 'B_diagonal_down':[start,(-12,19,36)]+tail,
 'C_diagonal_up':[start,(-12,19,40)]+tail,
 'D_forward_side':[start,(-12,17,38),(-12,17,23)]+tail,
 'E_rear_side':[start,(-12,21,38),(-12,21,23)]+tail,
}
rows=[]
for name,pts in variants.items():
 pieces=[Pos(*p)*Sphere(1) for p in pts];length=0
 for a,b in zip(pts,pts[1:]):
  vec=Vector(b)-Vector(a);length+=vec.length
  pieces.append(Plane(origin=a,z_dir=vec)*Cylinder(1,vec.length,align=(Align.CENTER,Align.CENTER,Align.MIN)))
 route=pieces[0].fuse(*pieces[1:]);hit=route&real
 # Difference is only diagnostic partition. Full route is never trimmed.
 extra=vol(hit-(start_ball&real))
 row=dict(name=name,points=pts,length_mm=length,solids=len(route.solids()),start_ball_missing_mm3=vol(start_ball-route),outside_mm3=vol(route-shell),surface_distance_mm=outer.distance_to(route),air_overlap_mm3=vol(route&air),step_overlap_mm3=vol(hit),additional_overlap_beyond_start_mm3=extra)
 rows.append(row);print(row,flush=True)
Path(os.environ['TMPDIR'],'delta-concepts-results.json').write_text(json.dumps(rows,indent=2))
