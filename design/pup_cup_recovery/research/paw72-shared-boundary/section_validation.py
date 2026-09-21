from pathlib import Path
import os
__file__=str(Path(__file__).with_name('direct_parameters.py'));exec(Path(__file__).read_text())
from scipy.optimize import least_squares
from OCP.BRepClass import BRepClass_FaceClassifier
from OCP.TopAbs import TopAbs_IN,TopAbs_ON
# Fixed ray through each original centre; not maximum displacement or bounding box.
records=[]
origin=np.array(BRepAdaptor_Surface(faces[132].wrapped).Cylinder().Location().Coord());axis=np.array(BRepAdaptor_Surface(faces[132].wrapped).Cylinder().Axis().Direction().Coord())
for fid,fracs in [(132,[.25,.5,.75,.95]),(204,[.1,.3,.5,.7,.9]),(287,[.2,.5,.8])]:
 surf0=base[fid];surf1=BRep_Tool.Surface_s(mapping[fid]);bounds=surf0.Bounds()
 for frac in fracs:
  if fid==132:cen=origin+axis*8.415*frac;tan=axis
  elif fid==204:
   aa=amax-(amax-amin)*frac;cen=tc+br*(xx*math.cos(aa)+yy*math.sin(aa));tan=xx*math.sin(aa)-yy*math.cos(aa)
  else:
   cy=BRepAdaptor_Surface(faces[287].wrapped).Cylinder();tan=np.array(cy.Axis().Direction().Coord());cen=np.array(cy.Location().Coord())+.5*frac*tan
  normal=np.array([0.,0.,1.]);normal-=normal.dot(tan)*tan;normal/=np.linalg.norm(normal)
  ends=[]
  for sign in [-1,1]:
   target=cen+sign*5.2*normal;pr=GeomAPI_ProjectPointOnSurf(gp_Pnt(*target),surf0,*bounds,1e-10);uv=pr.LowerDistanceParameters()
   opt=least_squares(lambda q:np.array(surf1.Value(q[0],q[1]).Coord())-cen-q[2]*normal,[*uv,sign*5.2],xtol=1e-14,ftol=1e-14,gtol=1e-14,max_nfev=200)
   state=BRepClass_FaceClassifier(mapping[fid],gp_Pnt2d(*opt.x[:2]),1e-9).State()
   ends.append({'ray':float(opt.x[2]),'residual':float(np.linalg.norm(opt.fun)),'in_trim':state in [TopAbs_IN,TopAbs_ON],'inner_point_change':float(np.linalg.norm(np.array(surf1.Value(*uv).Coord())-target))})
  rr={'face':fid,'fraction':frac,'before':10.4,'after':ends[1]['ray']-ends[0]['ray'],'target':8.32,'ends':ends};rr['ratio']=rr['after']/10.4;records.append(rr);print('SECTION',fid,frac,rr['after'],rr['ratio'],[p['in_trim'] for p in ends],flush=True)
Path(os.environ['TMPDIR'],'sections72_result.json').write_text(json.dumps(records,indent=2))
