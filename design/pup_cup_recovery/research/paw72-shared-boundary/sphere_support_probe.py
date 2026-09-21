from pathlib import Path
import os,json
__file__=str(Path(__file__).with_name('joint_g1.py'));src=Path(__file__).read_text();exec(src[:src.index('pairs=[]')]);x=np.load(Path(os.environ['TMPDIR'],'paw72_joint_g1_solution.npz'))['x']
G={};exec(Path(__file__).with_name('surface_setup.py').read_text(),G)
from OCP.BRepClass import BRepClass_FaceClassifier
from OCP.gp import gp_Pnt2d
from OCP.TopAbs import TopAbs_IN,TopAbs_ON
r=json.loads(Path(os.environ['TMPDIR'],'support_segment72_result.json').read_text());out=[]
for rr in r['rows'][-1]['unresolved']:
 box=rr['support'];worst=None;maximum=0.
 for u in np.linspace(box[0],box[1],151)[1:-1]:
  for v in np.linspace(box[2],box[3],151)[1:-1]:
   pt=pos(375,u,v);_,side=G['field'](pt)
   if side>=0:continue
   ff=TopoDS.Face_s(convs[375].Shape())
   if BRepClass_FaceClassifier(ff,gp_Pnt2d(u,v),1e-10).State() not in [TopAbs_IN,TopAbs_ON]:continue
   dd=sum((val*x[k] for k,val in row(375,u,v).items()),np.zeros(3));err=np.linalg.norm(dd)
   if err>maximum:maximum=float(err);worst={'uv':[float(u),float(v)],'side':float(side),'displacement':dd.tolist()}
 out.append({'pole':rr['pole'],'max_inner_movement_mm':maximum,'witness':worst});print('WITNESS',out[-1],flush=True)
Path(os.environ['TMPDIR'],'inner_support_witness72.json').write_text(json.dumps(out,indent=2))
cert=[];d=D[375];nn=G['zb']-G['zb'].dot(G['tt'])*G['tt']
for rr in r['rows'][-1]['unresolved']:
 stack=[(*rr['support'],0)];lower=1e9;unresolved=[];leaves=0
 while stack:
  u0,u1,v0,v1,depth=stack.pop();q=d['m'].Copy();q.Segment(u0,u1,v0,v1,1e-9,1e-9)
  P=np.array([q.Pole(u,v).Coord() for u in range(1,q.NbUPoles()+1) for v in range(1,q.NbVPoles()+1)]);lo=float(np.min((P-G['e'])@nn))
  if lo>1e-9:lower=min(lower,lo);leaves+=1;continue
  if depth>=8:unresolved.append([u0,u1,v0,v1,lo]);continue
  um=(u0+u1)/2;vm=(v0+v1)/2
  stack.extend([(u0,um,v0,vm,depth+1),(um,u1,v0,vm,depth+1),(u0,um,vm,v1,depth+1),(um,u1,vm,v1,depth+1)])
 item={'pole':rr['pole'],'certified':not unresolved,'leaves':leaves,'positive_margin':lower,'unresolved':unresolved};cert.append(item);print('SPHERE_CERT',item['pole'],item['certified'],item['leaves'],len(item['unresolved']),flush=True)
Path(os.environ['TMPDIR'],'sphere_support_cert72.json').write_text(json.dumps(cert,indent=2))
