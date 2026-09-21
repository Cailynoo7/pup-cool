from pathlib import Path
import os
__file__=str(Path(__file__).with_name('direct_parameters.py'));exec(Path(__file__).read_text())
from OCP.BRepClass import BRepClass_FaceClassifier
from OCP.TopAbs import TopAbs_IN,TopAbs_ON
# Save all geometric globals; former scripts reuse names so read reference setup in isolated namespace.
G={};exec(Path('design/pup_cup_recovery/research/paw72-shared-boundary/surface_setup.py').read_text(),G)
rows=[]
for fid in ids:
 b=base[fid];q=BRep_Tool.Surface_s(mapping[fid]);u0,u1,v0,v1=b.Bounds();count=0;mx=0.;trim_mismatch=0
 for u in np.linspace(u0,u1,157):
  for v in np.linspace(v0,v1,131):
   pt=b.Value(float(u),float(v));_,side=G['field'](np.array(pt.Coord()))
   if side>0:continue
   # Original converted face preserves original trim, with same NURBS parameterization.
   oldface=TopoDS.Face_s(convs[fid].Shape());oldin=BRepClass_FaceClassifier(oldface,gp_Pnt2d(float(u),float(v)),1e-9).State() in [TopAbs_IN,TopAbs_ON]
   newin=BRepClass_FaceClassifier(mapping[fid],gp_Pnt2d(float(u),float(v)),1e-9).State() in [TopAbs_IN,TopAbs_ON]
   if oldin!=newin:trim_mismatch+=1
   if oldin:
    count+=1;mx=max(mx,pt.Distance(q.Value(float(u),float(v))))
 rr={'face':fid,'inner_trimmed_samples':count,'max_mm':mx,'trim_membership_mismatches':trim_mismatch};rows.append(rr);print('INNER',rr,flush=True)
report={'samples':rows,'whole_domain_proven':False,'reason':'Finite sampling cannot prove entire fixed trimmed region. No interval/support exclusion proof for all nonzero basis functions and updated pcurve trims.'}
Path(os.environ['TMPDIR'],'inner72_result.json').write_text(json.dumps(report,indent=2))
