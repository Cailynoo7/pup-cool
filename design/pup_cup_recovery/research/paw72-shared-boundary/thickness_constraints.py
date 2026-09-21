from pathlib import Path
import os
__file__=str(Path(__file__).with_name('joint_g1.py'))
text=Path(__file__).read_text();exec(text[:text.index('print(\'SYSTEM\'')])
# Keep boundary and common tangent constraints, add prescribed outer intercepts.
from scipy.sparse import vstack
G={};exec(Path(__file__).with_name('surface_setup.py').read_text(),G)
from OCP.BRepClass import BRepClass_FaceClassifier
from OCP.gp import gp_Pnt2d
from OCP.TopAbs import TopAbs_IN,TopAbs_ON
R=[];Y=[];samples=[];excluded=[]
def thickness_target(fid,frac):
 if fid==204:
  ang=G['amax']-(G['amax']-G['amin'])*frac;cen=G['tc']+G['br']*(G['xx']*np.cos(ang)+G['yy']*np.sin(ang));tan=G['xx']*np.sin(ang)-G['yy']*np.cos(ang)
 else:
  cy=BRepAdaptor_Surface(faces[287].wrapped).Cylinder();tan=np.array(cy.Axis().Direction().Coord());cen=np.array(cy.Location().Coord())+.5*frac*tan
 normal=np.array([0.,0.,1.]);normal-=normal.dot(tan)*tan;normal/=np.linalg.norm(normal)
 pt=gp_Pnt(*(cen+5.2*normal));pr=GeomAPI_ProjectPointOnSurf(pt,base[fid],*base[fid].Bounds(),1e-10);uv=pr.LowerDistanceParameters()
 return uv,-2.08*normal,cen,normal
for fid in [204,287]:
 for frac in np.linspace(0,1,161):
  uv,target,_,_=thickness_target(fid,float(frac))
  if BRepClass_FaceClassifier(TopoDS.Face_s(convs[fid].Shape()),gp_Pnt2d(*uv),1e-9).State() not in [TopAbs_IN,TopAbs_ON]:excluded.append([fid,float(frac)]);continue
  R.append(row(fid,*uv));Y.append(target);samples.append([fid,float(frac),*uv])
T=lil_matrix((len(R),total))
for k,rr in enumerate(R):
 for col,val in rr.items():T[k,col]=val
T=T.tocsr();C=vstack([A,T]).tocsr();rhs=np.vstack([np.zeros((A.shape[0],3)),Y]);used=np.unique(C.indices);mat=C[:,used].toarray();nz=np.linalg.norm(mat,axis=1)>1e-15
x=x0.copy();dx,res,rank,sv=np.linalg.lstsq(mat[nz],rhs[nz]-mat[nz]@x0[used],rcond=1e-12);x[used]+=dx
report={'rows':C.shape[0],'unknown_poles':int(total),'rank':int(rank),'constraint_max_mm':float(np.max(np.linalg.norm(C@x-rhs,axis=1))),'boundary_max_mm':float(np.max(np.linalg.norm(A@x,axis=1))),'training_thickness_point_error_mm':float(np.max(np.linalg.norm(T@x-np.array(Y),axis=1)))}
errs=[]
for fid in [204,287]:
 for frac in (np.arange(823)+.371)/823:
  uv,target,_,_=thickness_target(fid,float(frac))
  if BRepClass_FaceClassifier(TopoDS.Face_s(convs[fid].Shape()),gp_Pnt2d(*uv),1e-9).State() not in [TopAbs_IN,TopAbs_ON]:continue
  dd=sum((v*x[k] for k,v in row(fid,*uv).items()),np.zeros(3));errs.append(np.linalg.norm(dd-target))
report['holdout_outer_intercept_error_mm']=float(max(errs));print('HARD_THICKNESS',report,flush=True)
np.savez(Path(os.environ['TMPDIR'],'hard72_solution.npz'),x=x)
Path(os.environ['TMPDIR'],'hard72_result.json').write_text(json.dumps(report,indent=2))
# Hierarchical solve: do NOT trade any boundary consistency for thickness.
bm=A[:,used].toarray();nz=np.linalg.norm(bm,axis=1)>1e-15;_,sing,Vh=np.linalg.svd(bm[nz],full_matrices=False);brank=int(np.sum(sing>sing[0]*1e-12));Z=Vh[brank:].T
xp=np.load(Path(os.environ['TMPDIR'],'paw72_joint_g1_solution.npz'))['x'].copy();tm=T[:,used].toarray();coef,_,rank2,_=np.linalg.lstsq(tm@Z,np.array(Y)-T@xp,rcond=1e-8);xp[used]+=Z@coef
protected={'boundary_rank':brank,'null_dimension':int(Z.shape[1]),'boundary_max_mm':float(np.max(np.linalg.norm(A@xp,axis=1))),'training_thickness_error_mm':float(np.max(np.linalg.norm(T@xp-np.array(Y),axis=1)))}
report['excluded_untrimmed_sections']=excluded;report['training_count']=len(samples);report['boundary_preserving_trial']=protected;report['accepted']=False
print('PROTECTED_THICKNESS',protected,flush=True)
Path(os.environ['TMPDIR'],'hard72_result.json').write_text(json.dumps(report,indent=2))
np.savez(Path(os.environ['TMPDIR'],'hard72_protected_solution.npz'),x=xp)
