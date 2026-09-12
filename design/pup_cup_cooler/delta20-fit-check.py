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
for y in [14,16,17,18,19,20,22]:
 fan=Pos(0,y,29)*Box(20.2,5.38,20.2)
 intake=Pos(0,y+4.19,29)*Box(20.2,3,20.2)
 # Concept side raceway, not real wire model: 3mm lateral, 8.38mm fore-aft, 20.2mm tall.
 # 0.5mm separation from fan; top corner outlead connection NOT established.
 cable=Pos(-12.1,y+1.5,29)*Box(3,8.38,20.2)
 for label,obj in [('fan',fan),('fan_inlet',fan+intake),('cable_side',cable),('all',Compound(children=[fan,intake,cable]))]:
  v=sum(s.volume for s in (obj-shell).solids());d=outer.distance_to(obj)
  row=dict(y=y,case=label,outside_mm3=v,distance_mm=d,wall_margin_mm=d-2.2,concept_pass=v<1e-6 and d>=2.2)
  rows.append(row);print(row,flush=True)
Path(os.environ['TMPDIR'],'delta-fit-results.json').write_text(json.dumps(rows,indent=2))
