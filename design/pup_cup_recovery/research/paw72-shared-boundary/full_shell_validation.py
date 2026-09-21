from pathlib import Path
import os
__file__=str(Path(__file__).with_name('direct_parameters.py'))
exec(Path(__file__).read_text())
from OCP.BRepTools import BRepTools_ReShape
from OCP.TopAbs import TopAbs_FORWARD
from build123d import Compound
rs=BRepTools_ReShape()
# Transfer untouched adjoining faces' pcurves to replacement boundary edges.
for edge in p.edges():
 orig=edge.wrapped;repl=TopoDS.Edge_s(c.ModifiedShape(orig))
 for j,face in enumerate(faces):
  if j in ids:continue
  if any(edge.is_same(q) for q in face.edges()):
   ex=TopExp_Explorer(face.wrapped,TopAbs_EDGE);pcs=[]
   while ex.More():
    ee=TopoDS.Edge_s(ex.Current())
    if ee.IsSame(orig):pcs.append(BRep_Tool.CurveOnSurface_s(ee,face.wrapped,0.,0.))
    ex.Next()
   if len(pcs)==1:bb.UpdateEdge(repl,pcs[0],face.wrapped,BRep_Tool.Tolerance_s(orig))
   elif len(pcs)==2:bb.UpdateEdge(repl,pcs[0],pcs[1],face.wrapped,BRep_Tool.Tolerance_s(orig))
   low,high=BRep_Tool.Range_s(orig,face.wrapped)
   bb.Range(repl,face.wrapped,low,high)
 rs.Replace(orig,repl)
for vert in p.vertices():rs.Replace(vert.wrapped,c.ModifiedShape(vert.wrapped))
for i in ids:rs.Replace(faces[i].wrapped,mapping[i])
full=Compound(rs.Apply(s.wrapped));an=BRepCheck_Analyzer(full.wrapped,True,False,True)
counts={}
for name,enum in [('faces',TopAbs_FACE),('edges',TopAbs_EDGE),('vertices',TopAbs_VERTEX)]:
 a=TopTools_IndexedMapOfShape();b=TopTools_IndexedMapOfShape();TopExp.MapShapes_s(s.wrapped,enum,a);TopExp.MapShapes_s(full.wrapped,enum,b);counts[name]=[a.Extent(),b.Extent()]
issues=[]
for j,face in enumerate(full.faces()):
 if not an.IsValid(face.wrapped):issues.append({'face':j,'status':[str(q) for q in an.Result(face.wrapped).Status()]})
report={'exact_valid':an.IsValid(),'counts':counts,'solids':[len(s.solids()),len(full.solids())],'issues':issues,'baseline_volume':s.volume,'trial_volume':full.volume,'accepted':False}
print('FULL_SHELL',json.dumps(report),flush=True)
Path(os.environ['TMPDIR'],'full72_ranged_result.json').write_text(json.dumps(report,indent=2))

base_an=BRepCheck_Analyzer(s.wrapped,True,False,True)
base_bad=[i for i,f in enumerate(faces) if not base_an.IsValid(f.wrapped)]
trial_bad=[r['face'] for r in issues]
report['baseline_exact_valid']=base_an.IsValid()
report['baseline_default_valid']=s.is_valid
report['trial_default_valid']=full.is_valid
report['new_exact_bad_faces']=sorted(set(trial_bad)-set(base_bad))
report['removed_exact_bad_faces']=sorted(set(base_bad)-set(trial_bad))
report['unchanged_face_identity_count']=sum(any(f.wrapped.IsSame(q.wrapped) for q in full.faces()) for i,f in enumerate(faces) if i not in ids)
report['baseline_exact_bad_faces']=base_bad
print('COMPARATIVE',report['trial_default_valid'],report['new_exact_bad_faces'],report['removed_exact_bad_faces'],report['unchanged_face_identity_count'],flush=True)
Path(os.environ['TMPDIR'],'full72_ranged_result.json').write_text(json.dumps(report,indent=2))
