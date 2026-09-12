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
rows=[]
for size in [17,15]:
 for y in [14,16,18,20,22]:
  for inlet in [0,3]:
   dims=(size,3+inlet,size);cen=(0,y+inlet/2,29)
   obj=Pos(*cen)*Box(*dims)
   v=sum(s.volume for s in (obj-shell).solids());d=outer.distance_to(obj)
   row=dict(size_mm=size,fan_center_local_mm=[0,y,29],rear_inlet_reservation_mm=inlet,envelope_xyz_mm=dims,envelope_center_local_mm=cen,outside_volume_mm3=v,min_surface_distance_mm=d,margin_above_wall2p2_mm=d-2.2,concept_pass=v<1e-6 and d>=2.2)
   rows.append(row);print(row,flush=True)
Path(os.environ['TMPDIR'],'sunon-concept-results.json').write_text(json.dumps(rows,indent=2))
