from pathlib import Path
import os
exec(Path(__file__).with_name('surface_setup.py').read_text())
from scipy.interpolate import BSpline
from scipy.sparse import lil_matrix,csr_matrix
from scipy.sparse.linalg import lsmr
D={};total=0
for i,b in base.items():
 m=b.Copy()
 if m.IsUPeriodic():m.SetUNotPeriodic()
 if m.IsVPeriodic():m.SetVNotPeriodic()
 u0,u1,v0,v1=m.Bounds()
 for u in np.linspace(u0,u1,37)[1:-1]:m.InsertUKnot(float(u),1,1e-10)
 for v in np.linspace(v0,v1,37)[1:-1]:m.InsertVKnot(float(v),1,1e-10)
 nu,nv=m.NbUPoles(),m.NbVPoles()
 ku=np.repeat([m.UKnot(k) for k in range(1,m.NbUKnots()+1)],[m.UMultiplicity(k) for k in range(1,m.NbUKnots()+1)])
 kv=np.repeat([m.VKnot(k) for k in range(1,m.NbVKnots()+1)],[m.VMultiplicity(k) for k in range(1,m.NbVKnots()+1)])
 weights=np.array([[m.Weight(a,b) for b in range(1,nv+1)] for a in range(1,nu+1)])
 poles=np.array([[m.Pole(a,b).Coord() for b in range(1,nv+1)] for a in range(1,nu+1)])
 delta=np.array([[field(p)[0] for p in line] for line in poles]);active=np.linalg.norm(delta,axis=2)>1e-12
 idx=np.full((nu,nv),-1);idx[active]=np.arange(total,total+active.sum());total+=active.sum()
 D[i]={'m':m,'poles':poles,'delta':delta,'idx':idx,'weights':weights,'bu':BSpline(ku,np.eye(nu),m.UDegree()),'bv':BSpline(kv,np.eye(nv),m.VDegree())}
def basis(i,u,v):
 d=D[i];q=np.outer(d['bu'](u),d['bv'](v))*d['weights'];q=q/q.sum();return q
def row(i,u,v):
 d=D[i];q=basis(i,u,v);return {int(idx):float(val) for idx,val in zip(d['idx'].ravel(),q.ravel()) if idx>=0 and abs(val)>1e-16}
def pos(i,u,v):return np.sum(D[i]['poles']*basis(i,u,v)[:,:,None],axis=(0,1))
pairs=[]
for i in ids:
 for edge in faces[i].edges():
  for j,f in enumerate(faces):
   if j==i or (j in ids and j<i):continue
   if not any(edge.is_same(h) for h in f.edges()):continue
   pairs.append((i,j,edge))
def boundaryrows(n,holdout=False):
 rows=[];checks=[];baseerr=0
 for i,j,edge in pairs:
  for frac in (np.arange(n)+(.37 if holdout else .5))/n:
   p=edge.position_at(float(frac));pt=gp_Pnt(*p);uv=[]
   for k in [i,j]:
    if k not in D:uv.append(None);continue
    m=base[k];pr=GeomAPI_ProjectPointOnSurf(pt,m,*m.Bounds(),1e-9)
    if pr.NbPoints()>0 and pr.LowerDistance()<1e-6:
     uv.append(pr.LowerDistanceParameters())
    else:
     from scipy.optimize import least_squares
     bounds=m.Bounds();grid=[(u,v) for u in np.linspace(bounds[0],bounds[1],25) for v in np.linspace(bounds[2],bounds[3],25)]
     seed=min(grid,key=lambda q:m.Value(*q).Distance(pt))
     opt=least_squares(lambda q:np.array(m.Value(*q).Coord())-np.array(pt.Coord()),seed,bounds=([bounds[0],bounds[2]],[bounds[1],bounds[3]]),xtol=1e-14,ftol=1e-14,gtol=1e-14,max_nfev=500)
     if j in D: assert np.linalg.norm(opt.fun)<1e-6,(i,j,k,frac,np.linalg.norm(opt.fun))
     # Fixed root uses zero incremental displacement, not a changed geometric tolerance.
     # Existing edge-to-surface projection residual is tracked as baseline_match.
     uv.append(tuple(opt.x))
   rr=row(i,*uv[0]);p0=pos(i,*uv[0]);p1=pos(j,*uv[1]) if j in D else np.array(pt.Coord());baseerr=max(baseerr,np.linalg.norm(p0-p1))
   if j in D:
    for col,v in row(j,*uv[1]).items():rr[col]=rr.get(col,0)-v
   rows.append(rr);checks.append((i,j,uv))
 return rows,checks,baseerr
rows,_,berr=boundaryrows(401)
# Seam endpoint closure: same surface opposite bounds; only impose where baseline is coincident.
seamchecks=[]
for i,d in D.items():
 u0,u1,v0,v1=d['m'].Bounds()
 for axis in [0,1]:
  for t0 in np.linspace(0,1,97):
   uv0=(u0,v0+(v1-v0)*t0) if axis==0 else (u0+(u1-u0)*t0,v0)
   uv1=(u1,uv0[1]) if axis==0 else (uv0[0],v1)
   if np.linalg.norm(pos(i,*uv0)-pos(i,*uv1))>1e-7:continue
   rr=row(i,*uv0)
   for col,v in row(i,*uv1).items():rr[col]=rr.get(col,0)-v
   rows.append(rr);seamchecks.append((i,uv0,uv1))
# Match displacement derivatives in a common physical tangent direction across each join.
def deriv_data(i,u,v):
 d=D[i];bu=d['bu'](u);bv=d['bv'](v);w=np.outer(bu,bv)*d['weights'];den=w.sum()
 a=np.outer(d['bu'].derivative()(u),bv)*d['weights'];b=np.outer(bu,d['bv'].derivative()(v))*d['weights']
 ru=a/den-w*a.sum()/den**2;rv=b/den-w*b.sum()/den**2
 J=np.stack([np.sum(ru[:,:,None]*d['poles'],axis=(0,1)),np.sum(rv[:,:,None]*d['poles'],axis=(0,1))],axis=1)
 return ru,rv,J
def derivative_row(i,u,v,direction):
 ru,rv,J=deriv_data(i,u,v);coef=np.linalg.lstsq(J,direction,rcond=None)[0];q=coef[0]*ru+coef[1]*rv
 return {int(idx):float(val) for idx,val in zip(D[i]['idx'].ravel(),q.ravel()) if idx>=0 and abs(val)>1e-16}
_,join_checks,_=boundaryrows(401)
for i,j,uv in join_checks:
 if j not in D:continue
 _,_,Ji=deriv_data(i,*uv[0]);_,_,Jj=deriv_data(j,*uv[1])
 # Two independent physical directions ensure both in-surface derivatives agree.
 for col in [0,1]:
  direction=Ji[:,col]/np.linalg.norm(Ji[:,col]);rr=derivative_row(i,*uv[0],direction)
  for idx,v in derivative_row(j,*uv[1],direction).items():rr[idx]=rr.get(idx,0)-v
  rows.append(rr)
A=lil_matrix((len(rows),total))
for k,rr in enumerate(rows):
 for col,val in rr.items():A[k,col]=val
A=A.tocsr();x0=np.zeros((total,3))
for d in D.values():
 mask=d['idx']>=0;x0[d['idx'][mask]]=d['delta'][mask]
print('SYSTEM',A.shape,'nnz',A.nnz,'baseline_match',berr,flush=True)
x=x0.copy();stats=[]
used=np.unique(A.indices);Ad=A[:,used].toarray();nz=np.linalg.norm(Ad,axis=1)>1e-15;Ad=Ad[nz]
corr,res,rank,sv=np.linalg.lstsq(Ad,-Ad@x0[used],rcond=1e-12);x[used]+=corr
stats=[{'method':'dense SVD minimum correction','rank':int(rank),'active_boundary_columns':len(used),'constraint_rows':int(nz.sum()),'smallest_singular':float(sv[-1])}]
print('SOLVE',stats,flush=True)
def disp(i,u,v):
 rr=row(i,u,v);return sum((val*x[col] for col,val in rr.items()),np.zeros(3))
checkrows,checks,berr=boundaryrows(823,True)
gap=0;root=0
for i,j,uv in checks:
 a=pos(i,*uv[0])+disp(i,*uv[0]);b=pos(j,*uv[1])+disp(j,*uv[1]) if j in D else pos(i,*uv[0]);err=np.linalg.norm(a-b)
 if j in D:gap=max(gap,err)
 else:root=max(root,err)
inner=0;maxdisp=0;minz=0;seam=0
for i,d in D.items():
 u0,u1,v0,v1=d['m'].Bounds()
 for u in np.linspace(u0,u1,113):
  for v in np.linspace(v0,v1,83):
   p=pos(i,u,v);dd=disp(i,u,v);_,side=field(p)
   if side< -1e-5:inner=max(inner,np.linalg.norm(dd))
   maxdisp=max(maxdisp,np.linalg.norm(dd));minz=min(minz,dd[2])
 for frac in np.linspace(0,1,211):
  for a,b in [((u0,v0+(v1-v0)*frac),(u1,v0+(v1-v0)*frac)),((u0+(u1-u0)*frac,v0),(u0+(u1-u0)*frac,v1))]:
   if np.linalg.norm(pos(i,*a)-pos(i,*b))<1e-7:seam=max(seam,np.linalg.norm(disp(i,*a)-disp(i,*b)))
def normal(i,u,v,deformed):
 d=D[i];bu=d['bu'](u);bv=d['bv'](v);wu=np.outer(d['bu'].derivative()(u),bv)*d['weights'];wv=np.outer(bu,d['bv'].derivative()(v))*d['weights'];w=np.outer(bu,bv)*d['weights'];den=w.sum()
 poles=d['poles'].copy()
 if deformed:
  mask=d['idx']>=0;poles[mask]+=x[d['idx'][mask]]
 p=np.sum(w[:,:,None]*poles,axis=(0,1))/den
 du=(np.sum(wu[:,:,None]*poles,axis=(0,1))-p*wu.sum())/den
 dv=(np.sum(wv[:,:,None]*poles,axis=(0,1))-p*wv.sum())/den
 n=np.cross(du,dv);return n/np.linalg.norm(n)
angle_before=0.;angle_after=0.;edge_move=0.;worst_pair=None
for i,j,uv in checks:
 if j not in D:continue
 edge_move=max(edge_move,np.linalg.norm(disp(i,*uv[0])))
 for deformed in [False,True]:
  n1=normal(i,*uv[0],deformed);n2=normal(j,*uv[1],deformed)
  angle=math.degrees(math.acos(np.clip(abs(np.dot(n1,n2)),0,1)))
  if deformed and angle>angle_after:angle_after=angle;worst_pair=[i,j]
  if not deformed:angle_before=max(angle_before,angle)
print('NORMALS',angle_before,angle_after,'pair',worst_pair,'shared_edge_move',edge_move,flush=True)
out={'method':'joint position and common-physical-direction derivative constraints; unchanged rational weights; active outer poles only','unknown_poles':int(total),'constraint_rows':len(rows),'solver':stats,'training_max_residual_mm':float(np.max(np.linalg.norm(A@x,axis=1))),'holdout_shared_gap_mm':gap,'holdout_root_movement_mm':root,'holdout_seam_gap_mm':seam,'sampled_inner_movement_mm':inner,'max_displacement_mm':maxdisp,'baseline_max_normal_angle_deg':angle_before,'deformed_max_normal_angle_deg':angle_after,'worst_normal_pair':worst_pair,'max_shared_edge_displacement_mm':edge_move,'warning':'sampled surface-only experiment; not assembled B-rep, no continuity or topology acceptance'}
print('RESULT',json.dumps(out),flush=True)
Path(os.environ['TMPDIR'],'paw72_joint_g1_result.json').write_text(json.dumps(out,indent=2))
np.savez(Path(os.environ['TMPDIR'],'paw72_joint_g1_solution.npz'),x=x)
