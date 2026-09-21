from pathlib import Path
import os, hashlib
ROOT = Path(__file__).parent
SETUP = (ROOT / 'brep_probe.py').read_text()
# Reuse the previously checked four-face deformation. No committed CAD is edited.
exec(SETUP[:SETUP.index('for edge in n.edges():')])
from scipy.interpolate import make_interp_spline
from OCP.Geom import Geom_BSplineCurve
from OCP.TColgp import TColgp_Array1OfPnt
from OCP.TColStd import TColStd_Array1OfReal,TColStd_Array1OfInteger
from OCP.TopExp import TopExp_Explorer,TopExp
from OCP.TopAbs import TopAbs_EDGE
from OCP.TopTools import TopTools_IndexedMapOfShape
raw=TopTools_IndexedMapOfShape();TopExp.MapShapes_s(n.wrapped,TopAbs_EDGE,raw)
def geometry_signature():
 data=[]
 for i,f in mapping.items():
  sf=BRep_Tool.Surface_s(f)
  data.append((i, sf.UDegree(),sf.VDegree(),[sf.UKnot(k) for k in range(1,sf.NbUKnots()+1)],[sf.VKnot(k) for k in range(1,sf.NbVKnots()+1)],[(sf.Pole(u,v).Coord(),sf.Weight(u,v)) for u in range(1,sf.NbUPoles()+1) for v in range(1,sf.NbVPoles()+1)]))
  ex=TopExp_Explorer(f,TopAbs_EDGE)
  while ex.More():
   E=TopoDS.Edge_s(ex.Current());pc=BRep_Tool.CurveOnSurface_s(E,f,0.,0.)
   data.append((pc.Degree(),[pc.Knot(k) for k in range(1,pc.NbKnots()+1)],[pc.Multiplicity(k) for k in range(1,pc.NbKnots()+1)],[(pc.Pole(k).Coord(),pc.Weight(k)) for k in range(1,pc.NbPoles()+1)]))
   ex.Next()
 return hashlib.sha256(repr(data).encode()).hexdigest()
before_geometry_signature=geometry_signature()
before_raw_edges=[TopoDS.Edge_s(raw.FindKey(k)) for k in range(1,raw.Extent()+1)]
rows=[]
for k,edge in enumerate(n.edges()):
 E=edge.wrapped;tol=original_tolerances[k];ad0=BRepAdaptor_Curve(E);lo,hi=ad0.FirstParameter(),ad0.LastParameter()
 reps=[]
 for i,f in mapping.items():
  ex=TopExp_Explorer(f,TopAbs_EDGE)
  while ex.More():
   ee=TopoDS.Edge_s(ex.Current())
   if ee.IsSame(E):reps.append((i,BRep_Tool.CurveOnSurface_s(ee,f,0.,0.),BRep_Tool.Surface_s(f)))
   ex.Next()
 def point(t):
  pp=[]
  for i,pc,sf in reps:
   uv=pc.Value(float(t));pp.append(np.array(sf.Value(uv.X(),uv.Y()).Coord()))
  return np.mean(pp,axis=0)
 if k in [10,11]:
  ts=np.linspace(lo,hi,257)
  for it in range(20):
   sp=make_interp_spline(ts,np.array([point(t) for t in ts]),k=3)
   test=np.concatenate([ts[:-1]+(ts[1:]-ts[:-1])*f for f in [.211,.5,.789]])
   errfit=np.linalg.norm(sp(test)-np.array([point(v) for v in test]),axis=1);bad=test[errfit>1e-9]
   print('REFINE',k,it,len(ts),float(max(errfit)),flush=True)
   if len(bad)==0:break
   ts=np.unique(np.concatenate([ts,bad]))
  assert len(bad)==0,'fit did not converge'
  knots,mults=np.unique(sp.t,return_counts=True);pp=TColgp_Array1OfPnt(1,len(sp.c));kk=TColStd_Array1OfReal(1,len(knots));mm=TColStd_Array1OfInteger(1,len(knots))
  for a,pnt in enumerate(sp.c,1):pp.SetValue(a,gp_Pnt(*pnt))
  for a,(v,mul) in enumerate(zip(knots,mults),1):kk.SetValue(a,float(v));mm.SetValue(a,int(mul))
  curve=Geom_BSplineCurve(pp,kk,mm,3,False);bb.UpdateEdge(E,curve,TopLoc_Location(),tol);bb.Range(E,lo,hi)
  ok=True
 else:
  bb.UpdateEdge(E,None,tol);ok=BRepLib.BuildCurve3d_s(E,1e-9,GeomAbs_C1,14,512)
 ad=BRepAdaptor_Curve(E);err=0.;miderr=0.
 for v in lo+(hi-lo)*(np.arange(4097)+.371)/4097:
  q=ad.Value(float(v));miderr=max(miderr,np.linalg.norm(np.array(q.Coord())-point(v)))
  for i,pc,sf in reps:
   uv=pc.Value(float(v));err=max(err,q.Distance(sf.Value(uv.X(),uv.Y())))
 row={'edge':k,'faces':[i for i,_,_ in reps],'max_error':err,'original_tolerance':tol,'tolerance_delta':BRep_Tool.Tolerance_s(E)-tol,'midpoint_fit_error':miderr,'pass':ok and err<=tol};rows.append(row);print(row,flush=True)
print('VALID',n.is_valid,'RAW_EDGES',raw.Extent(),'BUILD123D',len(n.edges()),flush=True)
out={'edges':rows,'valid':n.is_valid,'raw_edges':raw.Extent(),'all_sample_pass':all(r['pass'] for r in rows)}
Path(os.environ['TMPDIR'],'edge_adaptive72.json').write_text(json.dumps(out,indent=2))

from OCP.GeomLib import GeomLib_CheckCurveOnSurface
from OCP.Adaptor3d import Adaptor3d_CurveOnSurface
from OCP.Geom2dAdaptor import Geom2dAdaptor_Curve
from OCP.GeomAdaptor import GeomAdaptor_Surface
from OCP.TopAbs import TopAbs_VERTEX,TopAbs_FACE
cert=[]
for k,edge in enumerate(n.edges()):
 E=edge.wrapped;ad=BRepAdaptor_Curve(E);lo,hi=ad.FirstParameter(),ad.LastParameter()
 for i,f in mapping.items():
  ex=TopExp_Explorer(f,TopAbs_EDGE)
  while ex.More():
   ee=TopoDS.Edge_s(ex.Current())
   if ee.IsSame(E):
    pc=BRep_Tool.CurveOnSurface_s(ee,f,0.,0.);sf=BRep_Tool.Surface_s(f)
    check=GeomLib_CheckCurveOnSurface(ad,1e-12);check.SetParallel(False)
    check.Perform(Adaptor3d_CurveOnSurface(Geom2dAdaptor_Curve(pc,lo,hi),GeomAdaptor_Surface(sf)))
    rec={'edge':k,'face':i,'done':check.IsDone(),'error_status':check.ErrorStatus(),'max_distance_mm':check.MaxDistance() if check.IsDone() else None,'tolerance_mm':original_tolerances[k]};cert.append(rec);print('CERT',rec,flush=True)
   ex.Next()
a=BRepCheck_Analyzer(n.wrapped,True,False,True)
print('EXACT_VALID',a.IsValid(),flush=True)
out['kernel_checks']=cert;out['exact_check_valid']=a.IsValid();out['kernel_all_within_original_tolerance']=all(r['done'] and r['max_distance_mm']<=r['tolerance_mm'] for r in cert)
out['edge_identity_unchanged']=all(a.is_same(b) for a,b in zip(original_edges,n.edges()))
out['face_edge_incidence_unchanged']=original_incidence==[[k for k,e in enumerate(n.edges()) if any(e.is_same(h) for h in Face(mapping[i]).edges())] for i in ids]
out['counts_before_after']={}
for label,enum in [('faces',TopAbs_FACE),('edges_including_degenerate',TopAbs_EDGE),('vertices',TopAbs_VERTEX)]:
 mp=TopTools_IndexedMapOfShape();TopExp.MapShapes_s(p.wrapped,enum,mp);mq=TopTools_IndexedMapOfShape();TopExp.MapShapes_s(n.wrapped,enum,mq);out['counts_before_after'][label]=[mp.Extent(),mq.Extent()]
Path(os.environ['TMPDIR'],'edge_cert72.json').write_text(json.dumps(out,indent=2))
print('FINAL_LOCAL',out['kernel_all_within_original_tolerance'],out['counts_before_after'],flush=True)

assert geometry_signature()==before_geometry_signature
out['surfaces_and_pcurves_unchanged_during_edge_repair']=True
out['raw_edge_identities_unchanged']=all(raw.FindKey(k).IsSame(before_raw_edges[k-1]) for k in range(1,raw.Extent()+1))
degenerate=[]
for k,E in enumerate(before_raw_edges):
 if not BRep_Tool.Degenerated_s(E):continue
 for i,f in mapping.items():
  ex=TopExp_Explorer(f,TopAbs_EDGE)
  while ex.More():
   ee=TopoDS.Edge_s(ex.Current())
   if ee.IsSame(E):
    pc=BRep_Tool.CurveOnSurface_s(ee,f,0.,0.);sf=BRep_Tool.Surface_s(f);lo,hi=BRep_Tool.Range_s(ee,f)
    pts=[sf.Value(*pc.Value(float(t)).Coord()) for t in np.linspace(lo,hi,501)]
    degenerate.append({'raw_edge_zero_based':k,'face':i,'has_3d_curve':BRep_Tool.Curve_s(E,0.,0.) is not None,'point_spread_mm':max(pt.Distance(pts[0]) for pt in pts)})
   ex.Next()
out['degenerate_edge_checks']=degenerate
out['baseline_build']=72
out['accepted_for_full_model']=False
out['scope']='edge representation repair of right paw local 4-face patch only'
assert out['kernel_all_within_original_tolerance'] and out['exact_check_valid']
assert all(r['tolerance_delta']==0 for r in out['edges'])
assert out['edge_identity_unchanged'] and out['face_edge_incidence_unchanged']
Path(os.environ['TMPDIR'],'edge_cert72.json').write_text(json.dumps(out,indent=2))
print('UNCHANGED_SURFACES_PCURVES',out['surfaces_and_pcurves_unchanged_during_edge_repair'],'DEGENERATE',degenerate,flush=True)

original_patch_edges=TopTools_IndexedMapOfShape();TopExp.MapShapes_s(p.wrapped,TopAbs_EDGE,original_patch_edges)
conversion_tolerance_changes=[]
for k in range(1,original_patch_edges.Extent()+1):
 original=TopoDS.Edge_s(original_patch_edges.FindKey(k));converted=TopoDS.Edge_s(c.ModifiedShape(original))
 conversion_tolerance_changes.append(BRep_Tool.Tolerance_s(converted)-BRep_Tool.Tolerance_s(original))
out['conversion_max_edge_tolerance_change_mm']=max(conversion_tolerance_changes)
# Reject conversion-inflated tolerances; preserve both readings for diagnosis.
true_tolerances=[]
for edge in n.edges():
 matches=[TopoDS.Edge_s(original_patch_edges.FindKey(j)) for j in range(1,original_patch_edges.Extent()+1) if c.ModifiedShape(original_patch_edges.FindKey(j)).IsSame(edge.wrapped)]
 assert len(matches)==1
 true_tolerances.append(BRep_Tool.Tolerance_s(matches[0]))
for r in out['kernel_checks']:
 r['converted_tolerance_mm']=r.pop('tolerance_mm')
 r['build72_tolerance_mm']=true_tolerances[r['edge']]
 r['within_build72_tolerance']=r['done'] and r['max_distance_mm']<=r['build72_tolerance_mm']
out['kernel_all_within_converted_tolerance']=out.pop('kernel_all_within_original_tolerance')
out['kernel_all_within_build72_tolerance']=all(r['within_build72_tolerance'] for r in out['kernel_checks'])
out['conversion_inflated_tolerances']=any(d>0 for d in conversion_tolerance_changes)
out['accepted_for_full_model']=False
out['local_true_tolerance_gate_passed']=out['kernel_all_within_build72_tolerance'] and not out['conversion_inflated_tolerances']
# A completed research run is not an accepted candidate.
print('TRUE_BUILD72_GATE',out['local_true_tolerance_gate_passed'],'CONVERSION_INFLATION',out['conversion_inflated_tolerances'])
Path(os.environ['TMPDIR'],'edge_cert72.json').write_text(json.dumps(out,indent=2))
print('CONVERSION_TOLERANCE_CHANGE',max(conversion_tolerance_changes))
