from pathlib import Path
import os
__file__=str(Path(__file__).with_name('brep_probe.py'))
text=Path(__file__).read_text();exec(text[:text.index('for edge in n.edges():')])
from OCP.gp import gp_Vec,gp_Pnt2d
from scipy.interpolate import make_interp_spline
from OCP.Geom2d import Geom2d_BSplineCurve
from OCP.TColgp import TColgp_Array1OfPnt2d
from OCP.TColStd import TColStd_Array1OfReal,TColStd_Array1OfInteger
from OCP.GeomLib import GeomLib_CheckCurveOnSurface
from OCP.Adaptor3d import Adaptor3d_CurveOnSurface
from OCP.Geom2dAdaptor import Geom2dAdaptor_Curve
from OCP.GeomAdaptor import GeomAdaptor_Surface
import hashlib
from OCP.TopExp import TopExp,TopExp_Explorer
from OCP.TopTools import TopTools_IndexedMapOfShape
from OCP.TopAbs import TopAbs_EDGE,TopAbs_FACE,TopAbs_VERTEX

def surface_digest():
 data=[]
 for i,f in mapping.items():
  sf=BRep_Tool.Surface_s(f)
  data.append((i,sf.UDegree(),sf.VDegree(),[sf.UKnot(k) for k in range(1,sf.NbUKnots()+1)],[sf.VKnot(k) for k in range(1,sf.NbVKnots()+1)],[(sf.Pole(u,v).Coord(),sf.Weight(u,v)) for u in range(1,sf.NbUPoles()+1) for v in range(1,sf.NbVPoles()+1)]))
 return hashlib.sha256(repr(data).encode()).hexdigest()
def topology():
 out={}
 for name,enum in [('faces',TopAbs_FACE),('edges',TopAbs_EDGE),('vertices',TopAbs_VERTEX)]:
  mp=TopTools_IndexedMapOfShape();TopExp.MapShapes_s(n.wrapped,enum,mp);out[name]=[mp.FindKey(k) for k in range(1,mp.Extent()+1)]
 return out
before_surfaces=surface_digest();before_topology=topology()
def connections():
 rows=[]
 for f in before_topology['faces']:
  ex=TopExp_Explorer(f,TopAbs_EDGE);row=[]
  while ex.More():
   e=ex.Current();row.append((next(k for k,b in enumerate(before_topology['edges']) if b.IsSame(e)),str(e.Orientation())));ex.Next()
  rows.append(row)
 return rows
before_connections=connections()
# First establish shared 3D curves on one unchanged surface representation.
for edge in n.edges():
 bb.UpdateEdge(edge.wrapped,None,BRep_Tool.Tolerance_s(edge.wrapped))
 assert BRepLib.BuildCurve3d_s(edge.wrapped,1e-9,GeomAbs_C1,14,512)
results=[]
for k in [10,11]:
 E=n.edges()[k].wrapped;cv=BRep_Tool.Curve_s(E,0.,0.);ad=BRepAdaptor_Curve(E);lo,hi=ad.FirstParameter(),ad.LastParameter()
 for i in [287,375]:
  f=mapping[i];sf=BRep_Tool.Surface_s(f);old=BRep_Tool.CurveOnSurface_s(E,f,0.,0.)
  def uv_at(t):
   uv=np.array(old.Value(float(t)).Coord());target=np.array(cv.Value(float(t)).Coord())
   for _ in range(8):
    pt=gp_Pnt();du=gp_Vec();dv=gp_Vec();sf.D1(*uv,pt,du,dv)
    J=np.array([du.Coord(),dv.Coord()]).T;step=np.linalg.lstsq(J,target-np.array(pt.Coord()),rcond=None)[0];uv+=step
    if np.linalg.norm(step)<1e-14:break
   return uv
  ts=np.linspace(lo,hi,129)
  for iteration in range(16):
   sp=make_interp_spline(ts,np.array([uv_at(t) for t in ts]),k=3)
   tests=np.concatenate([ts[:-1]+(ts[1:]-ts[:-1])*q for q in [.211,.5,.789]])
   errors=np.array([sf.Value(*sp(t)).Distance(sf.Value(*uv_at(t))) for t in tests]);bad=tests[errors>1e-10]
   if not len(bad):break
   ts=np.unique(np.r_[ts,bad])
  knots,mults=np.unique(sp.t,return_counts=True);pp=TColgp_Array1OfPnt2d(1,len(sp.c));kk=TColStd_Array1OfReal(1,len(knots));mm=TColStd_Array1OfInteger(1,len(knots))
  for j,pt in enumerate(sp.c,1):pp.SetValue(j,gp_Pnt2d(*pt))
  for j,(v,m) in enumerate(zip(knots,mults),1):kk.SetValue(j,float(v));mm.SetValue(j,int(m))
  pc=Geom2d_BSplineCurve(pp,kk,mm,3,False)
  ck=GeomLib_CheckCurveOnSurface(ad,1e-12);ck.SetParallel(False);ck.Perform(Adaptor3d_CurveOnSurface(Geom2dAdaptor_Curve(pc,lo,hi),GeomAdaptor_Surface(sf)))
  oe=next(e for e in p.edges() if c.ModifiedShape(e.wrapped).IsSame(E));tol=BRep_Tool.Tolerance_s(oe.wrapped)
  assert ck.IsDone() and ck.MaxDistance()<=tol and len(bad)==0
  bb.UpdateEdge(E,pc,f,tol)
  rr={'edge':k,'face':i,'fit_points':len(ts),'converged':len(bad)==0,'done':ck.IsDone(),'max_mm':ck.MaxDistance() if ck.IsDone() else None,'true_tolerance_mm':tol};results.append(rr);print('DIRECT',rr,flush=True)
Path(os.environ['TMPDIR'],'direct_uv72.json').write_text(json.dumps(results,indent=2))

# Reset only conversion-inflated tolerances to original STEP values, never enlarge them.
from OCP.TopExp import TopExp,TopExp_Explorer
from OCP.TopTools import TopTools_IndexedMapOfShape
from OCP.TopAbs import TopAbs_EDGE,TopAbs_FACE,TopAbs_VERTEX
for enum in [TopAbs_EDGE,TopAbs_FACE,TopAbs_VERTEX]:
 mp=TopTools_IndexedMapOfShape();TopExp.MapShapes_s(p.wrapped,enum,mp)
 for j in range(1,mp.Extent()+1):
  orig=mp.FindKey(j);changed=c.ModifiedShape(orig)
  cast={TopAbs_EDGE:TopoDS.Edge_s,TopAbs_FACE:TopoDS.Face_s,TopAbs_VERTEX:TopoDS.Vertex_s}[enum]
  orig=cast(orig);changed=cast(changed);tol=BRep_Tool.Tolerance_s(orig)
  changed.TShape().Tolerance(tol)
  assert BRep_Tool.Tolerance_s(changed)==tol
checks=[]
for k,edge in enumerate(n.edges()):
 E=edge.wrapped;ad=BRepAdaptor_Curve(E);lo,hi=ad.FirstParameter(),ad.LastParameter();tol=BRep_Tool.Tolerance_s(E)
 for i,f in mapping.items():
  ex=TopExp_Explorer(f,TopAbs_EDGE)
  while ex.More():
   ee=TopoDS.Edge_s(ex.Current())
   if ee.IsSame(E):
    pc=BRep_Tool.CurveOnSurface_s(ee,f,0.,0.);sf=BRep_Tool.Surface_s(f)
    ck=GeomLib_CheckCurveOnSurface(ad,1e-12);ck.SetParallel(False);ck.Perform(Adaptor3d_CurveOnSurface(Geom2dAdaptor_Curve(pc,lo,hi),GeomAdaptor_Surface(sf)))
    rr={'edge':k,'face':i,'done':ck.IsDone(),'error':ck.MaxDistance() if ck.IsDone() else None,'true_tolerance':tol}
    checks.append(rr);print('FULL_CHECK',rr,flush=True)
   ex.Next()
a=BRepCheck_Analyzer(n.wrapped,True,False,True)
out={'direct':results,'all_curve_checks':checks,'exact_valid':a.IsValid(),'all_within_true_tolerance':all(r['done'] and r['error']<=r['true_tolerance'] for r in checks),'scope':'local four-face patch only','accepted_full_model':False}
print('LOCAL_RESULT',out['exact_valid'],out['all_within_true_tolerance'])
Path(os.environ['TMPDIR'],'direct_uv72_integrated.json').write_text(json.dumps(out,indent=2))

after_topology=topology()
out['surfaces_unchanged_during_parameter_repair']=surface_digest()==before_surfaces
out['topology_counts']={k:[len(before_topology[k]),len(after_topology[k])] for k in before_topology}
out['same_topology_identities']=all(a.IsSame(b) for k in before_topology for a,b in zip(before_topology[k],after_topology[k]))
out['same_oriented_face_edge_connections']=connections()==before_connections
vertex_checks=[]
for edge in n.edges():
 E=edge.wrapped;ad=BRepAdaptor_Curve(E);lo,hi=ad.FirstParameter(),ad.LastParameter()
 for at,start in [(lo,True),(hi,False)]:
  vert=TopExp.FirstVertex_s(E,True) if start else TopExp.LastVertex_s(E,True)
  # Curve endpoints follow FORWARD edge orientation, not wire traversal.
  forward=TopoDS.Edge_s(E.Oriented(__import__('OCP.TopAbs',fromlist=['TopAbs_FORWARD']).TopAbs_FORWARD))
  vert=TopExp.FirstVertex_s(forward,True) if start else TopExp.LastVertex_s(forward,True)
  dist=ad.Value(at).Distance(BRep_Tool.Pnt_s(vert));tol=BRep_Tool.Tolerance_s(vert)
  vertex_checks.append({'error_mm':dist,'original_tolerance_mm':tol,'pass':dist<=tol})
out['vertex_checks']=vertex_checks
out['all_vertex_checks_pass']=all(r['pass'] for r in vertex_checks)
out['local_edge_representation_pass']=all([out['exact_valid'],out['all_within_true_tolerance'],out['surfaces_unchanged_during_parameter_repair'],out['same_topology_identities'],out['same_oriented_face_edge_connections'],out['all_vertex_checks_pass']])
print('AUDITED_LOCAL',out['local_edge_representation_pass'],out['topology_counts'],'max_vertex_error',max(r['error_mm'] for r in vertex_checks),flush=True)
Path(os.environ['TMPDIR'],'direct_uv72_integrated.json').write_text(json.dumps(out,indent=2))

assert out['local_edge_representation_pass'], 'Local edge representation failed'
out['baseline_build']=72
out['unchanged_surface_digest']=before_surfaces
out['caveat']='Local edge representation only. Does not certify whole inner region, full shell, 20% thickness or appearance.'
Path(os.environ['TMPDIR'],'direct_uv72_integrated.json').write_text(json.dumps(out,indent=2))
