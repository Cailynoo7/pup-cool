from pathlib import Path
import os,json,numpy as np
from scipy.sparse import coo_matrix,kron,eye,vstack,csr_matrix
from scipy.sparse.linalg import lsmr
from scipy.optimize import least_squares
ROOT=Path(__file__).resolve().parent
# Isolate legacy globals: loop variables must never overwrite field geometry.
H={'__file__':str(ROOT/'joint_g1.py')};src=(ROOT/'joint_g1.py').read_text();exec(src[:src.index('# Match displacement derivatives')],H)
D=H['D'];total=int(H['total']);base=H['base'];row=H['row'];pos=H['pos'];G={};exec((ROOT/'surface_setup.py').read_text(),G)
frozen=[int(D[375]['idx'][a,b]) for a,b in [(17,30),(18,33),(19,36),(34,37)]]
free=np.array([i for i in range(total) if i not in frozen]);colmap=np.full(total,-1);colmap[free]=np.arange(len(free));nctrl=len(free)*3
x=np.load(Path(os.environ['TMPDIR'],'paw72_joint_g1_solution.npz'))['x'].copy();
for dd in D.values():
 mask=dd['idx']>=0;x[dd['idx'][mask]]=dd['delta'][mask]
x[frozen]=0
rows=H['rows'];A=H['lil_matrix']((len(rows),total))
for k,rr in enumerate(rows):
 for j,v in rr.items():A[k,j]=v
A=A.tocsr();AJ=kron(A[:,free],eye(3),format='csr')
def data(fid,uv):
 d=D[fid];bu=d['bu'](uv[0]);bv=d['bv'](uv[1]);w=np.outer(bu,bv)*d['weights'];den=w.sum();a=np.outer(d['bu'].derivative()(uv[0]),bv)*d['weights'];b=np.outer(bu,d['bv'].derivative()(uv[1]))*d['weights'];q=w/den;qu=a/den-w*a.sum()/den**2;qv=b/den-w*b.sum()/den**2
 ids=d['idx'];mask=ids>=0;raw=ids[mask];return (np.sum(q[:,:,None]*d['poles'],axis=(0,1)),np.sum(qu[:,:,None]*d['poles'],axis=(0,1)),np.sum(qv[:,:,None]*d['poles'],axis=(0,1)),raw,q[mask],qu[mask],qv[mask])
def evaluate(dt,X):
 p,u,v,idx,q,qu,qv=dt;return p+q@X[idx],u+qu@X[idx],v+qv@X[idx]
_,checks,_=H['boundaryrows'](61)
joins=[]
for i,j,uv in checks:
 if j not in D:continue
 da=data(i,uv[0]);db=data(j,uv[1]);aa=evaluate(da,np.zeros_like(x));bb=evaluate(db,np.zeros_like(x));sgn=1 if np.dot(np.cross(aa[1],aa[2]),np.cross(bb[1],bb[2]))>=0 else -1
 joins.append((da,db,sgn))
def crossmat(a):return np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]])
sections=[]
for fid in [204,287]:
 for frac in np.linspace(.001,.999,41):
  if fid==204:
   ang=G['amax']-(G['amax']-G['amin'])*frac;cen=G['tc']+G['br']*(G['xx']*np.cos(ang)+G['yy']*np.sin(ang));tan=G['xx']*np.sin(ang)-G['yy']*np.cos(ang)
  else:cen=G['e']+.5*frac*G['tt'];tan=G['tt']
  n=np.array([0.,0.,1.]);n-=n.dot(tan)*tan;n/=np.linalg.norm(n)
  pt=G['gp_Pnt'](*(cen+5.2*n));pr=G['GeomAPI_ProjectPointOnSurf'](pt,base[fid],*base[fid].Bounds(),1e-10);uv=np.array(pr.LowerDistanceParameters());b=base[fid].Bounds()
  target=cen+3.12*n
  fit=least_squares(lambda z:evaluate(data(fid,z),x)[0]-target,uv,bounds=([b[0],b[2]],[b[1],b[3]]),xtol=1e-13,ftol=1e-13,gtol=1e-13,max_nfev=30)
  sections.append((fid,float(frac),target,fit.x,np.array([b[0],b[2]]),np.array([b[1],b[3]])))
UV=np.array([z[3] for z in sections]);startUV=UV.copy();N=nctrl+2*len(sections)
def system(X,uvs,build=True):
 res=list((A@X).ravel());I=[];J=[];V=[];off=len(res)
 if build:
  co=AJ.tocoo();I.extend(co.row.tolist());J.extend(co.col.tolist());V.extend(co.data.tolist())
 def block(r,c,M):
  if not build:return
  for a in range(M.shape[0]):
   for b in range(M.shape[1]):
    if abs(M[a,b])>1e-18:I.append(r+a);J.append(c+b);V.append(float(M[a,b]))
 for da,db,sgn in joins:
  normals=[]
  for dt,sign in [(da,1),(db,-sgn)]:
   p,u,v=evaluate(dt,X);cr=np.cross(u,v);ln=np.linalg.norm(cr);nn=cr/ln;normals.append(sign*nn)
   K=(np.eye(3)-np.outer(nn,nn))/ln
   for idx,ru,rv in zip(dt[3],dt[5],dt[6]):
    if colmap[idx]<0:continue
    M=sign*K@(-ru*crossmat(v)+rv*crossmat(u));block(off,3*colmap[idx],M)
  res.extend(normals[0]+normals[1]);off+=3
 g1end=off
 for k,(fid,frac,target,seed,lo,hi) in enumerate(sections):
  dt=data(fid,uvs[k]);p,u,v=evaluate(dt,X);res.extend(p-target)
  for idx,q in zip(dt[3],dt[4]):
   if colmap[idx]>=0:block(off,3*colmap[idx],np.eye(3)*q)
  block(off,nctrl+2*k,np.stack([u,v],axis=1));off+=3
 R=np.array(res)
 metrics={'g0_training_mm':float(np.max(np.abs(R[:AJ.shape[0]]))),'g1_normal_component':float(np.max(np.abs(R[AJ.shape[0]:g1end]))),'outer_target_training_mm':float(np.max(np.linalg.norm(R[g1end:].reshape(-1,3),axis=1)))}
 return R,coo_matrix((V,(I,J)),shape=(len(R),N)).tocsr() if build else None,metrics
history=[]
for it in range(20):
 R,J,m=system(x,UV);print('ITER',it,m,flush=True);history.append(m)
 if max(m.values())<1e-9:break
 out=lsmr(J,-R,damp=1e-3,atol=1e-12,btol=1e-12,conlim=1e12,maxiter=3500);delta=out[0];dx=delta[:nctrl].reshape(-1,3);du=delta[nctrl:].reshape(-1,2)
 scale=min(1.,.05/max(1e-12,np.max(np.linalg.norm(dx,axis=1))))
 accepted=False
 for _ in range(12):
  xx=x.copy();xx[free]+=scale*dx;vv=UV+scale*du
  for k,z in enumerate(sections):vv[k]=np.clip(vv[k],z[4]+1e-12,z[5]-1e-12)
  rr,_,_=system(xx,vv,False)
  if np.linalg.norm(rr)<np.linalg.norm(R):x=xx;UV=vv;accepted=True;break
  scale*=.5
 if not accepted:print('LINE_SEARCH_STALLED',flush=True);break
report={'method':'Free UV outer intersections plus unit-normal G1, G0/seams retained; four unresolved sphere control displacements fixed zero','iterations':history,'final':system(x,UV,False)[2],'frozen_poles':frozen,'uv_max_shift':float(np.max(np.linalg.norm(UV-startUV,axis=1))),'accepted_full_model':False,'whole_domain_proven':False}
np.savez(Path(os.environ['TMPDIR'],'geometric72_field_solution.npz'),x=x,uv=UV);Path(os.environ['TMPDIR'],'geometric72_field_result.json').write_text(json.dumps(report,indent=2));print('GEOMETRIC_FINAL',report['final'],flush=True)
