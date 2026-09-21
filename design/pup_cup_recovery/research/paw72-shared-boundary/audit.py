from pathlib import Path
import os
JOINTSRC=Path(__file__).with_name('joint_g1.py').read_text();exec(JOINTSRC[:JOINTSRC.index('rows,_,berr=')])
x=np.load(Path(os.environ['TMPDIR'],'paw72_joint_g1_solution.npz'))['x']
exec(JOINTSRC[JOINTSRC.index('def deriv_data'):JOINTSRC.index('_,join_checks')])
def disp(i,u,v):
 rr=row(i,u,v);return sum((val*x[col] for col,val in rr.items()),np.zeros(3))
# Check collapsed parameter boundaries at sphere poles and local foldover on non-singular patches.
collapsed=[];folds={};ratios={};worst_inner=0
for i,d in D.items():
 u0,u1,v0,v1=d['m'].Bounds()
 for axis,val in [(0,u0),(0,u1),(1,v0),(1,v1)]:
  uvs=[(val,w) if axis==0 else (w,val) for w in np.linspace(v0 if axis==0 else u0,v1 if axis==0 else u1,181)]
  pp=np.array([pos(i,*q) for q in uvs]);before=float(np.max(np.linalg.norm(pp-pp[0],axis=1)))
  if before<1e-7:
   after=pp+np.array([disp(i,*q) for q in uvs]);collapsed.append({'face':i,'axis':axis,'parameter':val,'baseline_spread_mm':before,'deformed_spread_mm':float(np.max(np.linalg.norm(after-after[0],axis=1)))})
 fold=0;min_ratio=1e30
 for u in np.linspace(u0,u1,157)[1:-1]:
  for v in np.linspace(v0,v1,131)[1:-1]:
   ru,rv,J=deriv_data(i,u,v);delta=np.zeros_like(d['poles']);mask=d['idx']>=0;delta[mask]=x[d['idx'][mask]]
   du=J[:,0]+np.sum(ru[:,:,None]*delta,axis=(0,1));dv=J[:,1]+np.sum(rv[:,:,None]*delta,axis=(0,1));n0=np.cross(J[:,0],J[:,1]);n1=np.cross(du,dv)
   if np.dot(n1,n0)<=0:fold+=1
   min_ratio=min(min_ratio,float(np.linalg.norm(n1)/np.linalg.norm(n0)))
   p=pos(i,u,v);_,side=field(p)
   if side<0:worst_inner=max(worst_inner,float(np.linalg.norm(disp(i,u,v))))
 folds[i]=fold;ratios[i]=min_ratio
out={'collapsed_boundaries':collapsed,'orientation_reversal_sample_counts':folds,'min_area_scale':ratios,'denser_inner_max_displacement_mm':worst_inner}
print('AUDIT',json.dumps(out),flush=True)
Path(os.environ['TMPDIR'],'paw72_joint_audit_result.json').write_text(json.dumps(out,indent=2))
