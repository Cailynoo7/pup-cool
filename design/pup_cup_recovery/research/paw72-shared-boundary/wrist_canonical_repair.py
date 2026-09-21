from pathlib import Path
import os
__file__=str(Path(__file__).with_name('direct_parameters.py'));exec(Path(__file__).read_text())
from OCP.BRepTools import BRepTools_ReShape
from OCP.TopAbs import TopAbs_FORWARD
from build123d import Compound
patchrs=BRepTools_ReShape();rootedges=[];rootvertices=[];rootchecks=[]
for edge in p.edges():
 E=edge.wrapped
 if not any(j not in ids and any(edge.is_same(h) for h in f.edges()) for j,f in enumerate(faces)):continue
 CE=TopoDS.Edge_s(c.ModifiedShape(E));rootedges.append(E)
 for i,F in mapping.items():
  if not any(q.wrapped.IsSame(CE) for q in Face(F).edges()):continue
  pc=BRep_Tool.CurveOnSurface_s(CE,F,0.,0.);lo,hi=BRep_Tool.Range_s(CE,F)
  # Keep original 3D curve and solve a new pcurve against its own parameter.
  sf=BRep_Tool.Surface_s(F);cv=BRep_Tool.Curve_s(E,0.,0.);ad=BRepAdaptor_Curve(E);lo,hi=ad.FirstParameter(),ad.LastParameter();old=pc
  def uv_at(t):
   uv=np.array(old.Value(float(t)).Coord());target=np.array(cv.Value(float(t)).Coord())
   for _ in range(12):
    pt=gp_Pnt();du=gp_Vec();dv=gp_Vec();sf.D1(*uv,pt,du,dv);step=np.linalg.lstsq(np.array([du.Coord(),dv.Coord()]).T,target-np.array(pt.Coord()),rcond=None)[0];uv+=step
    if np.linalg.norm(step)<1e-14:break
   return uv
  ts=np.linspace(lo,hi,129)
  for iteration in range(16):
   sp=make_interp_spline(ts,np.array([uv_at(t) for t in ts]),k=3);tests=np.concatenate([ts[:-1]+(ts[1:]-ts[:-1])*q for q in [.211,.5,.789]]);bad=np.array([t for t in tests if sf.Value(*sp(t)).Distance(sf.Value(*uv_at(t)))>1e-10])
   if not len(bad):break
   ts=np.unique(np.r_[ts,bad])
  knots,mults=np.unique(sp.t,return_counts=True);pp=TColgp_Array1OfPnt2d(1,len(sp.c));kk=TColStd_Array1OfReal(1,len(knots));mm=TColStd_Array1OfInteger(1,len(knots))
  for j,pt in enumerate(sp.c,1):pp.SetValue(j,gp_Pnt2d(*pt))
  for j,(v,m) in enumerate(zip(knots,mults),1):kk.SetValue(j,float(v));mm.SetValue(j,int(m))
  pc=Geom2d_BSplineCurve(pp,kk,mm,3,False)
  ck=GeomLib_CheckCurveOnSurface(ad,1e-12);ck.SetParallel(False);ck.Perform(Adaptor3d_CurveOnSurface(Geom2dAdaptor_Curve(pc,lo,hi),GeomAdaptor_Surface(sf)))
  rootchecks.append({'face':i,'error_mm':ck.MaxDistance(),'original_tolerance_mm':BRep_Tool.Tolerance_s(E)})
  print('ROOT_REPARAM',i,ck.MaxDistance(),BRep_Tool.Tolerance_s(E),flush=True)
  assert ck.IsDone() and ck.MaxDistance()<=BRep_Tool.Tolerance_s(E) and not len(bad)
  bb.UpdateEdge(E,pc,F,BRep_Tool.Tolerance_s(E));bb.Range(E,F,lo,hi)
 patchrs.Replace(CE.Oriented(TopAbs_FORWARD),E.Oriented(TopAbs_FORWARD))
 for vtx in edge.vertices():
  V=vtx.wrapped;CV=c.ModifiedShape(V);patchrs.Replace(CV.Oriented(TopAbs_FORWARD),V.Oriented(TopAbs_FORWARD));rootvertices.append(V)
rs=BRepTools_ReShape()
for i in ids:rs.Replace(faces[i].wrapped,patchrs.Apply(mapping[i]))
full=Compound(rs.Apply(s.wrapped));an=BRepCheck_Analyzer(full.wrapped,True,False,True);ba=BRepCheck_Analyzer(s.wrapped,True,False,True)
basebad=[i for i,f in enumerate(faces) if not ba.IsValid(f.wrapped)];newbad=[i for i,f in enumerate(full.faces()) if not an.IsValid(f.wrapped)]
report={'default_valid':full.is_valid,'exact_valid':an.IsValid(),'new_exact_bad_faces':sorted(set(newbad)-set(basebad)),'removed_exact_bad_faces':sorted(set(basebad)-set(newbad)),'boundary_edges_reused':len(rootedges),'unchanged_nontarget_face_identities':sum(any(f.wrapped.IsSame(q.wrapped) for q in full.faces()) for i,f in enumerate(faces) if i not in ids)}
print('WRIST_REUSE',report,flush=True)
Path(os.environ['TMPDIR'],'wrist_repair72.json').write_text(json.dumps(report,indent=2))
# Audit complete old->candidate edge mapping, including degenerate occurrences.
origmaps={};newmaps={};casts={TopAbs_FACE:TopoDS.Face_s,TopAbs_EDGE:TopoDS.Edge_s,TopAbs_VERTEX:TopoDS.Vertex_s}
for enum in casts:
 om=TopTools_IndexedMapOfShape();nm=TopTools_IndexedMapOfShape();TopExp.MapShapes_s(s.wrapped,enum,om);TopExp.MapShapes_s(full.wrapped,enum,nm);origmaps[enum]=om;newmaps[enum]=nm
candidate_edges=[];tolchecks=[]
for enum in [TopAbs_EDGE,TopAbs_VERTEX]:
 om=origmaps[enum]
 local=TopTools_IndexedMapOfShape();TopExp.MapShapes_s(p.wrapped,enum,local)
 for idx in range(1,om.Extent()+1):
  old=casts[enum](om.FindKey(idx));new=casts[enum](patchrs.Apply(c.ModifiedShape(old))) if local.Contains(old) else old
  assert newmaps[enum].Contains(new)
  tolchecks.append(BRep_Tool.Tolerance_s(old)==BRep_Tool.Tolerance_s(new))
  if enum==TopAbs_EDGE:candidate_edges.append(new)
connections_ok=True
for fid,F in enumerate(faces):
 N=TopoDS.Face_s(patchrs.Apply(mapping[fid])) if fid in ids else F.wrapped
 assert newmaps[TopAbs_FACE].Contains(N)
 assert BRep_Tool.Tolerance_s(N)==BRep_Tool.Tolerance_s(F.wrapped)
 def seq(face,trial):
  ex=TopExp_Explorer(face,TopAbs_EDGE);result=[]
  while ex.More():
   E=ex.Current();k=next(k for k,z in enumerate(candidate_edges) if z.IsSame(E)) if trial else origmaps[TopAbs_EDGE].FindIndex(E)-1
   result.append([k,str(E.Orientation())]);ex.Next()
  return result
 connections_ok &= seq(F.wrapped,False)==seq(N,True)
report['counts']={str(enum):[origmaps[enum].Extent(),newmaps[enum].Extent()] for enum in casts}
report['all_edge_vertex_tolerances_equal']=all(tolchecks);report['all_face_tolerances_equal']=True;report['oriented_face_edge_connections_equal']=connections_ok
report['baseline_exact_bad_count']=len(basebad);report['trial_exact_bad_count']=len(newbad);report['accepted_full_model']=False;report['root_parameter_checks']=rootchecks
print('WRIST_AUDIT',json.dumps(report),flush=True)
Path(os.environ['TMPDIR'],'wrist_repair72.json').write_text(json.dumps(report,indent=2))
