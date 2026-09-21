from pathlib import Path
import os, json
import argparse
parser=argparse.ArgumentParser()
parser.add_argument('--weight',type=float,default=.5)
args=parser.parse_args()
__file__=str(Path(__file__).with_name('edge_consistency.py'))
code=Path(__file__).read_text().replace('edge_cert72.json','edge_projection_precheck72.json')
code=code.replace('return np.mean(pp,axis=0)',f'return {args.weight}*pp[0]+{1-args.weight}*pp[1] if k==11 and len(pp)==2 else np.mean(pp,axis=0)')
exec(code[:code.index('original_patch_edges=')])
from OCP.GeomProjLib import GeomProjLib
E=n.edges()[11].wrapped;ad=BRepAdaptor_Curve(E);lo,hi=ad.FirstParameter(),ad.LastParameter();cv=BRep_Tool.Curve_s(E,0.,0.)
# Read true tolerance from the original STEP edge, before conversion.
original_edge=next(e for e in p.edges() if c.ModifiedShape(e.wrapped).IsSame(E))
true_tol=BRep_Tool.Tolerance_s(original_edge.wrapped)
res=[]
for i in [287,375]:
 f=mapping[i];sf=BRep_Tool.Surface_s(f)
 pc=GeomProjLib.Curve2d_s(cv,lo,hi,sf,1e-10)
 if pc is None:
  res.append({'face':i,'projected':False});continue
 chk=GeomLib_CheckCurveOnSurface(ad,1e-12);chk.SetParallel(False);chk.Perform(Adaptor3d_CurveOnSurface(Geom2dAdaptor_Curve(pc,lo,hi),GeomAdaptor_Surface(sf)))
 rec={'face':i,'projected':True,'done':chk.IsDone(),'max_distance_mm':chk.MaxDistance() if chk.IsDone() else None,'build72_tolerance_mm':true_tol}
 rec['pass']=rec['done'] and rec['max_distance_mm']<=true_tol
 res.append(rec);print('PROJECTION',rec,flush=True)
# No update of the shape is made: projection results remain diagnostic only.
Path(os.environ['TMPDIR'],'edge_projection72.json').write_text(json.dumps({'weight':args.weight,'checks':res,'accepted':False},indent=2))
