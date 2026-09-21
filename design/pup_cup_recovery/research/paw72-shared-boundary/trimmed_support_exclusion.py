from pathlib import Path
import os,json,numpy as np
ROOT=Path(__file__).resolve().parent
H={'__file__':str(ROOT/'wrist_canonical_repair.py')};exec((ROOT/'wrist_canonical_repair.py').read_text(),H)
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_EDGE,TopAbs_OUT
from OCP.TopoDS import TopoDS
from OCP.BRep import BRep_Tool
from OCP.BRepClass import BRepClass_FaceClassifier
from OCP.gp import gp_Pnt2d
from OCP.Bnd import Bnd_Box2d
from OCP.BndLib import BndLib_Add2dCurve
G={};exec((ROOT/'surface_setup.py').read_text(),G)
old=TopoDS.Face_s(H['convs'][375].Shape());new=TopoDS.Face_s(H['patchrs'].Apply(H['mapping'][375]));NN=G['zb']-G['zb'].dot(G['tt'])*G['tt']
# Inner-side half-plane proof applies only to natural face frame, not closest path equivalence.
def boundary_boxes(F):
 ex=TopExp_Explorer(F,TopAbs_EDGE);boxes=[]
 while ex.More():
  E=TopoDS.Edge_s(ex.Current());pc=BRep_Tool.CurveOnSurface_s(E,F,0.,0.);a,b=BRep_Tool.Range_s(E,F)
  for lo,hi in zip(np.linspace(a,b,65)[:-1],np.linspace(a,b,65)[1:]):
   box=Bnd_Box2d();BndLib_Add2dCurve.Add_s(pc,float(lo),float(hi),1e-10,box);boxes.append(box.Get())
  ex.Next()
 return boxes
BO=boundary_boxes(old);BN=boundary_boxes(new)
def has_boundary(box,boxes):
 u0,u1,v0,v1=box
 return any(not (b[2]<u0 or b[0]>u1 or b[3]<v0 or b[1]>v1) for b in boxes)
report=[]
for aa,bb in [(17,30),(18,33),(19,36),(34,37)]:
 d=H['D'][375];ku=d['bu'].t;kv=d['bv'].t;pu=d['m'].UDegree();pv=d['m'].VDegree();bounds=d['m'].Bounds();box=(max(bounds[0],ku[aa]),min(bounds[1],ku[aa+pu+1]),max(bounds[2],kv[bb]),min(bounds[3],kv[bb+pv+1]));stack=[(box,0)];stats={'outside_both':0,'outer':0,'unresolved':0};witness=None
 while stack:
  box,depth=stack.pop();u0,u1,v0,v1=box;q=d['m'].Copy();q.Segment(float(u0),float(u1),float(v0),float(v1),1e-9,1e-9)
  P=np.array([q.Pole(u,v).Coord() for u in range(1,q.NbUPoles()+1) for v in range(1,q.NbVPoles()+1)])
  if np.min((P-G['e'])@NN)>1e-9:stats['outer']+=1;continue
  if not has_boundary(box,BO) and not has_boundary(box,BN):
   uv=gp_Pnt2d((u0+u1)/2,(v0+v1)/2)
   if BRepClass_FaceClassifier(old,uv,1e-10).State()==TopAbs_OUT and BRepClass_FaceClassifier(new,uv,1e-10).State()==TopAbs_OUT:stats['outside_both']+=1;continue
  if depth>=6:
   stats['unresolved']+=1
   if witness is None:witness=list(map(float,box))
   continue
  um=(u0+u1)/2;vm=(v0+v1)/2
  stack.extend([(z,depth+1) for z in [(u0,um,v0,vm),(um,u1,v0,vm),(u0,um,vm,v1),(um,u1,vm,v1)]])
 item={'pole':[aa,bb],'stats':stats,'unresolved_box_example':witness,'baseline_displacement_mm':float(np.linalg.norm(H['x'][d['idx'][aa,bb]])),'trial_frozen_displacement_mm':0.0};report.append(item);print('TRIM_SUPPORT',item,flush=True)
out={'scope':'Prior wrist-repaired trim evaluated, not geometry from failed nonlinear trials','boxes_are_kernel_numerical_bounds':True,'report':report,'whole_domain_proven':False,'reason':'Original closest-path inner definition equivalence, trim homotopy and entire accepted candidate still unverified','frozen_four_basis_contributions_zero_by_construction':True}
Path(os.environ['TMPDIR'],'trim_support72_result.json').write_text(json.dumps(out,indent=2))
