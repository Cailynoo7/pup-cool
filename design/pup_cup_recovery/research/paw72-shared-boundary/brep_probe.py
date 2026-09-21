from pathlib import Path
import os
JOINTSRC=Path(__file__).with_name('joint_g1.py').read_text();exec(JOINTSRC[:JOINTSRC.index('rows,_,berr=')])
x=np.load(Path(os.environ['TMPDIR'],'paw72_joint_g1_solution.npz'))['x']
from build123d import Compound
from OCP.BRep import BRep_Tool,BRep_Builder
from OCP.BRepLib import BRepLib
from OCP.GeomAbs import GeomAbs_C1
from OCP.BRepAdaptor import BRepAdaptor_Curve
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.TopLoc import TopLoc_Location
p=Compound(children=[faces[i] for i in ids]);c=BRepBuilderAPI_NurbsConvert(p.wrapped,True);n=Compound(c.Shape());bb=BRep_Builder();before_valid=n.is_valid
mapping={i:TopoDS.Face_s(c.ModifiedShape(faces[i].wrapped)) for i in ids}
original_tolerances=[BRep_Tool.Tolerance_s(e.wrapped) for e in n.edges()]
original_edges=list(n.edges())
original_incidence=[[k for k,e in enumerate(original_edges) if any(e.is_same(h) for h in Face(mapping[i]).edges())] for i in ids]
vertex_targets=[]
for vert in n.vertices():
 for i,f in mapping.items():
  if any(vert.is_same(v) for v in Face(f).vertices()):
   uv=BRep_Tool.Parameters_s(vert.wrapped,f);vertex_targets.append((vert.wrapped,i,uv.Coord()));break
for i,f in mapping.items():
 d=D[i];loc=TopLoc_Location();m=BRep_Tool.Surface_s(f,loc)
 if m.IsUPeriodic():m.SetUNotPeriodic()
 if m.IsVPeriodic():m.SetVNotPeriodic()
 u0,u1,v0,v1=m.Bounds()
 for u in np.linspace(u0,u1,37)[1:-1]:m.InsertUKnot(float(u),1,1e-10)
 for v in np.linspace(v0,v1,37)[1:-1]:m.InsertVKnot(float(v),1,1e-10)
 assert (m.NbUPoles(),m.NbVPoles())==d['idx'].shape
 error=0
 for a in range(1,m.NbUPoles()+1):
  for b in range(1,m.NbVPoles()+1):
   pp=m.Pole(a,b).Transformed(loc.Transformation());error=max(error,np.linalg.norm(np.array(pp.Coord())-d['poles'][a-1,b-1]))
   idx=d['idx'][a-1,b-1];delta=x[idx] if idx>=0 else np.zeros(3);pt=gp_Pnt(*(d['poles'][a-1,b-1]+delta));m.SetPole(a,b,pt.Transformed(loc.Transformation().Inverted()))
 assert error<1e-8,(i,error)
 print('UPDATED_FACE',i,'baseline_pole_error',error,flush=True)
for vert,i,uv in vertex_targets:
 f=mapping[i];surf=BRep_Tool.Surface_s(f);pt=surf.Value(*uv);tol=BRep_Tool.Tolerance_s(vert);bb.UpdateVertex(vert,pt,tol)
 assert BRep_Tool.Pnt_s(vert).Distance(pt)<1e-8
for edge in n.edges():
 if BRep_Tool.Degenerated_s(edge.wrapped):continue
 tol=BRep_Tool.Tolerance_s(edge.wrapped);bb.UpdateEdge(edge.wrapped,None,tol)
print('REBUILD_CURVES',flush=True);ok=BRepLib.BuildCurves3d_s(n.wrapped,1e-7,GeomAbs_C1,14,512);print('REBUILD_RESULT',ok,flush=True)
a=BRepCheck_Analyzer(n.wrapped);issues=[]
for i,f in mapping.items():
 if not a.IsValid(f):issues.append({'face':i,'status':[str(v) for v in a.Result(f).Status()]})
for index,edge in enumerate(n.edges()):
 if not a.IsValid(edge.wrapped):issues.append({'edge':index,'status':[str(v) for v in a.Result(edge.wrapped).Status()]})
missing=[];curve_surface_max=0.;tol_after=0.
for index,edge in enumerate(n.edges()):
 if BRep_Tool.Degenerated_s(edge.wrapped):continue
 curve=BRep_Tool.Curve_s(edge.wrapped,0.,0.)
 if curve is None:missing.append(index);continue
 ad=BRepAdaptor_Curve(edge.wrapped);a0,a1=ad.FirstParameter(),ad.LastParameter()
 for i,f in mapping.items():
  if not any(edge.is_same(ee) for ee in Face(f).edges()):continue
  pc=BRep_Tool.CurveOnSurface_s(edge.wrapped,f,0.,0.);surf=BRep_Tool.Surface_s(f)
  for t0 in np.linspace(a0,a1,109):
   uv=pc.Value(float(t0));pt=surf.Value(uv.X(),uv.Y());curve_surface_max=max(curve_surface_max,pt.Distance(ad.Value(float(t0))))
 tol_after=max(tol_after,BRep_Tool.Tolerance_s(edge.wrapped))
print('EDGE_CHECK',missing,curve_surface_max,tol_after,flush=True)
out={'before_patch_valid':before_valid,'after_patch_valid':a.IsValid(),'curve_rebuild_ok':ok,'before_counts':[len(p.faces()),len(p.edges()),len(p.vertices())],'after_counts':[len(n.faces()),len(n.edges()),len(n.vertices())],'issues':issues,'original_max_edge_tolerance_mm':max(original_tolerances),'max_edge_tolerance_increase_mm':max(BRep_Tool.Tolerance_s(e.wrapped)-t for e,t in zip(n.edges(),original_tolerances)),'same_edge_identities':all(a.is_same(b) for a,b in zip(original_edges,n.edges())),'same_face_edge_incidence':original_incidence==[[k for k,e in enumerate(n.edges()) if any(e.is_same(h) for h in Face(mapping[i]).edges())] for i in ids],'missing_3d_curves':missing,'edge_to_surface_max_mm':curve_surface_max,'max_edge_tolerance_mm':tol_after,'note':'local 4-face patch only, not reattached to full shell; no topology surgery, no tolerance inflation requested'}
print('BREP',json.dumps(out),flush=True);Path(os.environ['TMPDIR'],'paw72_joint_brep_512_result.json').write_text(json.dumps(out,indent=2))
